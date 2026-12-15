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
