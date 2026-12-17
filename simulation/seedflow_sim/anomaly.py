"""Modul 1 - Deteksi anomali berbasis sinyal lahan.

Pembanding: aturan ambang (z-score NDVI atau skor laporan lapangan rendah).
Model utama: Isolation Forest yang dilatih pada musim normal.
"""
import numpy as np
from sklearn.ensemble import IsolationForest

SIGNALS = ["weather_stress", "ndvi_drop", "fo_score", "plant_delay_days", "qc_hist"]


class AnomalyDetector:
    def fit(self, hist_normal, seed=0):
        self.mu = hist_normal.ndvi_drop.mean()
        self.sd = hist_normal.ndvi_drop.std()
        self.iforest = IsolationForest(n_estimators=300, contamination=0.08, random_state=seed)
        self.iforest.fit(hist_normal[SIGNALS])
        return self

    def rule_flags(self, lots):
        z = (lots.ndvi_drop - self.mu) / self.sd
        return ((z > 2) | (lots.fo_score <= 2)).values

    def iforest_flags(self, lots):
        return self.iforest.predict(lots[SIGNALS]) == -1


def prf(flags, truth):
    tp = int(np.sum(flags & truth)); fp = int(np.sum(flags & ~truth)); fn = int(np.sum(~flags & truth))
    return tp, fp, fn


def label(lots):
    """Lot dianggap terganggu bila volume efektif < 75% rencana atau terlambat >= 2 minggu."""
    return ((lots.true_qty < 0.75 * lots.planned) | (lots.true_delay >= 2)).values
