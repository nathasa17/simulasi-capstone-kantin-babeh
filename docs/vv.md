# Verification dan Validation

Status: **Minggu 14 (Lengkap).** Pengujian verification (V1 sampai V3) dijalankan dengan `python src/vv_tests.py`. Ekspektasi ditulis di kepala berkas `src/vv_tests.py` **sebelum** pengujian dijalankan, dan hasil lengkap tersimpan di `results/vv_results.csv`. Pengujian validation terbatas (V4) serta evaluasi kelemahan model telah dilengkapi oleh penulis.

---

## 1. Hasil Pengujian Verification (V1–V3)

| ID | Teknik | Input | Ekspektasi (sebelum run) | Aktual | Status |
|---|---|---|---|---|---|
| V1a | Trace manual (verification) | 1 petugas, datang (0, 1, 2), layanan (4, 4, 4) | mulai (0, 4, 8), selesai (4, 8, 12), wait (0, 3, 6) | mulai (0, 4, 8), selesai (4, 8, 12), wait (0, 3, 6) | PASS |
| V1b | Trace manual (verification) | 2 petugas, input sama | mulai (0, 1, 4), selesai (4, 5, 8), wait (0, 0, 2) | mulai (0, 1, 4), selesai (4, 5, 8), wait (0, 0, 2) | PASS |
| V2 | Consistency (verification) | 180 kombinasi skenario x replikasi dari `results/log_pasien.csv` | Pasien selesai = pasien dibangkitkan; datang <= mulai <= selesai; wait >= 0; service > 0; petugas sibuk <= kapasitas; urutan mulai mengikuti urutan datang (FIFO) | Pelanggaran: 0 pada semua pemeriksaan (`konservasi`, `urutan_waktu`, `wait_negatif`, `service_nonpositif`, `kapasitas`, `fifo`) | PASS |
| V3a | Extreme condition (verification) | Kedatangan rata-rata 60 menit, 2 petugas, 30 replikasi | mean proporsi wait <= 10 menit >= 0,99; mean wait <= 0,5 menit | mean proporsi 1,0000; mean wait 0,0070 menit | PASS |
| V3b | Extreme condition (verification) | Kedatangan rata-rata 2 menit, 1 petugas, 30 replikasi | mean proporsi wait <= 10 menit <= 0,10; mean antrean maksimum >= 30 | mean proporsi 0,0250; mean antrean maksimum 84,67 | PASS |

**Interpretasi Verification:**
- Status PASS hanya mendukung aturan yang diuji.
- **V1 (Trace manual)** menunjukkan logika perhitungan waktu mulai, selesai, dan waktu tunggu sesuai dengan hitungan tangan pada dua input deterministik kecil.
- **V2 (Consistency)** menunjukkan tidak ada pelanggaran konservasi entitas, urutan waktu, kapasitas petugas, maupun disiplin antrean FIFO pada seluruh 180 run.
- **V3 (Extreme condition)** menunjukkan model berperilaku searah logika pada kondisi beban sangat ringan maupun sangat berat.
- Tidak ditemukan bug pada seluruh pengujian ini, sehingga tidak dilakukan perubahan logika model akibat pengujian.

**Catatan Reproduksibilitas:**
Menjalankan `python src/experiment.py` dua kali dari lingkungan bersih dengan konfigurasi dan seed yang sama (`seed = 2026 + r`) menghasilkan berkas `results/summary.csv` yang identik.

---

## 2. Validation Terbatas (V4): Tinjauan Mandiri Kewajaran Model

**Peninjau:** Nabila Shandy Nathasa (Penulis / Pengembang Model).  
Karena peninjau adalah penulis sendiri, tinjauan ini tidak independen dan penulis bukan ahli proses klinik. Jika terdapat masukan dari teman atau dosen pada sesi monitoring, tambahkan nama (atau inisial), tanggal, dan catatan masukan di bawah tabel ini, lalu sesuaikan label menjadi *face validation* oleh peninjau.

| No | Pertanyaan Tinjauan | Jawaban | Tanggal |
|---|---|---|---|
| 1 | Apakah alur datang, antre, dilayani, selesai sesuai proses pendaftaran? | Ya, alur ini sudah sesuai untuk memodelkan loket pendaftaran fisik dengan satu antrean bersama (FIFO). Pasien tiba, menunggu jika seluruh petugas sibuk, dilayani oleh satu petugas hingga proses pendaftaran selesai, lalu keluar dari batas model. Pengecualian proses klinis (dokter, apotek, pembayaran) sudah tepat agar model fokus pada keputusan jumlah petugas loket. | 15 Desember 2026 |
| 2 | Apakah beban (kedatangan tiap 5 menit, layanan 7 menit) masuk akal sebagai gambaran hipotetis? | Masuk akal untuk studi hipotetis satu shift sore (16.00–20.00, 240 menit). Rata-rata kedatangan tiap 5 menit menghasilkan sekitar 48 pasien per shift, dan durasi layanan rata-rata 7 menit (SD 3 menit) wajar untuk proses verifikasi data serta input administrasi. Kombinasi ini menghasilkan beban tawaran sekitar 1,4 petugas (7/5), sehingga cukup padat untuk memperlihatkan perbedaan kinerja antara 1, 2, dan 3 petugas. | 15 Desember 2026 |
| 3 | Apakah hasil tiap skenario bergerak searah logika (lebih banyak petugas, waktu tunggu tidak naik)? | Searah logika pada run: proporsi wait <= 10 menit naik dari A (13,6%) ke B (89,2%) ke C (99,6%) dan mean wait turun dari 57,1 menit ke 3,7 menit ke 0,6 menit (lihat `results/summary.csv`). Hal ini menunjukkan konsistensi arah perilaku model, tetapi tidak membuktikan kecocokan dengan klinik nyata. | 1
