# PROPOSAL CAPSTONE SIMULASI SISTEM

**Penentuan Jumlah Petugas Pendaftaran Klinik Hipotetis dengan**

**Discrete-Event Simulation**

Nama : Nabila Shandy Nathasa

NIM : 2313000005

Mata Kuliah : Simulasi Sistem

Dosen : Agus Barlianto, M.Kom

|        |            |                       |                                                       |
|--------|------------|-----------------------|-------------------------------------------------------|
| **No** | **NIM**    | **Nama**              | **Peran**                                             |
| 1      | 2313000005 | Nabila Shandy Nathasa | Pengerjaan mandiri; penanggung jawab seluruh keluaran |

## 1. Masalah dan Keputusan

> Loket pendaftaran klinik melayani pasien yang datang pada waktu acak dengan lama layanan yang bervariasi. Jika petugas terlalu sedikit, antrean memanjang; jika terlalu banyak, biaya petugas bertambah. Studi ini bersifat hipotetis dan tidak mewakili klinik tertentu.

1)  Sistem yang dipelajari adalah antrean pendaftaran pasien di satu loket klinik hipotetis selama satu shift pendaftaran 16.00 sampai 20.00, dalam batas dari pasien tiba di antrean pendaftaran sampai selesai didaftarkan, tanpa keputusan klinis.

2)  Keputusan yang ingin dibantu adalah memilih jumlah petugas pendaftaran yang bertugas: 1, 2, atau 3.

3)  Simulasi dibutuhkan karena kedatangan pasien dan lama layanan bersifat acak dan berinteraksi di antrean, dan hasilnya akan dinilai memakai proporsi pasien dengan waktu tunggu paling lama 10 menit.

## 2. Tujuan, KPI, dan Boundary

> Tujuan: membandingkan konfigurasi 1, 2, dan 3 petugas berdasarkan waktu tunggu pasien, lalu menentukan jumlah petugas paling sedikit yang memenuhi target. Jika tidak ada yang memenuhi target, hal itu dilaporkan apa adanya.

## KPI utama

|                      |                                                                                                                                              |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **Komponen**         | **Definisi**                                                                                                                                 |
| Nama KPI             | Rata-rata proporsi harian pasien dengan waktu tunggu ≤ 10 menit                                                                              |
| Formula              | Untuk replikasi r: p_r = (jumlah pasien dengan wait ≤ 10 menit) / (jumlah pasien yang dilayani). KPI = rata-rata p_r dari seluruh replikasi. |
| Wait                 | Waktu mulai dilayani dikurangi waktu tiba di antrean (menit).                                                                                |
| Populasi dan horizon | Semua pasien yang tiba selama shift; satu replikasi mewakili satu shift pendaftaran.                                                         |
| Target               | KPI ≥ 90%. Ini target latihan berstatus asumsi, bukan standar industri, dan tidak diubah setelah hasil terlihat.                             |

> KPI pendukung: rata-rata waktu tunggu (menit), persentil ke-90 waktu tunggu, panjang antrean maksimum, utilisasi petugas, dan biaya petugas hipotetis per shift (jumlah petugas × tarif Rp100.000 per petugas, berstatus asumsi) sebagai pembanding sumber daya.

## Boundary

- Awal proses: pasien tiba di antrean loket pendaftaran. Akhir proses: pasien selesai didaftarkan.

- Horizon: satu shift 16.00 sampai 20.00 (240 menit). Pasien berhenti datang pada menit ke-240, lalu pasien yang masih antre tetap diselesaikan (drain). Studi bersifat terminating dan mulai dari kondisi kosong.

- Dikecualikan: konsultasi dokter, apotek, pembayaran, keputusan klinis, pasien yang membatalkan, dan pendaftaran daring. Pengaruh dari luar masuk hanya sebagai input pola kedatangan.

## 3. Asumsi dan Dampaknya

|                                                                      |                                                                             |
|----------------------------------------------------------------------|-----------------------------------------------------------------------------|
| **Asumsi**                                                           | **Dampak jika tidak berlaku**                                               |
| Satu antrean bersama, urutan datang (FIFO), satu pasien per petugas. | Prioritas atau antrean terpisah mengubah waktu tunggu per kelompok pasien.  |
| Semua petugas identik dan selalu tersedia selama shift.              | Perbedaan kecepatan atau istirahat membuat kapasitas tampak terlalu tinggi. |
| Tidak ada pasien yang membatalkan atau pergi dari antrean.           | Waktu tunggu pada beban tinggi dapat tampak lebih buruk dari kenyataan.     |
| Satu jenis pasien dengan distribusi lama layanan yang sama.          | Pasien baru dan lama yang berbeda durasinya tidak tertangkap.               |
| Laju kedatangan dianggap seragam sepanjang shift.                    | Jam ramai tidak tertangkap; diuji lewat sensitivitas.                       |

## 4. Model Konseptual

> Alur proses: Pasien tiba → antre (FIFO) → petugas tersedia? → dilayani (pendaftaran) → selesai. Diagram alur ada di [docs/model-konseptual.md](model-konseptual.md)

![Alur proses pendaftaran klinik](alur-proses.png)

|                |                                                                     |
|----------------|---------------------------------------------------------------------|
| **Elemen DES** | **Isi**                                                             |
| Entity         | Pasien (atribut: ID, waktu tiba, waktu mulai, waktu selesai, wait). |
| Event          | Pasien tiba; mulai dilayani; selesai dilayani.                      |
| Aktivitas      | Pendaftaran di loket (durasi acak).                                 |
| Resource       | Petugas pendaftaran, kapasitas 1, 2, atau 3 sesuai skenario.        |
| State          | Panjang antrean; jumlah petugas sibuk; waktu simulasi.              |
| Aturan antrean | FIFO, satu antrean bersama, tanpa prioritas.                        |

## 5. Kebutuhan Data dan Rencana Input

|                        |                                                        |                                                    |                                                                   |                                                                 |
|------------------------|--------------------------------------------------------|----------------------------------------------------|-------------------------------------------------------------------|-----------------------------------------------------------------|
| **Variabel**           | **Definisi/unit**                                      | **Sumber/status**                                  | **Input model**                                                   | **Risiko dan cadangan**                                         |
| Jarak antar kedatangan | Selang antara dua pasien berurutan (menit)             | Sintetis (hipotetis), parameter ditentukan penulis | Eksponensial dengan mean 5 menit; seed dasar 2026                 | Pola jam ramai tidak tertangkap; diuji lewat sensitivitas       |
| Lama layanan           | Dari mulai dilayani sampai selesai didaftarkan (menit) | Sintetis (hipotetis), parameter ditentukan penulis | Lognormal, mean 7 menit dan simpang baku 3 menit; seed dasar 2026 | Tidak diverifikasi dengan data nyata; dinyatakan sebagai asumsi |
| Jumlah petugas         | Banyak petugas aktif                                   | Keputusan (skenario)                               | 1, 2, 3                                                           | Tidak ada                                                       |
| Durasi shift           | Panjang shift pendaftaran (menit)                      | Asumsi                                             | 240 menit                                                         | Disesuaikan bila berubah                                        |

Alasan memilih parameter: beban dibuat cukup padat agar jumlah petugas berpengaruh. Dengan rata-rata satu pasien tiba tiap 5 menit dan layanan 7 menit, beban tawaran sekitar 1,4 petugas (7/5), atau sekitar 48 pasien per shift. Perkiraan aritmetika ini bukan hasil simulasi: 1 petugas berada di bawah kebutuhan, 2 petugas terpakai sekitar 70%, dan 3 petugas sekitar 47%. Seed replikasi ke-r adalah 2026 + r, sama untuk semua skenario. Karena seluruh input sintetis, hasil hanya menunjukkan perilaku model dan tidak diklaim mewakili klinik nyata. Tidak ada data pribadi pasien yang dipakai.

## 6. Rencana Eksperimen

|        |                                   |                                  |                                        |                                        |
|--------|-----------------------------------|----------------------------------|----------------------------------------|----------------------------------------|
| **ID** | **Skenario**                      | **Yang berubah**                 | **Dikontrol**                          | **Replikasi/seed**                     |
| A      | Baseline: 1 petugas               | Acuan                            | Distribusi input, horizon, aturan FIFO | 30 replikasi awal; seed dicatat        |
| B      | 2 petugas                         | Jumlah petugas                   | Sama dengan A                          | Seed sama dengan A                     |
| C      | 3 petugas                         | Jumlah petugas                   | Sama dengan A                          | Seed sama dengan A                     |
| S      | Sensitivitas: kedatangan naik 20% | Laju kedatangan (semua skenario) | Durasi layanan, horizon                | Seed sama; jelaskan batas perbandingan |

- Pengaturan DES: pasien berhenti datang pada menit ke-240; run berlanjut sampai antrean kosong (drain); kondisi awal kosong; tidak ada pembatalan.

- Dampak konfigurasi dibedakan dari acak dengan memakai seed dan kebutuhan layanan yang sama antarskenario pada replikasi yang sama. Untuk skenario S, populasi pasien berbeda sehingga perbandingan dijelaskan terpisah.

- Analisis output: satu KPI per replikasi, CI 95% untuk rata-rata, dan CI selisih antarskenario. Jumlah akhir replikasi dan half-width CI dilaporkan; replikasi ditambah bila ketidakpastian terlalu besar.

- Hasil dan pemenang tidak ditetapkan sebelum model dijalankan.

## 7. Rencana Verification dan Validation

| Teknik | Rencana uji dan ekspektasi (ditulis sebelum run) | Bukti yang disimpan |
|---|---|---|
| Trace/manual (verification) | Satu petugas, kedatangan (0, 1, 2), layanan (4, 4, 4); mulai (0, 4, 8), selesai (4, 8, 12), wait (0, 3, 6) dihitung tangan lalu dibandingkan dengan log. | Tabel input, hitungan manual, log |
| Consistency (verification) | Jumlah pasien masuk sama dengan yang selesai; datang <= mulai <= selesai; wait tidak negatif; petugas sibuk tidak melebihi kapasitas. | Assertion dan output pemeriksaan |
| Extreme condition | Beban sangat ringan menghasilkan antrean hampir nol; beban sangat berat pada 1 petugas menghasilkan antrean tumbuh. | Input, hasil, interpretasi |
| Tinjauan mandiri kewajaran model (validation terbatas) | Penulis meninjau kewajaran alur, asumsi, dan parameter input terhadap pengetahuan umum tentang antrean pendaftaran. Pertanyaan yang diperiksa: apakah alur datang, antre, dilayani, selesai sesuai proses pendaftaran; apakah beban (kedatangan tiap 5 menit, layanan 7 menit) masuk akal sebagai gambaran hipotetis; dan apakah hasil di tiap skenario bergerak searah logika (lebih banyak petugas, waktu tunggu tidak naik). Keterbatasan: peninjau adalah penulis sendiri sehingga tidak independen, dan bukan ahli proses klinik. | Daftar pertanyaan tinjauan beserta jawaban dan tanggalnya di docs/vv.md. Bila ada, masukan dari sesi feedback kelas ditambahkan. |

Minimal tiga teknik dipilih dari tabel ini sesuai yang dapat dipertanggungjawabkan. Bila tidak ada bug ditemukan, hal itu ditulis dengan bukti.

## 8. Repository dan Jadwal

> Repository: [nathasa17/simulasi-capstone-pendaftaran-klinik](https://github.com/nathasa17/simulasi-capstone-pendaftaran-klinik). Struktur minggu 12: README.md, docs/proposal.md, docs/model-konseptual.md, docs/experiment-plan.md, docs/data-dictionary.md, dan docs/contributions.md. Status: Minggu 12 berupa proposal; baseline belum diimplementasikan.

|            |                                                                        |
|------------|------------------------------------------------------------------------|
| **Minggu** | **Target**                                                             |
| 12         | Proposal, presentasi, repository                                       |
| 13         | Config, baseline SimPy berjalan, log, satu alternatif, progress report |
| 14         | Tiga bentuk V&V, 30 replikasi tiap skenario, CI, sensitivitas          |
| 15         | Laporan 8 sampai 12 halaman, slide, demo, rekomendasi dan limitation   |

## 9. Keterbatasan serta Sumber dan Bantuan

- Input sintetis; hasil hanya menunjukkan perilaku model dan tidak mewakili klinik nyata.

- Satu jenis pasien, petugas identik, dan tanpa pembatalan; pola jam ramai belum dimodelkan.

- Biaya petugas bersifat hipotetis dan tidak mencakup lembur atau biaya lain.
