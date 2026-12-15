# Model Konseptual

Status: **Minggu 12, rancangan.** Model belum diimplementasikan.

## Alur proses

![alur pendaftaran pasien.drawio](alur pendaftaran pasien.drawio.png)

Alur: pasien tiba (t < 240 menit) → masuk antrean FIFO → petugas tersedia? Jika ya, mulai dilayani (catat waktu mulai; wait = mulai - tiba) → durasi layanan (acak) → selesai didaftarkan (catat waktu selesai; petugas bebas). Jika tidak, pasien menunggu di antrean sampai petugas bebas.

## Elemen DES

| Elemen DES | Isi |
|---|---|
| Entity | Pasien (atribut: ID, waktu tiba, waktu mulai, waktu selesai, wait). |
| Event | Pasien tiba; mulai dilayani; selesai dilayani. |
| Aktivitas | Pendaftaran di loket (durasi acak). |
| Resource | Petugas pendaftaran, kapasitas 1, 2, atau 3 sesuai skenario. |
| State | Panjang antrean; jumlah petugas sibuk; waktu simulasi. |
| Aturan antrean | FIFO, satu antrean bersama, tanpa prioritas. |

## Batas model

- Awal proses: pasien tiba di antrean loket pendaftaran. Akhir proses: pasien selesai didaftarkan.
- Horizon: satu shift 16.00 sampai 20.00 (240 menit). Pasien berhenti datang pada menit ke-240, lalu pasien yang masih antre tetap diselesaikan (drain). Studi bersifat terminating dan mulai dari kondisi kosong.
- Dikecualikan: konsultasi dokter, apotek, pembayaran, keputusan klinis, pasien yang membatalkan, dan pendaftaran daring.

## Kapan KPI dicatat

Wait dicatat saat pasien mulai dilayani, lalu KPI dihitung setelah drain selesai: proporsi pasien dengan wait <= 10 menit dari seluruh pasien yang dilayani pada replikasi tersebut.

Berkas sumber diagram: `alur-proses-pendaftaran-klinik.drawio` (opsional, disimpan di laptop atau repo).
