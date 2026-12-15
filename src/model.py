"""Model DES pendaftaran klinik hipotetis (SimPy).

Alur: pasien tiba -> antre FIFO -> dilayani petugas -> selesai.
Kedatangan berhenti pada t = horizon; pasien yang sudah masuk tetap
dilayani sampai selesai (drain). Waktu dalam menit sejak awal shift.
"""
import math
import numpy as np
import pandas as pd
import simpy


def generate_patients(seed, arrival_mean, service_mean, service_sd, horizon):
    """Bangkitkan input pasien untuk SATU replikasi.

    Dua aliran acak terpisah (kedatangan dan layanan) dari seed yang sama,
    sehingga pasien ke-i memiliki kebutuhan layanan yang sama di semua
    skenario (input berpasangan). Kedatangan berhenti pada t >= horizon.
    """
    rng_arr = np.random.default_rng([seed, 0])
    rng_srv = np.random.default_rng([seed, 1])

    # parameter normal di balik lognormal dari mean dan simpangan baku
    sigma2 = math.log(1 + (service_sd / service_mean) ** 2)
    mu = math.log(service_mean) - sigma2 / 2
    sigma = math.sqrt(sigma2)

    arrivals = []
    t = 0.0
    while True:
        t += rng_arr.exponential(arrival_mean)
        if t >= horizon:
            break
        arrivals.append(t)
    services = rng_srv.lognormal(mu, sigma, size=len(arrivals))
    return np.array(arrivals), services


def simulate(arrivals, services, n_servers):
    """Jalankan DES dan kembalikan log per pasien (DataFrame).

    Kolom: id, datang, mulai, selesai, service, wait, status.
    """
    env = simpy.Environment()
    petugas = simpy.Resource(env, capacity=n_servers)
    n = len(arrivals)
    mulai = np.full(n, np.nan)
    selesai = np.full(n, np.nan)

    def pasien(i):
        yield env.timeout(arrivals[i])          # tiba
        with petugas.request() as req:
            yield req                           # antre FIFO sampai petugas bebas
            mulai[i] = env.now
            yield env.timeout(services[i])      # dilayani
            selesai[i] = env.now

    for i in range(n):
        env.process(pasien(i))
    env.run()                                   # tanpa batas waktu: drain otomatis

    log = pd.DataFrame({
        "id": np.arange(1, n + 1),
        "datang": arrivals,
        "mulai": mulai,
        "selesai": selesai,
    })
    log["service"] = log["selesai"] - log["mulai"]
    log["wait"] = log["mulai"] - log["datang"]
    log["status"] = np.where(log["selesai"].notna(), "selesai", "belum selesai")
    return log


def max_queue_length(log):
    """Panjang antrean maksimum: pasien yang sudah datang tetapi belum mulai dilayani."""
    antre = log[log["wait"] > 1e-12]
    if antre.empty:
        return 0
    # (waktu, perubahan): +1 saat datang, -1 saat mulai; -1 diproses lebih dulu pada waktu sama
    events = [(t, 1) for t in antre["datang"]] + [(t, -1) for t in antre["mulai"]]
    events.sort(key=lambda e: (e[0], e[1]))
    cur = best = 0
    for _, d in events:
        cur += d
        best = max(best, cur)
    return best


def compute_kpi(log, n_servers, threshold, tarif):
    """KPI satu replikasi. Jika tidak ada pasien, KPI tidak terdefinisi (NaN)."""
    n = len(log)
    if n == 0:
        return {"n_pasien": 0, "p_wait_le_thr": np.nan, "mean_wait": np.nan,
                "p90_wait": np.nan, "max_antrean": 0, "utilisasi": np.nan,
                "biaya_shift": n_servers * tarif}
    makespan = log["selesai"].max()             # akhir shift termasuk drain
    return {
        "n_pasien": n,
        "p_wait_le_thr": float((log["wait"] <= threshold).mean()),
        "mean_wait": float(log["wait"].mean()),
        "p90_wait": float(np.percentile(log["wait"], 90)),
        "max_antrean": int(max_queue_length(log)),
        "utilisasi": float(log["service"].sum() / (n_servers * makespan)),
        "biaya_shift": n_servers * tarif,
    }
