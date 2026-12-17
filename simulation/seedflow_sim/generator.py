"""Modul 0 - Simulator data sintetis rantai pasok benih hibrida.

Semua parameter di bagian KONFIGURASI adalah ASUMSI, bukan data EWINDO.
Ubah nilainya di sini, lalu jalankan ulang eksperimen dan analisis sensitivitas.
"""
import numpy as np
import pandas as pd

# ---------------------------------------------------------------- KONFIGURASI
REGIONS = ["Jawa Barat", "Jawa Tengah", "Jawa Timur"]
SKUS = ["Cabai keriting", "Tomat"]
DECISION_WEEK = 6          # minggu saat planner mengambil keputusan alokasi
HORIZON = 12               # horizon perencanaan (minggu)
LOTS_PER_SKU = 16
ORDERS_PER_SKU = 12
PLANNED_SIZES = [400, 600, 800, 1000, 1200, 1500]   # satuan relatif (kg)
DEMAND_TO_SUPPLY = 0.85    # total permintaan = 85% total pasokan rencana
PRIORITY_SHARE = {"A": 0.25, "B": 0.40, "C": 0.35}
PRIORITY_WEIGHT = {"A": 3.0, "B": 2.0, "C": 1.0}

YIELD_BETA = (18.0, 2.0)   # rasio hasil normal ~ Beta(18,2), rata-rata 0,90
BASE_DELAY_P = [0.70, 0.25, 0.05]  # peluang terlambat 0, 1, 2 minggu
BASE_QC_FAIL = 0.03        # peluang lot gagal uji mutu

SCENARIOS = {
    "S1": "Normal",
    "S2": "Guncangan satu lot (-40%)",
    "S3": "Kekeringan regional",
    "S4": "Gagal uji mutu",
    "S5": "Keterlambatan berantai",
    "S6": "Lonjakan permintaan (+20%)",
}
# ---------------------------------------------------------------------------


def make_instance(rng, scenario):
    """Satu musim: lot (dengan hasil nyata + sinyal lahan) dan pesanan."""
    n = LOTS_PER_SKU * len(SKUS)
    sku = np.repeat(np.arange(len(SKUS)), LOTS_PER_SKU)
    region = rng.integers(len(REGIONS), size=n)
    planned = rng.choice(PLANNED_SIZES, size=n).astype(float)
    arr_plan = rng.integers(DECISION_WEEK + 1, HORIZON, size=n)   # tiba minggu 7-11

    # kondisi cuaca per wilayah (|anomali| curah hujan, z-score)
    stress = np.abs(rng.normal(0, 0.7, size=len(REGIONS)))
    region_effect = -0.03 * stress + rng.normal(0, 0.02, size=len(REGIONS))

    ratio = rng.beta(*YIELD_BETA, size=n) + region_effect[region]
    delay = rng.choice([0, 1, 2], p=BASE_DELAY_P, size=n)
    qc_p = np.full(n, BASE_QC_FAIL)
    qc_hist_region = BASE_QC_FAIL + np.abs(rng.normal(0, 0.01, size=len(REGIONS)))
    demand_mult = np.ones(len(SKUS))
    shocked = np.zeros(n, dtype=bool)

    hit = rng.integers(len(REGIONS))   # wilayah yang terdampak skenario
    if scenario == "S2":
        big = np.flatnonzero(planned >= np.sort(planned)[-4])
        k = rng.choice(big)
        ratio[k] *= 0.6
        shocked[k] = True
    elif scenario == "S3":
        stress[hit] = 2.0 + abs(rng.normal(0, 0.4))
        f = rng.uniform(0.55, 0.75)
        m = region == hit
        ratio[m] *= f + rng.normal(0, 0.04, size=m.sum())
        shocked |= m
    elif scenario == "S4":
        qc_hist_region[hit] = 0.20 + abs(rng.normal(0, 0.03))
        qc_p[region == hit] = 0.35
    elif scenario == "S5":
        m = region == hit
        delay[m] += rng.integers(1, 4, size=m.sum())
        shocked |= m
    elif scenario == "S6":
        demand_mult[0] = 1.2

    ratio = np.clip(ratio, 0.05, 1.05)
    qc_fail = rng.random(n) < qc_p
    shocked |= qc_fail

    # ---- sinyal lahan yang teramati pada minggu keputusan (dengan noise)
    ndvi_drop = 0.6 * (1 - ratio) + rng.normal(0, 0.04, size=n)
    fo_score = np.clip(np.round(5 - 8 * (1 - ratio) + rng.normal(0, 0.8, size=n)), 1, 5)
    plant_delay_days = np.clip(7 * delay + rng.normal(0, 3, size=n), 0, None)

    lots = pd.DataFrame({
        "lot": [f"{'CB' if s == 0 else 'TM'}-{i:03d}" for i, s in enumerate(sku)],
        "sku": sku, "region": region, "planned": planned, "arr_plan": arr_plan,
        # fitur yang dilihat model
        "weather_stress": stress[region], "ndvi_drop": ndvi_drop, "fo_score": fo_score,
        "plant_delay_days": plant_delay_days, "qc_hist": qc_hist_region[region],
        # kebenaran (hanya dipakai untuk evaluasi dan pelatihan historis)
        "true_ratio": ratio, "true_delay": delay, "true_qc_fail": qc_fail, "shocked": shocked,
    })
    lots["true_qty"] = lots.planned * lots.true_ratio * (~lots.true_qc_fail)
    lots["true_arr"] = lots.arr_plan + lots.true_delay

    orders = []
    for s in range(len(SKUS)):
        total = lots.loc[lots.sku == s, "planned"].sum() * DEMAND_TO_SUPPLY * demand_mult[s]
        share = rng.dirichlet(np.ones(ORDERS_PER_SKU) * 3)
        pr = rng.choice(list(PRIORITY_SHARE), p=list(PRIORITY_SHARE.values()), size=ORDERS_PER_SKU)
        due = rng.integers(DECISION_WEEK + 3, HORIZON + 1, size=ORDERS_PER_SKU)   # jatuh tempo minggu 9-12
        fcfs = rng.permutation(ORDERS_PER_SKU)
        for j in range(ORDERS_PER_SKU):
            orders.append({"order": f"{'CB' if s == 0 else 'TM'}-O{j:02d}", "sku": s,
                           "qty": total * share[j], "due": due[j], "priority": pr[j],
                           "weight": PRIORITY_WEIGHT[pr[j]], "fcfs_rank": fcfs[j]})
    return lots, pd.DataFrame(orders)


def history(rng, seasons=300):
    """Data historis untuk melatih model: campuran musim normal dan musim terganggu."""
    keys = list(SCENARIOS)
    probs = [0.5] + [0.5 / (len(keys) - 1)] * (len(keys) - 1)
    frames = []
    for _ in range(seasons):
        key = rng.choice(keys, p=probs)
        lots, _ = make_instance(rng, key)
        lots["scenario"] = key
        frames.append(lots)
    return pd.concat(frames, ignore_index=True)
