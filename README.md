# Capstone Simulasi Sistem: Jumlah Petugas Pendaftaran Klinik (Hipotetis)

Tugas capstone mata kuliah Simulasi Sistem (dosen: Agus Barlianto, M.Kom), dikerjakan secara individu.

## Identitas dan peran

| NIM | Nama | Peran |
|---|---|---|
| 2313000005 | Nabila Shandy Nathasa | Pengerjaan mandiri; penanggung jawab seluruh keluaran |

## Masalah dan keputusan

Loket pendaftaran klinik melayani pasien yang datang pada waktu acak dengan lama layanan yang bervariasi. Studi ini bersifat hipotetis dan tidak mewakili klinik tertentu.

- **Sistem yang dipelajari:** antrean pendaftaran pasien di satu loket klinik hipotetis selama satu shift pendaftaran 16.00 sampai 20.00, dari pasien tiba di antrean sampai selesai didaftarkan, tanpa keputusan klinis.
- **Keputusan yang dibantu:** memilih jumlah petugas pendaftaran yang bertugas (1, 2, atau 3).
- **Mengapa simulasi:** kedatangan dan lama layanan bersifat acak dan berinteraksi di antrean, sehingga sulit dihitung manual.

## Tujuan, KPI, dan scope

- **Tujuan:** membandingkan konfigurasi 1, 2, dan 3 petugas berdasarkan waktu tunggu pasien, lalu menentukan jumlah petugas paling sedikit yang memenuhi target. Jika tidak ada yang memenuhi target, hasilnya dilaporkan apa adanya.
- **KPI utama:** rata-rata proporsi harian pasien dengan waktu tunggu paling lama 10 menit.
  - Formula: `p_r = pasien dengan wait <= 10 menit / pasien yang dilayani` pada replikasi r. KPI adalah rata-rata `p_r` dari seluruh replikasi.
  - Wait: waktu mulai dilayani dikurangi waktu tiba di antrean (menit).
  - Populasi dan horizon: semua pasien yang tiba selama shift; satu replikasi mewakili satu shift.
  - Target: >= 90%. Ini target latihan berstatus asumsi, bukan standar industri, dan tidak diubah setelah hasil terlihat.
- **KPI pendukung:** rata-rata waktu tunggu, persentil ke-90 waktu tunggu, panjang antrean maksimum, utilisasi petugas, dan biaya petugas hipotetis per shift (tarif Rp100.000 per petugas per shift, asumsi penulis).
- **Dalam model:** satu antrean bersama (FIFO), petugas identik, pasien berhenti datang pada menit ke-240, lalu antrean diselesaikan sampai kosong (drain). Studi bersifat terminating dan mulai dari kondisi kosong.
- **Di luar model:** konsultasi dokter, apotek, pembayaran, keputusan klinis, pembatalan, dan pendaftaran daring.

## Metode dan rencana input

- **Metode:** Discrete-Event Simulation (DES) dengan Python dan SimPy.
- **Skenario:** A (baseline, 1 petugas), B (2 petugas), C (3 petugas), ditambah satu uji sensitivitas berupa kedatangan naik 20%.
- **Replikasi:** 30 replikasi awal per skenario dengan seed dicatat, lalu CI 95% untuk rata-rata KPI dan selisih antarskenario. Jumlah akhir ditentukan dari lebar CI.
- **Input:** jarak antar kedatangan dan lama layanan, keduanya **sintetis (hipotetis)**: jarak antar kedatangan eksponensial dengan mean 5 menit, lama layanan lognormal dengan mean 7 menit dan simpangan baku 3 menit, seed dasar 2026. Alasan dan batas generalisasi dicatat di `docs/data-dictionary.md`. Tidak ada data pribadi pasien.
- **V&V yang direncanakan:** trace manual, consistency check, extreme condition, dan tinjauan mandiri kewajaran model (minimal tiga dipilih).

## Status

**Minggu 12: proposal. Baseline belum diimplementasikan.**

## Dokumen

- Proposal: [docs/proposal.md](docs/proposal.md)
- Model konseptual: [docs/model-konseptual.md](docs/model-konseptual.md)
- Rencana eksperimen: [docs/experiment-plan.md](docs/experiment-plan.md)
- Rencana V&V: [docs/vv.md](docs/vv.md)
- Kamus data: [docs/data-dictionary.md](docs/data-dictionary.md)
- Kontribusi: [docs/contributions.md](docs/contributions.md)

## Rencana minggu 13

1. Membuat file konfigurasi (horizon, parameter kedatangan dan layanan, jumlah petugas, KPI, target, seed).
2. Menulis simulasi SimPy yang memisahkan pembangkit input, proses, pengukuran KPI, dan analisis.
3. Menguji dengan input kecil yang dihitung manual, lalu menjalankan baseline dan satu alternatif dengan input setara.
4. Menyimpan log per pasien (ID, datang, mulai, selesai, service, wait, status) beserta ringkasan KPI.
5. Menambahkan kode dan hasil ke repo, lalu mengumpulkan progress report.

## Sumber dan bantuan

Sumber dan Bantuan:
- Sumber dan bantuan: materi kuliah Simulasi Sistem dan panduan capstone dosen.
- Bantuan AI (Claude, Anthropic) digunakan untuk membantu menyusun kerangka, petunjuk diagram alur, serta usulan parameter input sintetis. Isi diperiksa dan disesuaikan oleh penulis dengan membandingkannya terhadap panduan dosen dan materi kuliah, dan keputusan akhir (topik, KPI, target, parameter, dan skenario) ditetapkan oleh penulis.


> Repository ini tidak berisi password, token, atau data identitas pasien.
