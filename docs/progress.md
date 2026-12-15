# Progress Report Minggu 13

Versi kode: snapshot 15 Desember 2026 (commit hash dicantumkan di pengumpulan LMS). Seed dasar 2026; seed replikasi ke-r = 2026 + r.

## Bukti yang tersedia

| Bukti | Lokasi |
|---|---|
| Konfigurasi skenario dan seed | `config/scenarios.csv` |
| Model DES (SimPy) | `src/model.py` |
| Eksperimen dan analisis | `src/experiment.py`, `src/analysis.py` |
| Log per pasien | `results/log_pasien.csv` |
| KPI per replikasi | `results/kpi_replikasi.csv` |
| Ringkasan KPI dan CI 95% | `results/summary.csv`, `results/selisih.csv` |
| Uji V&V | `src/vv_tests.py`, `results/vv_results.csv`, `docs/vv.md` |
| Grafik | `results/figures/` |

## Hasil awal (30 replikasi per skenario, CI 95%)

| Skenario | Petugas | KPI utama: proporsi wait <= 10 menit (CI 95%) | Mean wait (menit) | Utilisasi | Biaya hipotetis per shift | Status terhadap target 90% |
|---|---|---|---|---|---|---|
| A | 1 | 13,6% (10,0% sampai 17,2%) | 57,1 | 0,965 | Rp100.000 | tidak memenuhi |
| B | 2 | 89,2% (85,2% sampai 93,2%) | 3,7 | 0,695 | Rp200.000 | belum konklusif |
| C | 3 | 99,6% (99,0% sampai 100,0%) | 0,6 | 0,471 | Rp300.000 | memenuhi |
| S_A | 1 (kedatangan +20%) | 8,9% (6,9% sampai 10,8%) | 84,9 | 0,982 | Rp100.000 | tidak memenuhi |
| S_B | 2 (kedatangan +20%) | 71,1% (63,2% sampai 79,0%) | 7,0 | 0,800 | Rp200.000 | tidak memenuhi |
| S_C | 3 (kedatangan +20%) | 98,6% (97,4% sampai 99,9%) | 1,0 | 0,547 | Rp300.000 | memenuhi |

Batas atas CI skenario C secara matematis 100,1% dari rumus t; dilaporkan sebagai 100,0% karena proporsi tidak dapat melebihi 100%.

Arti status: memenuhi bila seluruh CI >= 90%; tidak memenuhi bila seluruh CI < 90%; belum konklusif bila CI memuat 90%.

## Temuan awal

- Dengan input sintetis ini, 1 petugas tidak memenuhi target dan antrean memanjang sepanjang shift.
- 3 petugas memenuhi target pada kondisi dasar maupun sensitivitas (kedatangan +20%).
- 2 petugas berada tepat di sekitar target pada kondisi dasar (rata-rata 89,2%, CI memuat 90%), sehingga belum dapat disimpulkan. Pada sensitivitas, 2 petugas tidak memenuhi target.
- Kesimpulan hanya berlaku di antara alternatif yang diuji dan pada input sintetis; tidak ada klaim tentang klinik nyata.

## Kendala dan rencana

- Skenario B belum konklusif. Rencana minggu 14: tambahkan replikasi untuk skenario ini hanya untuk memperkecil ketidakpastian (target dan definisi KPI tidak diubah), lalu laporkan jumlah akhir replikasi dan half-width CI. Jika tetap memuat 90%, simpulkan bukti belum cukup.
- Lengkapi tinjauan mandiri (V4) dan catat masukan teman atau dosen bila ada.
- Minggu 15: laporan, rekomendasi, dan demo.

---

# Progress Report Minggu 14

Status: **Siap lanjut ke Laporan Akhir Minggu 15.** Seluruh bukti V&V (V1–V4), analisis output berpasangan dengan CI 95%, penafsiran uji sensitivitas (+20%), dan evaluasi kelemahan model telah dilengkapi.

## Pembaruan Bukti Minggu 14

| Bukti Minggu 14 | Lokasi | Status |
|---|---|---|
| Verification (V1a, V1b trace manual; V2 consistency; V3a, V3b extreme) | `src/vv_tests.py`, `results/vv_results.csv`, `docs/vv.md` | Selesai (PASS) |
| Validation terbatas (V4 tinjauan mandiri kewajaran model) | `docs/vv.md` | Selesai (dengan keterbatasan) |
| Analisis CI 95% dan perbandingan berpasangan | `results/summary.csv`, `results/selisih.csv` | Selesai |
| Penafsiran sensitivitas (+20% kedatangan) | `docs/progress.md` (bagian di bawah) | Selesai |
| Kelemahan model dan rencana perbaikan | `docs/vv.md`, `docs/progress.md` | Selesai |

## Penafsiran Perbandingan Berpasangan dan Uji Sensitivitas (R = 30)

1. **Perbandingan berpasangan (kondisi normal):**
   - `B - A` (1 ke 2 petugas): KPI utama naik +75,65 pp (CI: +70,94 s.d. +80,37 pp); mean wait turun -53,43 menit (CI: -61,49 s.d. -45,37 menit). Tidak memuat nol.
   - `C - B` (2 ke 3 petugas): KPI utama naik +10,33 pp (CI: +6,50 s.d. +14,16 pp); mean wait turun -3,07 menit (CI: -3,73 s.d. -2,41 menit). Tidak memuat nol.
2. **Penanganan Skenario B (2 petugas):**
   - Pada R = 30, KPI utama Skenario B adalah 89,23% dengan CI 95% [85,23%; 93,23%] (half-width ±4,00%) dan P90 wait 10,18 menit. Karena CI memuat 90%, bukti belum cukup untuk memastikan 2 petugas memenuhi target.
   - Jumlah replikasi akhir ditetapkan pada R = 30 (half-width CI ±4,00%). Karena CI masih memuat target 90% dan pada uji sensitivitas (+20%) kinerjanya turun jauh di bawah target (71,11%), disimpulkan bahwa bukti belum cukup untuk menyatakan 2 petugas memenuhi target.
3. **Uji sensitivitas (kedatangan +20%, rata-rata pasien naik dari 48,47 ke 57,07 per shift):**
   - Kinerja 2 petugas (`S_B`) anjlok -18,12 pp menjadi 71,11% (CI: 63,20%–79,02%) dengan utilisasi 79,97% dan P90 wait 16,03 menit, sehingga **tidak memenuhi target**.
   - Kinerja 3 petugas (`S_C`) hanya turun -0,92 pp menjadi 98,64% (CI: 97,39%–99,88%) dengan utilisasi 54,69% dan P90 wait 3,68 menit, sehingga **tetap memenuhi target**. Selisih `S_C - S_B` mencapai +27,53 pp (CI: +19,88 s.d. +35,17 pp).
   - **Batas perbandingan:** Karena jumlah pasien berubah pada beban +20%, perbandingan berpasangan hanya dilakukan antarskenario dalam kondisi beban yang sama (`S_A`, `S_B`, `S_C`), bukan lintas kondisi normal vs sensitivitas.

## Ringkasan Arah Rekomendasi Sementara

- Di antara 1, 2, dan 3 petugas pada input sintetis ini, **3 petugas (Skenario C, Rp300.000/shift)** adalah satu-satunya konfigurasi yang konsisten memenuhi target >= 90% baik pada beban normal maupun sensitivitas +20%.
- **Trade-off:** Memilih 3 petugas memerlukan tambahan biaya hipotetis Rp100.000/shift dibandingkan 2 petugas dan menghasilkan utilisasi rata-rata 47,06% pada beban normal (petugas relatif longgar), tetapi menghilangkan risiko gagal target saat pasien ramai.

## Kelemahan Model dan Rencana Perbaikan

1. **Input sepenuhnya sintetis** tanpa data observasi lapangan; hasil tidak dapat diklaim mewakili klinik nyata. *Perbaikan:* pengumpulan log timestamp aktual (datang, mulai, selesai) selama 1–2 minggu untuk *distribution fitting*.
2. **Laju kedatangan seragam (stasioner)** sepanjang 240 menit tanpa pola jam sibuk. *Perbaikan:* gunakan *Non-Stationary Poisson Process* per blok jam.
3. **Petugas identik tanpa istirahat/downtime** dan **pasien homogen murni FIFO tanpa pembatalan (*balking/reneging*)**. *Perbaikan:* bedakan pasien baru vs lama, tambahkan aturan prioritas/pembatalan, dan variasi kecepatan petugas.
4. **Biaya shift bersifat tetap** dan belum mencakup biaya lembur saat fase *drain* setelah menit ke-240. *Perbaikan:* tambahkan komponen biaya lembur proporsional terhadap waktu selesai di luar horizon.

## Rencana Minggu 15

- Menyusun laporan akhir 8–12 halaman (`report/laporan.pdf`) dan slide presentasi 6–8 halaman (`report/presentasi.pdf`).
- Menguji eksekusi bersih repository dari `README.md` untuk persiapan demo akhir dan *individual defense* Minggu 16.
