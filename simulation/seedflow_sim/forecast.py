"""Modul 2 - Prediksi probabilistik rasio volume dan keterlambatan lot.

Regresi kuantil LightGBM (P10, P50, P90) + kalibrasi conformal (CQR) agar
rentang P10-P90 benar-benar mencakup ~80% kejadian.
"""
import numpy as np

try:
    from lightgbm import LGBMRegressor

    def _model(q):
        return LGBMRegressor(objective="quantile", alpha=q, n_estimators=300, learning_rate=0.05,
                             num_leaves=15, min_child_samples=30, verbose=-1)
except ImportError:  # cadangan bila LightGBM belum terpasang
    from sklearn.ensemble import HistGradientBoostingRegressor

    def _model(q):
        return HistGradientBoostingRegressor(loss="quantile", quantile=q, max_iter=300, learning_rate=0.05)

FEATURES = ["sku", "planned", "arr_plan", "weather_stress", "ndvi_drop", "fo_score",
            "plant_delay_days", "qc_hist"]


class LotForecaster:
    def __init__(self, alpha=0.2):
        self.alpha = alpha  # 1 - cakupan target (0,2 -> 80%)

    def fit(self, hist, rng):
        idx = rng.permutation(len(hist))
        cut = int(0.8 * len(idx))
        tr, cal = hist.iloc[idx[:cut]], hist.iloc[idx[cut:]]
        X, Xc = tr[FEATURES], cal[FEATURES]
        self.r = {q: _model(q).fit(X, tr.true_ratio) for q in (0.1, 0.5, 0.9)}
        self.d = {q: _model(q).fit(X, tr.true_delay) for q in (0.5, 0.9)}
        # CQR: skor konformitas pada data kalibrasi
        lo, hi, y = self.r[0.1].predict(Xc), self.r[0.9].predict(Xc), cal.true_ratio.values
        s = np.maximum(lo - y, y - hi)
        n = len(s)
        self.qhat = np.quantile(s, min(1.0, (1 - self.alpha) * (n + 1) / n))
        return self

    def predict(self, lots):
        X = lots[FEATURES]
        q10 = self.r[0.1].predict(X) - self.qhat
        q50 = self.r[0.5].predict(X)
        q90 = self.r[0.9].predict(X) + self.qhat
        q10, q50, q90 = np.sort(np.vstack([q10, q50, q90]), axis=0)
        d50 = np.clip(np.round(self.d[0.5].predict(X)), 0, None)
        d90 = np.maximum(d50, np.clip(np.round(self.d[0.9].predict(X)), 0, None))
        out = lots.copy()
        out["q10"], out["q50"], out["q90"] = np.clip(q10, 0, 1.1), np.clip(q50, 0, 1.1), np.clip(q90, 0, 1.1)
        out["d50"], out["d90"] = d50, d90
        out["p_fail"] = out.qc_hist           # risiko uji mutu dari riwayat wilayah
        return out


def sample_scenarios(pred, rng, n_scen=100, rho=0.6):
    """Modul 3 - skenario pasokan berkorelasi antarlahan dalam satu wilayah (Gaussian copula)."""
    from scipy.stats import norm
    n = len(pred)
    reg = pred.region.values
    zr = rng.normal(size=(n_scen, reg.max() + 1))
    z = np.sqrt(rho) * zr[:, reg] + np.sqrt(1 - rho) * rng.normal(size=(n_scen, n))
    u = norm.cdf(z)
    q10, q50, q90 = pred.q10.values, pred.q50.values, pred.q90.values
    # invers CDF sepotong-sepotong lewat P10, P50, P90 (ekor diperpanjang linear)
    lo_tail = np.clip(q10 - (q50 - q10) * 0.5, 0, None)
    hi_tail = q90 + (q90 - q50) * 0.5
    xs = np.vstack([lo_tail, q10, q50, q90, hi_tail])
    ps = np.array([0.0, 0.1, 0.5, 0.9, 1.0])
    ratio = np.empty_like(u)
    for j in range(n):
        ratio[:, j] = np.interp(u[:, j], ps, xs[:, j])
    fail = rng.random((n_scen, n)) < pred.p_fail.values
    qty = pred.planned.values * np.clip(ratio, 0, 1.1) * (~fail)
    # keterlambatan: P50 dengan peluang 0,8; P90 (+1) di ekor
    tail = rng.random((n_scen, n))
    delay = np.where(tail < 0.8, pred.d50.values, pred.d90.values + (tail > 0.95))
    arr = pred.arr_plan.values + delay
    return qty, arr


def coverage(pred):
    y = pred.true_ratio.values
    return float(np.mean((y >= pred.q10.values) & (y <= pred.q90.values)))
