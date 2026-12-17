"""Eksperimen utama SeedFlow: 4 pendekatan x 6 skenario x N replikasi Monte Carlo.

Contoh:  python run_experiment.py --reps 30 --scen 100 --seed 2026
Hasil di folder results/: tabel9.md, ringkasan.csv, mentah.csv, wilcoxon.csv,
anomali.csv, contoh_acmap.csv, gambar5_wud.png
"""
import argparse, os, time
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from seedflow_sim import generator as G
from seedflow_sim.forecast import LotForecaster, sample_scenarios, coverage
from seedflow_sim.anomaly import AnomalyDetector, prf, label
from seedflow_sim.allocate import greedy, optimize, evaluate, risk_tiers

METHODS = ["B0", "B1", "B2", "SF"]
NAMES = {"B0": "B0 Alokasi statis", "B1": "B1 Aturan prioritas", "B2": "B2 Optimasi deterministik", "SF": "SeedFlow"}


def plan_all(lots, orders, pred, rng, n_scen):
    plans, secs, tiers = {m: {} for m in METHODS}, {}, []
    t0 = time.perf_counter()
    for s in range(len(G.SKUS)):
        L, O = lots.sku.values == s, orders.sku.values == s
        lo, oo, po = lots[L].reset_index(drop=True), orders[O].reset_index(drop=True), pred[L].reset_index(drop=True)
        plans["B0"][s] = greedy(lo, oo, by_priority=False)
        plans["B1"][s] = greedy(lo, oo, by_priority=True)
        qd = (po.planned * po.q50 * (1 - po.p_fail)).values[None, :]
        ad = (po.arr_plan + po.d50).values[None, :]
        plans["B2"][s] = optimize(qd, ad, oo)
    secs["B2"] = time.perf_counter() - t0
    t0 = time.perf_counter()
    for s in range(len(G.SKUS)):
        L, O = lots.sku.values == s, orders.sku.values == s
        oo, po = orders[O].reset_index(drop=True), pred[L].reset_index(drop=True)
        qty, arr = sample_scenarios(po, rng, n_scen=n_scen)
        plans["SF"][s] = optimize(qty, arr, oo)
        tiers.append(risk_tiers(po, qty, arr))
    secs["SF"] = time.perf_counter() - t0
    return plans, secs, pd.concat(tiers, ignore_index=True)


def plot_wud(summ, reps, out):
    piv = summ.pivot(index="skenario", columns="metode", values="WUD").loc[list(G.SCENARIOS)]
    err = summ.pivot(index="skenario", columns="metode", values="WUD_ci95").loc[list(G.SCENARIOS)]
    fig, ax = plt.subplots(figsize=(10, 4.8), dpi=200)
    colors = {"B0": "#B9BDB8", "B1": "#8E948D", "B2": "#5E87B5", "SF": "#1E6B4A"}
    xs = np.arange(len(piv)); wbar = 0.2
    for i, m in enumerate(METHODS):
        ax.bar(xs + (i - 1.5) * wbar, piv[m], wbar, yerr=err[m], capsize=2.5, color=colors[m],
               label=NAMES[m], error_kw={"lw": 0.8})
    ax.set_ylim(0, float((piv + err).max().max()) * 1.3)
    ax.set_xticks(xs, [f"{k}\n{v}" for k, v in G.SCENARIOS.items()], fontsize=8)
    ax.set_ylabel("WUD (%) - lebih rendah lebih baik")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=8, ncol=4, loc="upper left")
    ax.set_title(f"Permintaan tak terpenuhi berbobot prioritas per skenario ({reps} replikasi, galat = CI 95%)",
                 fontsize=10, loc="left")
    plt.tight_layout(); plt.savefig(f"{out}/gambar5_wud.png", facecolor="white"); plt.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=30)
    ap.add_argument("--scen", type=int, default=100, help="jumlah skenario untuk SeedFlow")
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--out", default="results")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rng = np.random.default_rng(a.seed)

    print("1/3 Membangkitkan data historis dan melatih model ...")
    hist = G.history(rng, seasons=300)
    fc = LotForecaster(alpha=0.2).fit(hist, rng)
    ad = AnomalyDetector().fit(hist[hist.scenario == "S1"], seed=a.seed)

    print(f"2/3 Menjalankan {len(G.SCENARIOS)} skenario x {a.reps} replikasi ...")
    rows, anom, covs = [], [], []
    example = None
    for sc in G.SCENARIOS:
        for rep in range(a.reps):
            r = np.random.default_rng([a.seed, list(G.SCENARIOS).index(sc), rep])
            lots, orders = G.make_instance(r, sc)
            t0 = time.perf_counter()
            pred = fc.predict(lots)
            t_pred = time.perf_counter() - t0
            truth = label(lots)
            for name, f in [("Aturan ambang", ad.rule_flags(lots)), ("Isolation Forest", ad.iforest_flags(lots))]:
                tp, fp, fn = prf(f, truth)
                anom.append({"skenario": sc, "metode": name, "tp": tp, "fp": fp, "fn": fn})
            covs.append({"skenario": sc, "cakupan": coverage(pred)})
            plans, secs, tiers = plan_all(lots, orders, pred, r, a.scen)
            if sc == "S3" and rep == 0:
                example = tiers.assign(sku=tiers.sku.map(dict(enumerate(G.SKUS))),
                                       region=tiers.region.map(dict(enumerate(G.REGIONS))))
            for m in METHODS:
                tot = {"w_unmet": 0, "w_demand": 0, "delivered": 0, "demand": 0, "otif_orders": 0, "orders": 0}
                for s in range(len(G.SKUS)):
                    ev = evaluate(plans[m][s], lots[lots.sku == s].reset_index(drop=True),
                                  orders[orders.sku == s].reset_index(drop=True))
                    for k in tot: tot[k] += ev[k]
                rows.append({"skenario": sc, "rep": rep, "metode": m,
                             "WUD": 100 * tot["w_unmet"] / tot["w_demand"],
                             "FillRate": 100 * tot["delivered"] / tot["demand"],
                             "OTIF": 100 * tot["otif_orders"] / tot["orders"],
                             "Latensi_detik": secs.get(m, 0.0) + (t_pred if m in ("B2", "SF") else 0.0)})
        print(f"   {sc} selesai")

    print("3/3 Menyusun tabel, uji statistik, dan grafik ...")
    df = pd.DataFrame(rows); df.to_csv(f"{a.out}/mentah.csv", index=False)

    def ci(x):
        x = np.asarray(x); m = x.mean()
        h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else 0
        return m, h
    summ = []
    for (sc, m), g in df.groupby(["skenario", "metode"]):
        rec = {"skenario": sc, "metode": m}
        for k in ["WUD", "FillRate", "OTIF", "Latensi_detik"]:
            rec[k], rec[k + "_ci95"] = ci(g[k])
        summ.append(rec)
    summ = pd.DataFrame(summ); summ.to_csv(f"{a.out}/ringkasan.csv", index=False)

    wil = []
    for sc in G.SCENARIOS:
        sf = df[(df.skenario == sc) & (df.metode == "SF")].sort_values("rep").WUD.values
        for b in ["B0", "B1", "B2"]:
            bb = df[(df.skenario == sc) & (df.metode == b)].sort_values("rep").WUD.values
            diff = bb - sf
            p = stats.wilcoxon(bb, sf).pvalue if np.any(diff != 0) else 1.0
            wil.append({"skenario": sc, "pembanding": b, "selisih_WUD_rata2": diff.mean(), "p_value": p})
    pd.DataFrame(wil).to_csv(f"{a.out}/wilcoxon.csv", index=False)

    an = pd.DataFrame(anom).groupby(["skenario", "metode"])[["tp", "fp", "fn"]].sum().reset_index()
    an["presisi"] = an.tp / (an.tp + an.fp).replace(0, np.nan)
    an["recall"] = an.tp / (an.tp + an.fn).replace(0, np.nan)
    an["F1"] = 2 * an.presisi * an.recall / (an.presisi + an.recall)
    an.to_csv(f"{a.out}/anomali.csv", index=False)
    cov = pd.DataFrame(covs).groupby("skenario").cakupan.mean() * 100
    if example is not None:
        example.sort_values("p_short", ascending=False).to_csv(f"{a.out}/contoh_acmap.csv", index=False)

    # ---- Tabel 9 (gabungan semua skenario)
    pooled = df.groupby("metode")[["WUD", "FillRate", "OTIF", "Latensi_detik"]].mean()
    an_all = pd.DataFrame(anom).groupby("metode")[["tp", "fp", "fn"]].sum()
    lines = ["| Metrik | B0 | B1 | B2 | SeedFlow |", "|---|---|---|---|---|"]
    fmt = lambda v, d=1: f"{v:.{d}f}".replace(".", ",")
    for k, lab, d in [("WUD", "WUD (%)", 1), ("FillRate", "Fill rate (%)", 1), ("OTIF", "OTIF (%)", 1),
                      ("Latensi_detik", "Latensi komputasi (detik)", 2)]:
        lines.append(f"| {lab} | " + " | ".join(fmt(pooled.loc[m, k], d) for m in METHODS) + " |")
    lines.append(f"| Cakupan interval P10-P90 (%) | - | - | - | {fmt(cov.mean())} |")
    for name in an_all.index:
        tp, fp, fn = an_all.loc[name]
        pr, rc = tp / max(tp + fp, 1), tp / max(tp + fn, 1)
        lines.append(f"| Deteksi anomali F1 - {name} | | | | {fmt(2*pr*rc/max(pr+rc,1e-9), 2)} |")
    with open(f"{a.out}/tabel9.md", "w") as f:
        f.write("\n".join(lines) + "\n")

    plot_wud(summ, a.reps, a.out)
    piv = summ.pivot(index="skenario", columns="metode", values="WUD").loc[list(G.SCENARIOS)]

    print("\nTabel 9 (rata-rata semua skenario):\n" + "\n".join(lines))
    print("\nWUD per skenario (%):\n", piv.round(2).to_string())
    print("\nCakupan P10-P90 per skenario (%):\n", cov.round(1).to_string())


if __name__ == "__main__":
    main()
