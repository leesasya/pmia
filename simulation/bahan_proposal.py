"""Bahan kasus SeedFlow. Jalankan dengan Python 3.10+ dan Matplotlib dari folder mana pun."""

import csv
from pathlib import Path
from fractions import Fraction

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import FancyBboxPatch
from validasi_kasus_tahap2 import A, B, BIAYA, KASUS, STOK, TARGET, Kondisi, nilai, periksa, pilih

OUT = Path(__file__).resolve().parents[1] / "docs" / "visual" / "kasus"
NAMES = {"Aktif": "Aktif", "Lokal": "Lokal", "Lintas": "Lintas wilayah"}
INK, GREEN, PALE, GOLD, GRAY = "#123D34", "#0B7255", "#B1DDCF", "#F5C47A", "#4A625B"
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "path", "svg.hashsalt": "seedflow"})


def save_csv(name, rows):
    with (OUT / (name + ".csv")).open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter=";")
        writer.writeheader()
        writer.writerows(rows)


def fmt(x):
    return f"{float(x):.4f}".rstrip("0").rstrip(".").replace(".", ",")


def run_queue(k, plan, delay):
    """Jam relatif terhadap batas kirim. Satu pelayan FIFO, lalu tahap tanpa antrean."""
    lots = [("Utama 1", -16, k.lot1), ("Utama 2", -15, k.lot2)]
    if plan != "Aktif":
        # Rekonstruksi sintetis. Indikator tahap 2 hanya menentukan kelas kedatangan.
        early = k.lokal if plan == "Lokal" else k.lintas
        lots.append(("Cadangan", -10 if early else -1, 200))
    free = -16 + delay
    events = []
    for lot, arrival, volume in lots:
        start = max(arrival, free)
        free = start + 2
        ready = free + 4
        events.append(dict(lot=lot, volume=volume, tiba_jam=arrival, mulai_jam=start,
                           tunggu_jam=start-arrival, selesai_inspeksi_jam=free,
                           siap_jam=ready, tepat_waktu=int(ready <= 0)))
    return events


def study():
    results, events, summary = [], [], []
    for delay in range(8):
        for plan in BIAYA:
            weighted = {key: Fraction() for key in ("lengkap_pct", "target_pct", "kurang_B",
                                                      "kurang_target", "wud_pct")}
            for i, k in enumerate(KASUS, 1):
                key = dict(beban_awal_jam=delay, rencana=NAMES[plan], skenario=f"S{i}", bobot_pct=k.persen)
                log = run_queue(k, plan, delay)
                events.extend({**key, **event} for event in log)
                assert all(e["tunggu_jam"] >= 0 for e in log)
                assert all(a["selesai_inspeksi_jam"] <= b["mulai_jam"] for a, b in zip(log, log[1:]))
                ready = STOK + sum(e["volume"] * e["tepat_waktu"] for e in log)
                assert ready >= A  # Batas rentang uji ini, sesuai aturan A utuh.
                shortage = max(0, A + B - ready)
                gap = max(0, TARGET - ready)
                results.append({**key, "siap_kemasan":ready, "kirim_A":A, "kirim_B":B-shortage,
                                "kurang_B":shortage, "kurang_target":gap,
                                "wud_pct":fmt(Fraction(100*shortage, 2*A+B))})
                p = Fraction(k.persen, 100)
                weighted["lengkap_pct"] += p * 100 * (shortage == 0)
                weighted["target_pct"] += p * 100 * (gap == 0)
                weighted["kurang_B"] += p * shortage
                weighted["kurang_target"] += p * gap
                weighted["wud_pct"] += p * 100 * shortage / (2*A + B)
            reference = nilai(plan if delay <= 6 else "Aktif")
            assert all(reference[k] == v for k, v in weighted.items())
            summary.append(dict(beban_awal_jam=delay, rencana=NAMES[plan], biaya_rp=BIAYA[plan],
                                **{k:fmt(v) for k, v in weighted.items()}))
    assert len(results) == 120 and len(events) == 320 and len(summary) == 24
    save_csv("hasil_skenario", results)
    save_csv("log_antrean", events)
    save_csv("ringkasan", summary)
    blocked = tuple(Kondisi(k.persen, k.lot1, k.lot2, 0, 0) for k in KASUS)
    assert pilih(blocked) == "Aktif" and pilih() == "Lintas"
    print("120 kombinasi, 320 catatan lot, 24 ringkasan. Pemeriksaan lulus.")


def canvas(h):
    fig = plt.figure(figsize=(8, h), facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 100), ylim=(0, 100))
    ax.axis("off")
    return fig, ax


def text(ax, x, y, s, size=12, bold=False, color=INK, align="left"):
    ax.text(x, y, s, fontsize=size, weight="bold" if bold else "normal",
            color=color, va="center", ha=align, linespacing=1.35)


def export(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(OUT / f"{name}.{ext}", dpi=320, metadata={"Date": None} if ext == "svg" else None)
    plt.close(fig)


def distribution():
    fig, ax = canvas(3.4)
    text(ax, 1, 92, "Peluang pemenuhan pasokan pada batas kirim", 15, True)
    colors = [GREEN, PALE, GOLD]
    for x, c, legend in zip([1, 26, 64], colors, ["Target tercapai", "Pesanan lengkap saja", "Pesanan B kurang"]):
        ax.barh(77, 2.1, left=x, color=c, height=5)
        text(ax, x+3, 77, legend, 10.6)
    for y, plan in zip([61, 44, 27], BIAYA):
        h = nilai(plan)
        a, b = h["target_pct"], h["lengkap_pct"]
        text(ax, 1, y, NAMES[plan], 11.5, True)
        x = 23
        for value, color in zip([a, b-a, 100-b], colors):
            width = float(value) * .76
            if width:
                ax.barh(y, width, left=x, height=13, color=color)
                text(ax, x+width/2, y, f"{value}%", 10 if value <= 5 else 12, True,
                     "white" if color == GREEN else INK, "center")
            x += width
    text(ax, 1, 8, "Ilustrasi  ·  Dua pesanan lengkap mulai 900 kemasan. Target pasokan 1.050 kemasan.", 10, color=GRAY)
    export(fig, "peluang_pasokan")


def queue_chart():
    fig, ax = canvas(3.6)
    text(ax, 1, 93, "Kapan cadangan lintas wilayah siap dikirim?", 15, True)
    text(ax, 1, 81, "Skenario S4  ·  Gangguan berat  ·  Jam 0 adalah batas kirim", 11, color=GRAY)
    for x, col, s in [(1, GOLD, "Antrean"), (22, GREEN, "Inspeksi"), (44, PALE, "Proses lanjutan")]:
        ax.barh(67, 2.1, left=x, height=5, color=col)
        text(ax, x+3, 67, s, 11)
    def pos(t):
        return 27 + 5.2 * (t + 10)
    for y, d in [(51, 0), (29, 7)]:
        e = run_queue(KASUS[3], "Lintas", d)[-1]
        text(ax, 1, y, f"Beban awal {d} jam", 11, True)
        for col, start, end in [(GOLD, -10, e["mulai_jam"]), (GREEN, e["mulai_jam"], e["selesai_inspeksi_jam"]),
                                (PALE, e["selesai_inspeksi_jam"], e["siap_jam"])]:
            ax.barh(y, pos(end)-pos(start), left=pos(start), height=12, color=col)
        text(ax, pos(e["siap_jam"])+1.3, y, f'{e["siap_jam"]:+d} jam', 11, True)
    ax.plot([pos(0)]*2, [19, 64], lw=1.4, ls="--", color=INK)
    for t in [-10, -8, -6, -4, -2, 0]:
        text(ax, pos(t), 13, str(t), 10, t == 0, align="center")
    text(ax, 1, 3.8, "Uji antrean sintetis  ·  Satu petugas  ·  Durasi dan waktu kedatangan diasumsikan.", 10, color=GRAY)
    export(fig, "waktu_cadangan")


def flow():
    fig, ax = canvas(3.8)
    def block(x, y, w, h, title, body, color):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=1.8",
                                    facecolor=color, edgecolor="none"))
        text(ax, x+w/2, y+h-8, title, 11.4, True, align="center")
        text(ax, x+w/2, y+13.5, body, 10.6, align="center")
    def arrow(a, b, both=False):
        ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="<->" if both else "->",
                    color=INK, lw=1.6, shrinkA=1, shrinkB=1))
    block(1, 59, 29, 38, "1   Integrasi data", "Revisi hasil lahan, lot,\nstok dan pesanan", "#EAF1EF")
    block(35, 59, 30, 38, "2   Prediksi", "Anomali dan estimasi\nkemasan siap kirim", "#EAF1EF")
    block(70, 59, 29, 38, "3   Optimasi", "Pilih lot dan alokasi\nsesuai batas wajib", "#D9F1E6")
    arrow((30, 78), (35, 78))
    arrow((65, 78), (70, 78))
    arrow((84.5, 59), (84.5, 42))
    text(ax, 82, 50, "Usulan tindakan", 10, color=GRAY, align="right")
    block(61, 4, 38, 38, "4   Keputusan manusia", "Perencana mengajukan usulan.\nManajemen memberi keputusan.", "#D9F1E6")
    block(1, 4, 36, 38, "5   Simulasi opsional", "Uji rencana aktif dan usulan\npada antrean yang sama.", "#FFF2DC")
    arrow((37, 23), (61, 23), True)
    text(ax, 49, 32, "Atas permintaan", 10, color=GRAY, align="center")
    text(ax, 49, 14, "Hasil uji", 10, color=GRAY, align="center")
    export(fig, "alur_sistem")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    periksa()
    study()
    distribution()
    queue_chart()
    flow()
