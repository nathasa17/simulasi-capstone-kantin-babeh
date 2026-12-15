# Verification dan Validation

Status: **Minggu 13-14.** Pengujian V1 sampai V3 dijalankan dengan `python src/vv_tests.py`. Ekspektasi ditulis di kepala berkas `src/vv_tests.py` **sebelum** pengujian dijalankan. Hasil lengkap ada di `results/vv_results.csv`.

## Hasil pengujian

| ID | Teknik | Input | Ekspektasi (sebelum run) | Aktual | Status |
|---|---|---|---|---|---|
| V1a | Trace manual (verification) | 1 petugas, datang (0, 1, 2), layanan (4, 4, 4) | mulai (0, 4, 8), selesai (4, 8, 12), wait (0, 3, 6) | mulai (0, 4, 8), selesai (4, 8, 12), wait (0, 3, 6) | PASS |
| V1b | Trace manual (verification) | 2 petugas, input sama | mulai (0, 1, 4), selesai (4, 5, 8), wait (0, 0, 2) | mulai (0, 1, 4), selesai (4, 5, 8), wait (0, 0, 2) | PASS |
| V2 | Consistency (verification) | 180 kombinasi skenario x replikasi dari `results/log_pasien.csv` | Pasien selesai = pasien dibangkitkan; datang <= mulai <= selesai; wait >= 0; service > 0; petugas sibuk <= kapasitas; urutan mulai mengikuti urutan datang (FIFO) | Pelanggaran: 0 pada semua pemeriksaan | PASS |
| V3a | Extreme condition | Kedatangan rata-rata 60 menit, 2 petugas, 30 replikasi | mean proporsi wait <= 10 menit >= 0,99; mean wait <= 0,5 menit | mean proporsi 1,0000; mean wait 0,0070 menit | PASS |
| V3b | Extreme condition | Kedatangan rata-rata 2 menit, 1 petugas, 30 replikasi | mean proporsi wait <= 10 menit <= 0,10; mean antrean maksimum >= 30 | mean proporsi 0,0250; mean antrean maksimum 84,67 | PASS |

Interpretasi: PASS hanya mendukung aturan yang diuji. V1 menunjukkan logika waktu mulai, selesai, dan wait benar pada dua input kecil yang dihitung tangan. V2 menunjukkan tidak ada pelanggaran konsistensi pada seluruh log. V3 menunjukkan model berperilaku searah logika pada beban ekstrem. Tidak ditemukan bug pada pengujian ini, dan tidak ada perubahan logika model akibat pengujian.

Catatan reproduksibilitas: menjalankan `python src/experiment.py` dua kali menghasilkan `results/summary.csv` yang identik (seed sama).

## Validation (V4): tinjauan mandiri

Peninjau adalah penulis sendiri, sehingga tinjauan ini tidak independen dan penulis bukan ahli proses klinik. Jika ada masukan dari teman atau dosen, tambahkan nama (atau inisial), tanggal, dan catatan, lalu ubah label menjadi face validation oleh peninjau.

| No | Pertanyaan | Jawaban | Tanggal |
|---|---|---|---|
| 1 | Apakah alur datang, antre, dilayani, selesai sesuai proses pendaftaran? | [isi sendiri] | [tanggal] |
| 2 | Apakah beban (kedatangan tiap 5 menit, layanan 7 menit) masuk akal sebagai gambaran hipotetis? | [isi sendiri] | [tanggal] |
| 3 | Apakah hasil tiap skenario bergerak searah logika (lebih banyak petugas, waktu tunggu tidak naik)? | Searah logika pada run: proporsi wait <= 10 menit naik dari A ke B ke C dan mean wait turun (lihat `results/summary.csv`). Ini tidak membuktikan kecocokan dengan klinik nyata. | [tanggal] |

Pertanyaan 1 dan 2 harus dijawab sendiri oleh penulis; jawabannya tidak diisi di sini.

## Keterbatasan validasi

Input sintetis: studi bersifat hipotetis dan belum divalidasi dengan data atau operator klinik nyata.
