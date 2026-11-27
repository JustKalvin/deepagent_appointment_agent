# Demo Deep Agents untuk pendaftaran rawat jalan

Lewat terminal, kamu bisa bertanya jadwal dokter dan memesan slot seperti pasien yang menghubungi petugas pendaftaran. Demo menyediakan jadwal **poli mata dan gigi untuk 1 Desember 2026**. Pencarian dan pemesanan tersimpan di file lokal `jadwal.json`.

## 1. Instal uv

Di Windows, buka PowerShell dan jalankan perintah berikut.

```powershell
winget install --id=astral-sh.uv -e
```

Di macOS atau Linux, gunakan perintah berikut. [Panduan instalasi uv](https://docs.astral.sh/uv/getting-started/installation/)

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Buka kembali terminal, lalu jalankan `uv --version`. Jika instalasi berhasil, terminal akan menampilkan nomor versi.

## 2. Unduh proyek dan jalankan uv sync

Jika kamu sudah punya proyeknya, buka terminal di folder yang berisi `main.py` dan `pyproject.toml`. Untuk mengunduh salinan baru, jalankan dua perintah berikut menggunakan [Git](https://git-scm.com/downloads).

```sh
git clone https://github.com/JustKalvin/deepagent_appointment_agent.git
cd deepagent_appointment_agent
```

Dari folder proyek, jalankan perintah berikut. `uv` akan menyiapkan Python 3.12 atau lebih baru, membuat lingkungan virtual `.venv`, dan memasang dependensi sesuai `uv.lock`.

```sh
uv sync
```

## 3. Isi API key OpenRouter

Buat API key dari akun OpenRouter yang memiliki akses ke model `deepseek/deepseek-v4.1-flash-1017`. [Halaman API key OpenRouter](https://openrouter.ai/settings/keys)

Jika sudah punya `.env` di folder yang sama dengan `main.py`, langsung buka file itu. Jika belum, buat salinannya dari `.env.example`. Di PowerShell, gunakan perintah berikut.

```powershell
Copy-Item .env.example .env
```

Di macOS atau Linux, gunakan `cp .env.example .env`. Buka `.env` di editor, ganti contoh nilai di bawah dengan API key milikmu, lalu simpan file.

```dotenv
OPENROUTER_API_KEY=ganti_dengan_api_key_kamu
```

## 4. Jalankan demo

```sh
uv run python main.py
```

Saat muncul `Pasien>`, ketik pesan berikut untuk mencoba satu alur pemesanan.

1. Ketik `Saya Nadia. Ada jadwal dokter mata tanggal 1 Desember 2026? Tampilkan jam dan ID setiap slot.`
2. Pilih salah satu ID yang tersedia. Misalnya, jika muncul `M02` pukul 14.00, ketik `Tolong pesan slot M02 jam 14.00 atas nama Nadia.`
3. Setelah mendapat kode booking seperti `RJ-001`, tanyakan `Sekarang jadwal dokter mata yang masih tersedia jam berapa?` Slot yang sudah dipesan akan hilang dari daftar yang tersedia.

Ketik `/keluar` untuk menutup demo. Untuk memeriksa hasilnya, buka `jadwal.json` dan cari ID slot yang kamu pilih. Kolom `janji` berisi nama pasien dan kode booking jika pemesanan berhasil.

Jika muncul pesan `OpenRouter menolak API key (401)`, periksa apakah key masih aktif. Jika `OPENROUTER_API_KEY` juga sudah diatur di terminal, aplikasi memakai nilai dari terminal lebih dulu. Perbarui key yang dipakai, lalu jalankan kembali `uv run python main.py`.
