## Validation (V4): tinjauan mandiri

Peninjau adalah penulis sendiri (Nabila Shandy Nathasa), sehingga tinjauan ini tidak independen dan penulis bukan ahli proses klinik. Jika ada masukan dari teman atau dosen pada sesi monitoring, tambahkan nama (atau inisial), tanggal, dan catatan, lalu ubah label menjadi face validation oleh peninjau.

| No | Pertanyaan | Jawaban | Tanggal |
|---|---|---|---|
| 1 | Apakah alur datang, antre, dilayani, selesai sesuai proses pendaftaran? | Ya, alur ini sudah sesuai untuk memodelkan loket pendaftaran fisik dengan satu antrean bersama (FIFO). Pasien tiba, menunggu jika seluruh petugas sibuk, dilayani oleh satu petugas hingga proses pendaftaran selesai, lalu keluar dari batas model. Pengecualian proses klinis (dokter, apotek, pembayaran) sudah tepat agar model fokus pada keputusan jumlah petugas loket. | 15 Desember 2026 |
| 2 | Apakah beban (kedatangan tiap 5 menit, layanan 7 menit) masuk akal sebagai gambaran hipotetis? | Masuk akal untuk studi hipotetis satu shift sore (16.00–20.00, 240 menit). Rata-rata kedatangan tiap 5 menit menghasilkan sekitar 48 pasien per shift, dan durasi layanan rata-rata 7 menit (SD 3 menit) wajar untuk proses verifikasi data serta input administrasi. Kombinasi ini menghasilkan beban tawaran sekitar 1,4 petugas (7/5), sehingga cukup padat untuk memperlihatkan perbedaan kinerja antara 1, 2, dan 3 petugas. | 15 Desember 2026 |
| 3 | Apakah hasil tiap skenario bergerak searah logika (lebih banyak petugas, waktu tunggu tidak naik)? | Searah logika pada run: proporsi wait <= 10 menit naik dari A ke B ke C dan mean wait turun (lihat `results/summary.csv`). Ini menunjukkan konsistensi arah perilaku model, tetapi tidak membuktikan kecocokan dengan klinik nyata. | 15 Desember 2026 |

**Status V4:** PASS dengan keterbatasan (validasi konseptual internal untuk studi hipotetis).

## Keterbatasan validasi

Input seluruhnya sintetis dan tinjauan dilakukan secara mandiri oleh penulis (bukan operator atau praktisi klinik). Oleh karena itu, studi bersifat hipotetis dan belum tervalidasi secara empiris terhadap klinik nyata.

## Kelemahan model dan rencana perbaikan

| No | Kelemahan model | Dampak terhadap hasil | Rencana perbaikan |
|---|---|---|---|
| 1 | Data input seluruhnya sintetis (Eksponensial mean 5 menit; Lognormal mean 7 menit, SD 3 menit) tanpa observasi lapangan. | Hasil hanya menunjukkan perilaku model hipotetis dan belum tentu sesuai dengan kondisi operasional klinik tertentu. | Mengumpulkan log timestamp nyata (datang, mulai, selesai) selama 1–2 minggu untuk *distribution fitting* dan validasi output. |
| 2 | Laju kedatangan diasumsikan konstan sepanjang shift 240 menit tanpa pola jam sibuk (*peak hour*). | Lonjakan antrean pada jam-jam awal pembukaan shift sore belum tertangkap. | Menggunakan laju kedatangan berubah terhadap waktu (*Non-Stationary Poisson Process*) per blok jam. |
| 3 | Petugas dianggap identik dan bekerja penuh tanpa istirahat atau gangguan sistem (*downtime*). | Kapasitas efektif petugas dapat terlihat lebih tinggi dan waktu tunggu lebih optimistis dari kenyataan. | Memodelkan perbedaan kecepatan antarpetugas serta jeda singkat atau gangguan sistem loket. |
| 4 | Seluruh pasien dianggap satu tipe dengan aturan murni FIFO dan tanpa pembatalan (*balking/reneging*). | Perbedaan durasi pasien baru vs lama, kebijakan prioritas (lansia/darurat), dan pasien yang pergi saat antrean panjang belum terwakili. | Memisahkan kategori pasien dengan distribusi layanan berbeda, menguji aturan prioritas, dan menambahkan batas sabar antrean. |
| 5 | Biaya petugas hanya menghitung tarif tetap per shift (Rp100.000/petugas) tanpa memperhitungkan biaya lembur selama fase *drain* ($t > 240$ menit). | Pada beban tinggi (terutama 1 petugas), biaya aktual bisa lebih besar karena petugas bekerja melampaui jam tutup loket. | Menambahkan komponen biaya lembur berdasarkan durasi layanan di luar menit ke-240. |
