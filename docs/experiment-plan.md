# Rencana Eksperimen

Status: **Minggu 12, rencana.** Belum ada model yang dijalankan dan belum ada hasil. Pemenang tidak ditetapkan sebelum eksperimen dijalankan.

## Pertanyaan keputusan

Berapa jumlah petugas pendaftaran paling sedikit (1, 2, atau 3) yang memenuhi target KPI utama pada satu shift klinik hipotetis?

## KPI

- **KPI utama:** rata-rata proporsi harian pasien dengan wait <= 10 menit. Target >= 90% (target latihan berstatus asumsi, tidak diubah setelah hasil terlihat).
- **KPI pendukung:** rata-rata wait, persentil ke-90 wait, panjang antrean maksimum, utilisasi petugas, dan biaya petugas hipotetis per shift (jumlah petugas x Rp100.000, asumsi).

## Skenario

| ID | Skenario | Yang berubah dari baseline | Dikontrol | Seed/replikasi |
|---|---|---|---|---|
| A | Baseline: 1 petugas | Acuan | Distribusi input, horizon 240 menit, aturan FIFO | 30 replikasi awal; seed replikasi ke-r = 2026 + r |
| B | 2 petugas | Jumlah petugas | Sama dengan A | Seed sama dengan A |
| C | 3 petugas | Jumlah petugas | Sama dengan A | Seed sama dengan A |
| S | Sensitivitas: kedatangan naik 20% | Laju kedatangan naik 20% (mean antar-kedatangan 5 menit menjadi sekitar 4,17 menit), semua skenario | Distribusi dan parameter lama layanan, horizon | Seed sama; populasi pasien berbeda sehingga perbandingan dijelaskan terpisah |

## Pengaturan DES

- Jenis studi: terminating, satu shift per replikasi, mulai dari kondisi kosong (kondisi awal adalah bagian masalah, jadi tidak ada warm-up).
- Kedatangan berhenti pada menit ke-240. Pasien yang sudah masuk tetap dilayani sampai selesai (drain).
- Aturan antrean: satu antrean bersama, FIFO. Tidak ada pembatalan.
- Wait dihitung setelah drain: waktu mulai dilayani dikurangi waktu tiba.

## Mengendalikan acak

Pasien yang sama pada replikasi yang sama memakai kebutuhan layanan yang sama di semua skenario (input berpasangan), sehingga perbedaan hasil berasal dari konfigurasi, bukan dari acak. Seed dan konfigurasi tiap run disimpan.

## Analisis output

- Satu nilai KPI per replikasi menjadi satu observasi.
- CI 95% (distribusi t) untuk rata-rata KPI tiap skenario.
- CI 95% untuk selisih KPI antarskenario pada replikasi berpasangan. CI yang memuat nol belum membuktikan kedua skenario setara.
- Jumlah replikasi awal 30 bukan jaminan presisi. Jumlah akhir dan half-width CI dilaporkan; replikasi ditambah bila ketidakpastian terlalu besar untuk keputusan.
- Jika pada suatu replikasi tidak ada pasien, KPI replikasi itu tidak terdefinisi dan jumlah replikasi valid dilaporkan.

## Rencana V&V (minimal tiga dilakukan di minggu 14)

| ID | Teknik | Ekspektasi (ditulis sebelum run) | Bukti |
|---|---|---|---|
| V1 | Trace manual (verification) | Satu petugas, kedatangan (0, 1, 2), layanan (4, 4, 4): mulai (0, 4, 8), selesai (4, 8, 12), wait (0, 3, 6) | Tabel input, hitungan manual, log |
| V2 | Consistency (verification) | Pasien masuk = pasien selesai; datang <= mulai <= selesai; wait >= 0; petugas sibuk <= jumlah petugas | Assertion dan output pemeriksaan |
| V3 | Extreme condition | Beban sangat ringan: antrean hampir nol. Beban sangat berat pada 1 petugas: antrean tumbuh | Input, hasil, interpretasi |
| V4 | Tinjauan mandiri kewajaran model (validation terbatas) | Penulis meninjau kewajaran alur, asumsi, dan parameter; keterbatasan (tidak independen, bukan ahli klinik) dicatat | Daftar pertanyaan dan jawaban di docs/vv.md |

## Batas klaim

Input sintetis, sehingga hasil hanya menunjukkan perilaku model dan tidak mewakili klinik nyata. Rekomendasi hanya berlaku di antara alternatif yang diuji. Jika tidak ada skenario yang memenuhi target, hal itu dilaporkan sebagai hasil yang sah.
