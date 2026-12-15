"""Uji verification (V1-V3). Ekspektasi ditetapkan SEBELUM menjalankan uji.

Jalankan dari folder utama repo:
    python src/experiment.py     (membuat results/log_pasien.csv)
    python src/vv_tests.py       (membuat results/vv_results.csv)

EKSPEKTASI (ditulis lebih dulu)
V1a  1 petugas, datang (0,1,2), layanan (4,4,4):
     mulai (0,4,8), selesai (4,8,12), wait (0,3,6)
V1b  2 petugas, input sama:
     mulai (0,1,4), selesai (4,5,8), wait (0,0,2)
V2   Pada seluruh log: jumlah pasien selesai = jumlah pasien yang dibangkitkan;
     datang <= mulai <= selesai; wait >= 0; service > 0;
     petugas sibuk <= jumlah petugas; mulai mengikuti urutan datang (FIFO).
V3a  Beban sangat ringan (kedatangan rata-rata 60 menit, 2 petugas):
     rata-rata proporsi wait <= 10 menit >= 0,99 dan rata-rata wait <= 0,5 menit.
V3b  Beban sangat berat (kedatangan rata-rata 2 menit, 1 petugas):
     rata-rata proporsi wait <= 10 menit <= 0,10 dan panjang antrean maksimum
     rata-rata >= 30.
"""
import os
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from model import generate_patients, simulate, compute_kpi

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []


def catat(id_, teknik, input_, ekspektasi, aktual, lulus, catatan=""):
    rows.append({"id": id_, "teknik": teknik, "input": input_, "ekspektasi": ekspektasi,
                 "aktual": aktual, "status": "PASS" if lulus else "FAIL", "catatan": catatan})


def tup(x):
    return tuple(round(float(v), 6) for v in x)


# ---- V1: trace manual ---------------------------------------------------
arr = np.array([0.0, 1.0, 2.0])
srv = np.array([4.0, 4.0, 4.0])
for id_, c, exp_m, exp_s, exp_w in [
        ("V1a", 1, (0, 4, 8), (4, 8, 12), (0, 3, 6)),
        ("V1b", 2, (0, 1, 4), (4, 5, 8), (0, 0, 2))]:
    log = simulate(arr, srv, c)
    ok = (tup(log.mulai) == tuple(map(float, exp_m)) and
          tup(log.selesai) == tuple(map(float, exp_s)) and
          tup(log.wait) == tuple(map(float, exp_w)))
    catat(id_, "Trace manual", f"{c} petugas, datang (0,1,2), layanan (4,4,4)",
          f"mulai {exp_m}, selesai {exp_s}, wait {exp_w}",
          f"mulai {tup(log.mulai)}, selesai {tup(log.selesai)}, wait {tup(log.wait)}", ok)

# ---- V2: consistency pada seluruh log ----------------------------------
cfg = pd.read_csv(os.path.join(ROOT, "config", "scenarios.csv")).set_index("id")
big = pd.read_csv(os.path.join(ROOT, "results", "log_pasien.csv"))
masalah = {"konservasi": 0, "urutan_waktu": 0, "wait_negatif": 0, "service_nonpositif": 0,
           "kapasitas": 0, "fifo": 0}
n_grup = 0
for (sk, rep), g in big.groupby(["skenario", "replikasi"]):
    n_grup += 1
    s = cfg.loc[sk]
    seed = int(s.base_seed) + int(rep)
    a, _ = generate_patients(seed, s.arrival_mean, s.service_mean, s.service_sd, s.horizon)
    if not ((g.status == "selesai").sum() == len(a) == len(g)):
        masalah["konservasi"] += 1
    if not ((g.datang <= g.mulai + 1e-9) & (g.mulai <= g.selesai + 1e-9)).all():
        masalah["urutan_waktu"] += 1
    if (g.wait < -1e-9).any():
        masalah["wait_negatif"] += 1
    if (g.service <= 0).any():
        masalah["service_nonpositif"] += 1
    ev = sorted([(t, 1) for t in g.mulai] + [(t, -1) for t in g.selesai], key=lambda e: (e[0], e[1]))
    cur = peak = 0
    for _, d in ev:
        cur += d
        peak = max(peak, cur)
    if peak > int(s.n_petugas):
        masalah["kapasitas"] += 1
    gg = g.sort_values("datang")
    if not (np.diff(gg.mulai.values) >= -1e-9).all():
        masalah["fifo"] += 1
catat("V2", "Consistency", f"{n_grup} kombinasi skenario x replikasi dari results/log_pasien.csv",
      "Semua pemeriksaan tanpa pelanggaran (jumlah pelanggaran = 0)",
      f"pelanggaran: {masalah}", sum(masalah.values()) == 0)

# ---- V3: extreme condition ---------------------------------------------
def jalankan(arrival_mean, c, n_rep=30):
    out = []
    for r in range(1, n_rep + 1):
        a, sv = generate_patients(2026 + r, arrival_mean, 7.0, 3.0, 240)
        out.append(compute_kpi(simulate(a, sv, c), c, 10, 100000))
    return pd.DataFrame(out)

ring = jalankan(60.0, 2)
p, w = ring.p_wait_le_thr.mean(), ring.mean_wait.mean()
catat("V3a", "Extreme condition", "Kedatangan rata-rata 60 menit, 2 petugas, 30 replikasi",
      "mean proporsi wait<=10 >= 0,99 dan mean wait <= 0,5 menit",
      f"mean proporsi {p:.4f}; mean wait {w:.4f} menit", (p >= 0.99) and (w <= 0.5))

ber = jalankan(2.0, 1)
p, q = ber.p_wait_le_thr.mean(), ber.max_antrean.mean()
catat("V3b", "Extreme condition", "Kedatangan rata-rata 2 menit, 1 petugas, 30 replikasi",
      "mean proporsi wait<=10 <= 0,10 dan mean antrean maksimum >= 30",
      f"mean proporsi {p:.4f}; mean antrean maksimum {q:.2f}", (p <= 0.10) and (q >= 30))

res = pd.DataFrame(rows)
res.to_csv(os.path.join(ROOT, "results", "vv_results.csv"), index=False)
for _, r in res.iterrows():
    print(f"{r['id']:<4} {r['status']:<5} {r['teknik']}")
    print(f"       ekspektasi: {r['ekspektasi']}")
    print(f"       aktual    : {r['aktual']}")
print()
print("RINGKASAN:", "semua uji PASS" if (res.status == "PASS").all() else "ADA UJI YANG FAIL")
sys.exit(0 if (res.status == "PASS").all() else 1)
