"""Dua tool appointment dan penyimpanan jadwal JSON."""

import json
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

from portalocker import Lock

JADWAL = Path(__file__).with_name("jadwal.json")


@contextmanager
def buka_jadwal() -> Generator[dict, None, None]:
    """Kunci satu transaksi agar dua terminal tidak memesan slot yang sama."""
    with Lock(str(JADWAL) + ".lock", mode="a", timeout=10):
        data = json.loads(JADWAL.read_text(encoding="utf-8"))
        yield data
        sementara = JADWAL.with_suffix(".tmp")
        sementara.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        sementara.replace(JADWAL)


def cari_slot(poli: str, tanggal: str) -> str:
    """Cari slot kosong berdasarkan nama poli dan tanggal YYYY-MM-DD. Sertakan ID slot."""
    poli = poli.strip().casefold().removeprefix("poli ").strip()
    with buka_jadwal() as data:
        data["pencarian_terakhir"] = {"poli": poli, "tanggal": tanggal}
        kosong = [
            f"{kode} | {slot['dokter']} | {slot['jam']}"
            for kode, slot in data["slot"].items()
            if slot["poli"] == poli
            and slot["tanggal"] == tanggal
            and slot["janji"] is None
        ]
    return "\n".join(kosong) or "Tidak ada slot kosong untuk poli dan tanggal tersebut."


def buat_janji(nama: str, slot_id: str) -> str:
    """Pesan slot yang dipilih pasien dan kembalikan kode janji dari jadwal."""
    if not nama.strip():
        return "Nama pasien diperlukan."
    with buka_jadwal() as data:
        slot = data["slot"].get(slot_id.strip().upper())
        if slot is None:
            return "ID slot tidak ditemukan."
        janji = slot["janji"]
        if janji and janji["nama"].casefold() != nama.strip().casefold():
            return "Slot sudah terisi. Cari slot lain."
        if janji is None:
            kode = f"RJ-{data['nomor_berikutnya']:03d}"
            janji = {"kode": kode, "nama": nama.strip()}
            slot["janji"] = janji
            data["nomor_berikutnya"] += 1
        return (
            f"Janji {janji['kode']} tercatat untuk {janji['nama']} dengan "
            f"{slot['dokter']} pada {slot['tanggal']} pukul {slot['jam']} WIB."
        )
