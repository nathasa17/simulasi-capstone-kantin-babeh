# Capstone Simulasi Sistem: Jumlah Petugas Pendaftaran Klinik (Hipotetis)

Tugas capstone mata kuliah Simulasi Sistem (dosen: Agus Barlianto, M.Kom), dikerjakan secara individu.

## Identitas dan peran

| NIM | Nama | Peran |
|---|---|---|
| 2313000005 | Nabila Shandy Nathasa | Pengerjaan mandiri; penanggung jawab seluruh keluaran |

## Masalah, keputusan, KPI, dan scope

Keputusan: memilih jumlah petugas pendaftaran (1, 2, atau 3) pada satu shift klinik hipotetis (menit 0 sampai 240; kedatangan berhenti pada menit ke-240, lalu drain). KPI utama: rata-rata proporsi harian pasien dengan wait <= 10 menit; target >= 90% (asumsi latihan). Rincian: `docs/proposal.md`, `docs/model-konseptual.md`, `docs/experiment-plan.md`.

## Status

**Minggu 13: baseline dan eksperimen awal berjalan.** Pengujian V1 sampai V3 lulus; tinjauan mandiri (V4) dan analisis lanjutan dikerjakan di minggu 14. Ringkasan bukti: `docs/progress.md`.

## Versi dan dependensi

Python 3.12; paket di `requirements.txt` (simpy, numpy, pandas, scipy, matplotlib).

## Cara menjalankan (dari kernel atau terminal baru)

Cara cepat: klik dua kali `jalankan.bat` (Windows) atau jalankan `./jalankan.sh` (Mac/Linux). Skrip memasang paket, menjalankan semua skenario, lalu uji V&V.

Cara manual (dari folder utama repo):

```
pip install -r requirements.txt
python src/experiment.py     # semua skenario di config/scenarios.csv -> folder results/
python src/vv_tests.py       # uji V&V -> results/vv_results.csv
```

Urutan harus `experiment.py` dulu, karena `vv_tests.py` membaca `results/log_pasien.csv`. Menjalankan ulang pada lingkungan yang sama menghasilkan keluaran identik karena seed tetap. Versi Python dan pustaka yang dipakai disimpan di `results/versi.txt`; versi pustaka yang berbeda dapat menggeser angka pada desimal ke-4 atau ke-5, sehingga angka laporan harus berasal dari `results/summary.csv` hasil run yang dikumpulkan.

## File konfigurasi dan aturan seed

- Konfigurasi: `config/scenarios.csv` (petugas, parameter input, horizon, replikasi, seed, target, tarif).
- Seed replikasi ke-r = seed dasar (2026) + r, sama untuk semua skenario. Kedatangan dan lama layanan memakai dua aliran acak terpisah sehingga pasien yang sama memiliki kebutuhan layanan yang sama di setiap skenario (input berpasangan).

## Lokasi keluaran dan cara mereproduksi tabel utama

- `results/summary.csv`: KPI dan CI 95% antarreplikasi per skenario (sumber tabel hasil).
- `results/selisih.csv`: CI selisih KPI antarskenario (replikasi berpasangan).
- `results/kpi_replikasi.csv`, `results/log_pasien.csv`: data mentah.
- `results/vv_results.csv`: hasil uji V&V.
- `results/figures/`: grafik.

## Dokumen

- Proposal: `docs/proposal.md`; model: `docs/model-konseptual.md`; eksperimen: `docs/experiment-plan.md`; data: `docs/data-dictionary.md`, `data/README.md`; V&V: `docs/vv.md`; progres: `docs/progress.md`; kontribusi: `docs/contributions.md`.

## Limitation

Input sintetis (bukan data klinik nyata); satu jenis pasien; petugas identik; tanpa pembatalan; laju kedatangan seragam sepanjang shift; biaya petugas hipotetis. Hasil hanya menunjukkan perilaku model dan hanya berlaku di antara alternatif yang diuji.

## Sumber dan bantuan

Sumber dan Bantuan:
- Sumber dan bantuan: materi kuliah Simulasi Sistem dan panduan capstone dosen.
- Bantuan AI (Claude, Anthropic) digunakan untuk membantu menyusun kerangka, petunjuk diagram alur, serta usulan parameter input sintetis. Isi diperiksa dan disesuaikan oleh penulis dengan membandingkannya terhadap panduan dosen dan materi kuliah, dan keputusan akhir (topik, KPI, target, parameter, dan skenario) ditetapkan oleh penulis.


> Repository ini tidak berisi password, token, atau data identitas pasien.
