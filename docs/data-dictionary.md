# Kamus Data dan Rencana Input

Status: **Minggu 12, rencana.** Seluruh input berstatus **sintetis (hipotetis)** dan ditentukan penulis. Tidak ada data operasional atau data pribadi pasien yang dipakai, dan model tidak diklaim mewakili klinik nyata.

## Variabel input

| Variabel | Definisi/unit | Sumber/status | Input model | Risiko dan cadangan |
|---|---|---|---|---|
| Jarak antar kedatangan | Selang antara dua pasien berurutan (menit) | Sintetis, ditentukan penulis | Eksponensial, mean 5 menit | Pola jam ramai tidak tertangkap; diuji lewat sensitivitas (kedatangan naik 20%) |
| Lama layanan | Dari mulai dilayani sampai selesai didaftarkan (menit) | Sintetis, ditentukan penulis | Lognormal, mean 7 menit, simpangan baku 3 menit | Tidak diverifikasi dengan data nyata; dinyatakan sebagai asumsi |
| Jumlah petugas | Banyak petugas aktif | Keputusan (skenario) | 1, 2, 3 | Tidak ada |
| Durasi shift | Panjang periode kedatangan (menit) | Asumsi: 16.00 sampai 20.00 | 240 menit | Disesuaikan bila berubah; label jam hanya keterangan |
| Tarif petugas | Biaya hipotetis per petugas per shift (Rp) | Asumsi penulis | Rp100.000 | Bukan gaji nyata; lembur, tunjangan, dan peralatan belum dihitung |

## Parameter distribusi lognormal

Dari mean 7 dan simpangan baku 3, parameter distribusi normal di balik lognormal adalah sekitar mu = 1,862 dan sigma = 0,411 (dihitung dari rumus sigma^2 = ln(1 + (sd/mean)^2) dan mu = ln(mean) - sigma^2/2). Nilai ini akan diperiksa ulang lewat sampel saat implementasi.

## Alasan memilih parameter

Beban dibuat cukup padat agar jumlah petugas berpengaruh. Dengan satu pasien tiba tiap 5 menit dan layanan 7 menit, beban tawaran sekitar 1,4 petugas (7/5), dengan perkiraan sekitar 48 pasien per shift. Perkiraan aritmetika: 1 petugas di bawah kebutuhan, 2 petugas terpakai sekitar 70%, 3 petugas sekitar 47%. Ini hitungan sederhana, bukan hasil simulasi.

## Seed dan reproduksibilitas

- Seed dasar: 2026. Replikasi ke-r memakai seed 2026 + r, sama untuk semua skenario.
- Seed yang sama mengulang realisasi, tetapi tidak membuktikan bahwa distribusi cocok dengan sistem nyata.

## Struktur log (direncanakan untuk minggu 13)

| Kolom | Arti | Satuan |
|---|---|---|
| replikasi | Nomor replikasi | - |
| id_pasien | Nomor urut pasien | - |
| datang | Waktu tiba di antrean | menit sejak awal shift |
| mulai | Waktu mulai dilayani | menit |
| selesai | Waktu selesai dilayani | menit |
| service | selesai - mulai | menit |
| wait | mulai - datang | menit |
| status | Status akhir (selesai) | - |

Kolom ini baru rencana; log belum ada karena model belum diimplementasikan.

## Batas generalisasi

Satu jenis pasien, petugas identik, tanpa pembatalan, laju kedatangan seragam sepanjang shift. Hasil tidak dapat digeneralisasi ke klinik tertentu.
