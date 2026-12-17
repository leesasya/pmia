"""Modul 4 - Alokasi pasokan + pembanding, dan evaluasi pada realisasi.

Keputusan: x[l,o] = porsi output lot l yang dialokasikan ke pesanan o (0..1).
Pesanan o menerima sum_l x[l,o] * qty_l bila lot l tiba paling lambat due_o.
Bentuk ini membuat masalah berbasis skenario tetap linear (LP), sehingga cepat.
"""
import time
import numpy as np
from scipy.optimize import linprog
from scipy import sparse


# ------------------------------------------------------------- pembanding
EXPECTED_YIELD = 0.87   # rata-rata historis rasio hasil x (1 - gagal uji mutu), dipakai planner manual


def greedy(lots, orders, by_priority):
    """B0 (urutan pesanan) dan B1 (aturan prioritas): volume rencana x hasil rata-rata historis."""
    L, O = len(lots), len(orders)
    exp_qty = lots.planned.values.astype(float) * EXPECTED_YIELD
    cap = exp_qty.copy()
    x = np.zeros((L, O))
    lot_order = np.argsort(lots.arr_plan.values, kind="stable")
    if by_priority:
        seq = orders.sort_values(["weight", "due"], ascending=[False, True]).index
    else:
        seq = orders.sort_values("fcfs_rank").index
    for oi in seq:
        o = orders.index.get_loc(oi)
        need = orders.qty.iloc[o]
        for l in lot_order:
            if need <= 1e-9:
                break
            if lots.arr_plan.iloc[l] <= orders.due.iloc[o] and cap[l] > 1e-9:
                take = min(cap[l], need)
                x[l, o] = take / exp_qty[l]
                cap[l] -= take
                need -= take
    return x


# ---------------------------------------------------------- optimasi (LP)
def optimize(qty, arr, orders, eps=1e-6):
    """qty, arr: matriks [S, L] dari skenario (S=1 untuk B2 deterministik)."""
    S, L = qty.shape
    O = len(orders)
    d = orders.qty.values; w = orders.weight.values; due = orders.due.values
    nx, nu = L * O, O * S
    c = np.concatenate([np.full(nx, eps), np.tile(w, S) / S])
    # sum_o x[l,o] <= 1
    rows, cols = np.repeat(np.arange(L), O), np.arange(nx)
    A1 = sparse.csr_matrix((np.ones(nx), (rows, cols)), shape=(L, nx + nu))
    # -sum_l qty[s,l]*ot[s,l,o]*x[l,o] - u[o,s] <= -d_o
    r, cc, v = [], [], []
    for s in range(S):
        ot = arr[s][:, None] <= due[None, :]          # [L, O]
        coef = qty[s][:, None] * ot                   # [L, O]
        for o in range(O):
            row = s * O + o
            ls = np.flatnonzero(coef[:, o] > 0)
            r += [row] * len(ls); cc += list(ls * O + o); v += list(-coef[ls, o])
            r.append(row); cc.append(nx + row); v.append(-1.0)
    A2 = sparse.csr_matrix((v, (r, cc)), shape=(nu, nx + nu))
    A = sparse.vstack([A1, A2]).tocsr()
    b = np.concatenate([np.ones(L), -np.tile(d, S)])
    bounds = [(0, 1)] * nx + [(0, dv) for dv in np.tile(d, S)]
    res = linprog(c, A_ub=A, b_ub=b, bounds=bounds, method="highs")
    if not res.success:
        raise RuntimeError(res.message)
    return res.x[:nx].reshape(L, O)


# --------------------------------------------------------------- evaluasi
def evaluate(x, lots, orders, recourse=True):
    """Realisasi rencana. Sisa stok (porsi tak teralokasi, kelebihan, atau terlambat untuk
    pesanan aslinya) dipakai ulang untuk pesanan yang masih kurang, urut prioritas lalu
    jatuh tempo. Langkah ini sama untuk semua metode."""
    qty, arr = lots.true_qty.values, lots.true_arr.values
    d, w, due = orders.qty.values, orders.weight.values, orders.due.values
    ot = arr[:, None] <= due[None, :]
    contrib = x * qty[:, None] * ot                     # [L, O]
    tot = contrib.sum(0)
    scale = np.where(tot > d, d / np.maximum(tot, 1e-12), 1.0)
    used = contrib * scale[None, :]
    delivered = used.sum(0)
    if recourse:
        free = np.maximum(qty - used.sum(1), 0.0)       # stok bebas per lot
        for o in np.lexsort((due, -w)):                 # prioritas tinggi dulu, lalu jatuh tempo
            need = d[o] - delivered[o]
            for l in np.argsort(arr):
                if need <= 1e-9:
                    break
                if arr[l] <= due[o] and free[l] > 1e-9:
                    t = min(free[l], need); free[l] -= t; need -= t; delivered[o] += t
    delivered = np.minimum(delivered, d)
    unmet = d - delivered
    return {"w_unmet": float((w * unmet).sum()), "w_demand": float((w * d).sum()),
            "delivered": float(delivered.sum()), "demand": float(d.sum()),
            "otif_orders": int((delivered >= 0.99 * d).sum()), "orders": len(d)}


def risk_tiers(lots, qty, arr):
    """Peluang kekurangan per lot dari skenario, dipetakan ke tingkat ACMAP (Tabel 4)."""
    p = ((qty < 0.8 * lots.planned.values) | (arr >= lots.arr_plan.values + 2)).mean(0)
    tier = np.select([p < 0.10, p < 0.30, p < 0.60], ["Hijau", "Kuning", "Oranye"], "Merah")
    out = lots[["lot", "sku", "region", "planned", "arr_plan"]].copy()
    out["p_short"], out["tier"] = p, tier
    return out


def timed(fn, *a, **k):
    t = time.perf_counter(); r = fn(*a, **k); return r, time.perf_counter() - t
