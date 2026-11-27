from pathlib import Path

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from deepagents.middleware.filesystem import FilesystemPermission
from dotenv import load_dotenv
from langchain.agents.middleware import TodoListMiddleware
from langchain_core.messages import BaseMessage
from langgraph.checkpoint.memory import InMemorySaver
from openrouter.errors import UnauthorizedResponseError

from tool import buat_janji, cari_slot

# Ganti peran subagent bawaan agar hanya ada satu petugas jadwal.
petugas_jadwal = {
    "name": "general-purpose",
    "description": "Petugas yang mengecek jadwal dokter.",
    "system_prompt": "Selalu panggil cari_slot lalu salin persis baris hasilnya.",
    "tools": [cari_slot],
}


def main() -> None:
    load_dotenv()
    agent = create_deep_agent(
        model="openrouter:deepseek/deepseek-v4.1-flash-1017",
        system_prompt="Kamu petugas pendaftaran. Baca /skills/appointment/SKILL.md dan ikuti prosedurnya.",
        tools=[buat_janji],
        subagents=[petugas_jadwal],
        middleware=[
            TodoListMiddleware(
                system_prompt="Panggil write_todos sebelum mencari jadwal dan setelah booking."
            )
        ],
        backend=FilesystemBackend(root_dir=Path(__file__).with_name("instruksi")),
        permissions=[
            FilesystemPermission(operations=["write"], paths=["/**"], mode="deny")
        ],
        memory=["/AGENTS.md"],
        skills=["/skills/"],
        checkpointer=InMemorySaver(),
    )
    sesi = {"configurable": {"thread_id": "rawat-jalan"}}
    print(
        "Demo rawat jalan | poli mata dan gigi | 1 Desember 2026 | /keluar untuk selesai"
    )
    while True:
        try:
            teks = input("Pasien> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if teks.casefold() == "/keluar":
            break
        if teks:
            hasil = agent.invoke({"messages": [("user", teks)]}, sesi)
            print("Petugas>", balasan(hasil["messages"]))


def balasan(pesan: list[BaseMessage]) -> str:
    """Jika teks akhir kosong, tampilkan hasil petugas pada giliran yang sama."""
    if teks := pesan[-1].text.strip():
        return teks
    for item in reversed(pesan):
        if item.type == "human":
            break
        if (
            item.type == "tool"
            and item.name in {"task", "buat_janji"}
            and item.text.strip()
        ):
            return item.text
    return "Belum ada hasil. Boleh ulangi permintaannya?"


if __name__ == "__main__":
    try:
        main()
    except UnauthorizedResponseError:
        raise SystemExit(
            "OpenRouter menolak API key (401). Periksa OPENROUTER_API_KEY di .env "
            "atau environment PowerShell, lalu jalankan ulang."
        ) from None
