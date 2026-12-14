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
| S | Sensitivitas: kedatangan naik 20% | Mean antar-kedatangan 5 menit menjadi sekitar 4,17 menit (semua skenario) | Distribusi dan parameter lama layanan, horizon | Seed sama; populasi pasien berbeda sehingga perbandingan dijelaskan terpisah |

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

| Teknik | Rencana uji dan ekspektasi (ditulis sebelum run) | Bukti yang disimpan |
|---|---|---|
| Trace/manual (verification) | Satu petugas, kedatangan (0, 1, 2), layanan (4, 4, 4); mulai (0, 4, 8), selesai (4, 8, 12), wait (0, 3, 6) dihitung tangan lalu dibandingkan dengan log. | Tabel input, hitungan manual, log |
| Consistency (verification) | Jumlah pasien masuk sama dengan yang selesai; datang <= mulai <= selesai; wait tidak negatif; petugas sibuk tidak melebihi kapasitas. | Assertion dan output pemeriksaan |
| Extreme condition | Beban sangat ringan menghasilkan antrean hampir nol; beban sangat berat pada 1 petugas menghasilkan antrean tumbuh. | Input, hasil, interpretasi |
| Tinjauan mandiri kewajaran model (validation terbatas) | Penulis meninjau kewajaran alur, asumsi, dan parameter input terhadap pengetahuan umum tentang antrean pendaftaran. Pertanyaan yang diperiksa: apakah alur datang, antre, dilayani, selesai sesuai proses pendaftaran; apakah beban (kedatangan tiap 5 menit, layanan 7 menit) masuk akal sebagai gambaran hipotetis; dan apakah hasil di tiap skenario bergerak searah logika (lebih banyak petugas, waktu tunggu tidak naik). Keterbatasan: peninjau adalah penulis sendiri sehingga tidak independen, dan bukan ahli proses klinik. | Daftar pertanyaan tinjauan beserta jawaban dan tanggalnya di docs/vv.md. Bila ada, masukan dari sesi feedback kelas ditambahkan. |

## Batas klaim

Input sintetis, sehingga hasil hanya menunjukkan perilaku model dan tidak mewakili klinik nyata. Rekomendasi hanya berlaku di antara alternatif yang diuji. Jika tidak ada skenario yang memenuhi target, hal itu dilaporkan sebagai hasil yang sah.
