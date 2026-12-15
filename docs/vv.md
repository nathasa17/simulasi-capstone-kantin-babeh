# Verification dan Validation

Status: **Minggu 12, rencana.** Belum ada pengujian yang dijalankan. Kolom aktual, status, dan interpretasi diisi setelah model berjalan (minggu 13-14). Tidak ada hasil yang ditulis lebih dulu.

Minimal tiga bentuk V&V dilakukan: dua verification yang berbeda dan satu validation.

## Daftar uji

| ID | Teknik | Tujuan | Input | Ekspektasi (ditulis sebelum run) | Aktual | Status | Interpretasi dan perbaikan |
|---|---|---|---|---|---|---|---|
| V1 | Trace manual (verification) | Memastikan logika waktu mulai, selesai, dan wait benar | 1 petugas, kedatangan (0, 1, 2), layanan (4, 4, 4) | Mulai (0, 4, 8), selesai (4, 8, 12), wait (0, 3, 6) | belum dijalankan | - | - |
| V2 | Consistency (verification) | Memastikan konservasi pasien dan urutan waktu benar | Run baseline | Pasien masuk = pasien selesai; datang <= mulai <= selesai; wait >= 0; petugas sibuk <= jumlah petugas | belum dijalankan | - | - |
| V3 | Extreme condition | Memeriksa perilaku pada beban ekstrem | Beban sangat ringan dan sangat berat (1 petugas) | Antrean hampir nol pada beban ringan; antrean tumbuh pada beban berat | belum dijalankan | - | - |
| V4 | Tinjauan mandiri (validation terbatas) | Menilai kewajaran alur, asumsi, dan parameter | Diagram alur, tabel asumsi, parameter input | Lihat daftar pertanyaan di bawah | belum dikerjakan | - | - |

## Daftar pertanyaan tinjauan mandiri (V4)

Peninjau adalah penulis sendiri, sehingga tinjauan ini tidak independen dan penulis bukan ahli proses klinik. Jika ada masukan dari teman atau dosen pada sesi feedback, tambahkan nama (atau inisial), tanggal, dan catatannya, lalu ubah label menjadi face validation oleh peninjau.

| No | Pertanyaan | Jawaban | Tanggal |
|---|---|---|---|
| 1 | Apakah alur datang, antre, dilayani, selesai sesuai proses pendaftaran? | belum diisi | - |
| 2 | Apakah beban (kedatangan tiap 5 menit, layanan 7 menit) masuk akal sebagai gambaran hipotetis? | belum diisi | - |
| 3 | Apakah hasil tiap skenario bergerak searah logika (lebih banyak petugas, waktu tunggu tidak naik)? | belum diisi, menunggu hasil run | - |

## Catatan

- Jika tidak ada bug ditemukan, ditulis "tidak ditemukan pada pengujian ini" disertai bukti.
- Input sintetis: studi bersifat hipotetis dan belum divalidasi dengan data atau operator klinik nyata.
- Perubahan logika model dicatat terpisah dari perubahan label grafik, dan analisis yang terdampak dijalankan ulang.
