# Data

Seluruh input bersifat **sintetis (hipotetis)** dan dibangkitkan oleh `src/model.py` dari parameter di `config/scenarios.csv` dengan seed tercatat. Tidak ada data operasional atau data pribadi pasien, dan tidak ada raw data yang disembunyikan.

Parameter input:
- Jarak antar kedatangan: eksponensial, mean 5 menit (4,1667 menit pada skenario sensitivitas).
- Lama layanan: lognormal, mean 7 menit, simpangan baku 3 menit.
- Seed replikasi ke-r: 2026 + r.

Batas generalisasi: hasil hanya menunjukkan perilaku model dan tidak mewakili klinik nyata.
