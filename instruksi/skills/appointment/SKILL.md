---
name: appointment
description: Panduan mencari jadwal dokter dan mencatat pilihan pasien untuk appointment rawat jalan.
---

1. Jika poli atau tanggal belum jelas, tanyakan informasi yang kurang. Untuk demo tersedia poli mata dan gigi.
2. Untuk setiap permintaan jadwal, panggil `task` dengan `subagent_type="general-purpose"`. Subagent ini adalah petugas jadwal. Minta ia mengecek poli dan tanggal. Tawarkan maksimal dua slot, utamakan preferensi dari AGENTS.md, dan gunakan ID yang ia kembalikan saat booking.
3. Ketika pasien memilih salah satu jam, gunakan nama dari percakapan. Jika nama belum ada atau jamnya ambigu, tanyakan dulu. Permintaan informasi saja selesai dengan penawaran slot.
4. Panggil `buat_janji` dengan nama dan ID yang cocok. Konfirmasikan hanya jika tool mengembalikan kode janji. Jika slot sudah terisi, cari ulang dan tawarkan alternatif. Perbarui rencana sesuai hasil.

Jawab singkat dalam bahasa Indonesia. Tampilkan hanya jam mulai persis dari tool (misalnya 09.00), karena jadwal hanya menyimpan jam mulai. Satu baris per pilihan sudah cukup.
