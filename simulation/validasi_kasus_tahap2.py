"""Audit aritmetika kasus sintetis Tahap 2. Python 3.10+, tanpa dependensi."""

from dataclasses import dataclass
from fractions import Fraction


# Volume dalam kemasan siap kirim pada satu tenggat, biaya dalam rupiah.
STOK = 250 - 50
A, B = 600, 300
FORECAST = 1000  # Sudah termasuk A dan B
TARGET = FORECAST + 50
BIAYA = {"Aktif": 0, "Lokal": 1_200_000, "Lintas": 1_800_000}
BATAS_MULAI = 14 * 60 - 120


@dataclass(frozen=True)
class Kondisi:
    persen: int
    lot1: int
    lot2: int
    lokal: int
    lintas: int


# Tiap baris berlaku untuk semua alternatif. Pilih satu rencana sebelum hasil diketahui.
KASUS = (
    Kondisi(35, 500, 400, 200, 200),
    Kondisi(15, 500, 400, 200, 0),
    Kondisi(30, 400, 300, 200, 200),
    Kondisi(15, 300, 200, 0, 200),
    Kondisi(5, 300, 200, 0, 0),
)


def nilai(rencana, kondisi=KASUS, parsial_b=True):
    assert sum(k.persen for k in kondisi) == 100
    hasil = dict.fromkeys(["target_pct", "lengkap_pct", "kurang_target",
                           "kurang_forecast", "kurang_B", "wud_pct", "tambahan"], Fraction())
    for k in kondisi:
        assert k.persen >= 0 and min(k.lot1, k.lot2) >= 0
        ekstra = {"Aktif": 0, "Lokal": k.lokal, "Lintas": k.lintas}[rencana]
        assert ekstra in (0, 200)
        siap = STOK + k.lot1 + k.lot2 + ekstra
        kirim_a = A if siap >= A else 0
        kirim_b = min(B, siap - kirim_a)
        if not parsial_b and kirim_b < B:
            kirim_b = 0
        assert kirim_a + kirim_b <= siap
        kurang_a, kurang_b = A - kirim_a, B - kirim_b
        p = Fraction(k.persen, 100)
        hasil["target_pct"] += p * 100 * (siap >= TARGET)
        hasil["lengkap_pct"] += p * 100 * (kurang_a + kurang_b == 0)
        hasil["kurang_target"] += p * max(0, TARGET - siap)
        hasil["kurang_forecast"] += p * max(0, FORECAST - siap)
        hasil["kurang_B"] += p * kurang_b
        hasil["wud_pct"] += p * 100 * (2 * kurang_a + kurang_b) / (2 * A + B)
        hasil["tambahan"] += p * ekstra
    return hasil


def pilih(kondisi=KASUS, menit=9 * 60, anggaran=2_000_000, layanan=80, tersedia=True):
    # Ambang layanan berlaku pada peluang memenuhi kedua pesanan bersama.
    layak = []
    for nama, biaya in BIAYA.items():
        if nama != "Aktif" and (not tersedia or menit > BATAS_MULAI or biaya > anggaran):
            continue
        h = nilai(nama, kondisi)
        if h["lengkap_pct"] < layanan:
            continue
        layak.append((h["kurang_target"], h["wud_pct"], -h["target_pct"],
                      -h["lengkap_pct"], biaya, nama))
    return min(layak)[-1] if layak else "Eskalasi"


def periksa():
    assert TARGET - STOK == 850
    # Rekonsiliasi dengan contoh awal yang mengasumsikan lot cadangan pasti siap.
    pasti = tuple(Kondisi(k.persen, k.lot1, k.lot2, 200, 200) for k in KASUS)
    assert tuple(nilai("Lintas", pasti).values()) == (80, 100, 30, 20, 0, 0, 200)
    ekspektasi = {
        "Aktif": (50, 80, 115, 90, 40, Fraction(8, 3), 0),
        "Lokal": (80, 80, 70, 60, 40, Fraction(8, 3), 160),
        "Lintas": (80, 95, 40, 30, 10, Fraction(2, 3), 160),
    }
    for nama, target in ekspektasi.items():
        hasil = nilai(nama)
        assert tuple(hasil.values()) == target, hasil
        print(nama, {k: round(float(v), 4) for k, v in hasil.items()})
    assert nilai("Lintas", parsial_b=False)["wud_pct"] == 1
    uji = [
        ("Dasar", {}, "Lintas"),
        ("Tepat pukul 12.00", {"menit": 720}, "Lintas"),
        ("Lewat satu menit", {"menit": 721}, "Aktif"),
        ("Anggaran terbatas", {"anggaran": 1_500_000}, "Lokal"),
        ("Tanpa izin cadangan", {"tersedia": False}, "Aktif"),
        ("Syarat 96 persen", {"layanan": 96}, "Eskalasi"),
        ("Anggaran sempit dan syarat 95 persen", {"anggaran": 1_500_000, "layanan": 95}, "Eskalasi"),
        ("Normal", {"kondisi": (Kondisi(100, 500, 400, 200, 200),)}, "Aktif"),
        ("Inspeksi menahan semua cadangan", {"kondisi": tuple(
            Kondisi(k.persen, k.lot1, k.lot2, 0, 0) for k in KASUS)}, "Aktif"),
        ("Profil kesiapan identik", {"kondisi": pasti}, "Lokal"),
        ("Profil kegagalan tertukar", {"kondisi": tuple(
            Kondisi(k.persen, k.lot1, k.lot2, k.lintas, k.lokal) for k in KASUS)}, "Lokal"),
    ]
    for kasus, masukan, harapan in uji:
        terpilih = pilih(**masukan)
        assert terpilih == harapan, (kasus, terpilih, harapan)
        print(f"OK  {kasus} : {terpilih}")


if __name__ == "__main__":
    periksa()
