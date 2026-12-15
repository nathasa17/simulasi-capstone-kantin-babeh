"""Jalankan semua skenario di config/scenarios.csv.

Keluaran (folder results/):
  log_pasien.csv      log per pasien (semua skenario dan replikasi)
  kpi_replikasi.csv   satu baris KPI per skenario per replikasi
  summary.csv         rata-rata KPI dan CI 95% antarreplikasi per skenario
  selisih.csv         CI selisih KPI (replikasi berpasangan)
  figures/*.png       grafik
Jalankan dari folder utama repo:  python src/experiment.py
"""
import os
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
from model import generate_patients, simulate, compute_kpi
from analysis import ci_mean

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results")


def run_all(cfg):
    logs, kpis = [], []
    for _, s in cfg.iterrows():
        for r in range(1, int(s.n_rep) + 1):
            seed = int(s.base_seed) + r              # seed sama di semua skenario
            arr, srv = generate_patients(seed, s.arrival_mean, s.service_mean,
                                         s.service_sd, s.horizon)
            log = simulate(arr, srv, int(s.n_petugas))
            k = compute_kpi(log, int(s.n_petugas), s.threshold, s.tarif)
            k.update({"skenario": s.id, "replikasi": r, "seed": seed})
            kpis.append(k)
            log.insert(0, "replikasi", r)
            log.insert(0, "skenario", s.id)
            logs.append(log)
    return pd.concat(logs, ignore_index=True), pd.DataFrame(kpis)


def summarize(cfg, kpi):
    rows = []
    for _, s in cfg.iterrows():
        d = kpi[kpi.skenario == s.id]
        row = {"skenario": s.id, "nama": s.nama, "n_petugas": int(s.n_petugas),
               "replikasi_valid": int(d["p_wait_le_thr"].notna().sum()),
               "biaya_shift": int(s.n_petugas * s.tarif)}
        for col in ["p_wait_le_thr", "mean_wait", "p90_wait", "max_antrean",
                    "utilisasi", "n_pasien"]:
            m, lo, hi, hw = ci_mean(d[col].dropna())
            row.update({f"{col}_mean": m, f"{col}_lo": lo, f"{col}_hi": hi,
                        f"{col}_hw": hw})
        # Status terhadap target memakai CI 95%:
        #   seluruh CI >= target -> memenuhi; seluruh CI < target -> tidak memenuhi;
        #   CI memuat target -> belum konklusif (tambah replikasi atau simpulkan bukti belum cukup)
        if row["p_wait_le_thr_lo"] >= s.target:
            row["status_target"] = "memenuhi"
        elif row["p_wait_le_thr_hi"] < s.target:
            row["status_target"] = "tidak memenuhi"
        else:
            row["status_target"] = "belum konklusif"
        rows.append(row)
    return pd.DataFrame(rows)


def differences(kpi, pairs):
    rows = []
    for a, b in pairs:                               # selisih = b - a
        da = kpi[kpi.skenario == a].set_index("replikasi")
        db = kpi[kpi.skenario == b].set_index("replikasi")
        for col in ["p_wait_le_thr", "mean_wait"]:
            diff = (db[col] - da[col]).dropna()
            m, lo, hi, hw = ci_mean(diff)
            rows.append({"pasangan": f"{b} - {a}", "kpi": col,
                         "mean_selisih": m, "ci_lo": lo, "ci_hi": hi,
                         "memuat_nol": bool(lo <= 0 <= hi)})
    return pd.DataFrame(rows)


def figures(cfg, kpi, summ):
    os.makedirs(os.path.join(OUT, "figures"), exist_ok=True)
    target = float(cfg.target.iloc[0])
    # Grafik 1: KPI utama dengan CI 95% (rata-rata antarreplikasi)
    fig, ax = plt.subplots(figsize=(7, 4))
    y = summ["p_wait_le_thr_mean"] * 100
    err = summ["p_wait_le_thr_hw"] * 100
    ax.bar(summ["skenario"], y, yerr=err, capsize=4, color="#6c8ebf")
    ax.axhline(target * 100, color="red", ls="--", label=f"Target {target*100:.0f}% (asumsi)")
    ax.set_ylabel("Pasien dengan wait <= 10 menit (%)")
    ax.set_xlabel("Skenario")
    ax.set_title("KPI utama: rata-rata antarreplikasi dan CI 95%")
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figures", "kpi_utama_ci.png"), dpi=150)
    plt.close(fig)
    # Grafik 2: sebaran mean wait per replikasi
    fig, ax = plt.subplots(figsize=(7, 4))
    data = [kpi[kpi.skenario == s]["mean_wait"] for s in cfg.id]
    ax.boxplot(data)
    ax.set_xticklabels(list(cfg.id))
    ax.set_ylabel("Rata-rata wait per replikasi (menit)")
    ax.set_xlabel("Skenario")
    ax.set_title("Sebaran rata-rata waktu tunggu antarreplikasi (30 replikasi)")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figures", "mean_wait_boxplot.png"), dpi=150)
    plt.close(fig)


def catat_versi():
    """Simpan versi Python dan pustaka agar run dapat dilacak (reproducibility)."""
    import platform, scipy, simpy, matplotlib
    teks = "\n".join([f"python {platform.python_version()}", f"numpy {np.__version__}",
                      f"pandas {pd.__version__}", f"scipy {scipy.__version__}",
                      f"simpy {simpy.__version__}", f"matplotlib {matplotlib.__version__}"])
    with open(os.path.join(OUT, "versi.txt"), "w") as f:
        f.write(teks + "\n")


def main():
    cfg = pd.read_csv(os.path.join(ROOT, "config", "scenarios.csv"))
    os.makedirs(OUT, exist_ok=True)
    catat_versi()
    log, kpi = run_all(cfg)
    summ = summarize(cfg, kpi)
    diff = differences(kpi, [("A", "B"), ("B", "C"), ("A", "C"),
                             ("S_A", "S_B"), ("S_B", "S_C")])
    log.round(4).to_csv(os.path.join(OUT, "log_pasien.csv"), index=False)
    kpi.round(4).to_csv(os.path.join(OUT, "kpi_replikasi.csv"), index=False)
    summ.round(4).to_csv(os.path.join(OUT, "summary.csv"), index=False)
    diff.round(4).to_csv(os.path.join(OUT, "selisih.csv"), index=False)
    figures(cfg, kpi, summ)
    show = summ[["skenario", "n_petugas", "p_wait_le_thr_mean", "p_wait_le_thr_lo",
                 "p_wait_le_thr_hi", "mean_wait_mean", "p90_wait_mean",
                 "max_antrean_mean", "utilisasi_mean", "biaya_shift",
                 "status_target"]]
    pd.set_option("display.width", 200)
    print(show.round(3).to_string(index=False))
    print()
    print(diff.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
