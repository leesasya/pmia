# SeedFlow Intelligence: kerangka simulasi

Kode ini menjalankan eksperimen di Bab III proposal: empat pendekatan alokasi
(B0, B1, B2, SeedFlow) diuji pada enam skenario gangguan (S1 sampai S6) dengan
replikasi Monte Carlo. Keluarannya langsung mengisi Tabel 9 dan Gambar 5.

Semua data dibangkitkan oleh simulator. Tidak ada data EWINDO di sini.

## Struktur

```
seedflow_sim/
  generator.py   Modul 0  simulator lot, sinyal lahan, pesanan, skenario S1-S6 (semua ASUMSI ada di atas file)
  anomaly.py     Modul 1  aturan ambang vs Isolation Forest
  forecast.py    Modul 2  LightGBM kuantil P10/P50/P90 + kalibrasi conformal (CQR)
                 Modul 3  skenario pasokan berkorelasi (Gaussian copula per wilayah)
  allocate.py    Modul 4  B0, B1 (heuristik), B2 dan SeedFlow (LP berbasis skenario, solver HiGHS)
                 Modul 5  peluang kekurangan per lot -> tingkat ACMAP (Hijau/Kuning/Oranye/Merah)
run_experiment.py        menjalankan semuanya dan menulis hasil ke results/
```

## Langkah 1: siapkan lingkungan

```
python -m venv .venv
.venv\Scripts\activate          # Windows   (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Butuh Python 3.10 atau lebih baru.

## Langkah 2: uji cepat (sekitar 10 detik)

```
python run_experiment.py --reps 3 --scen 50 --out results_uji
```

Tujuannya hanya memastikan semua modul jalan. Angkanya jangan dipakai.

## Langkah 3: jalankan eksperimen penuh (sekitar 3 menit)

```
python run_experiment.py --reps 30 --scen 100 --seed 2026 --out results
```

`--reps` jumlah replikasi per skenario, `--scen` jumlah skenario pasokan yang
dipakai SeedFlow per keputusan, `--seed` membuat hasil bisa diulang persis.

## Langkah 4: baca hasilnya

| File | Isi | Dipakai di proposal |
|---|---|---|
| `results/tabel9.md` | Rata-rata WUD, fill rate, OTIF, latensi, cakupan interval, F1 deteksi | Tabel 9 |
| `results/gambar5_wud.png` | WUD per skenario dengan CI 95% | Gambar 5 |
| `results/ringkasan.csv` | Rata-rata dan CI 95% per skenario dan metode | Pembahasan per skenario |
| `results/wilcoxon.csv` | Uji Wilcoxon berpasangan SeedFlow vs B0, B1, B2 | Klaim "berbeda signifikan" |
| `results/anomali.csv` | Presisi, recall, F1 deteksi anomali per skenario | Modul 1 |
| `results/contoh_acmap.csv` | Peluang kekurangan dan tingkat risiko per lot (S3, replikasi 0) | Contoh ACMAP, isi dasbor |
| `results/mentah.csv` | Semua hasil per replikasi | Lampiran / analisis lanjut |

## Langkah 5: analisis sensitivitas

Ubah satu asumsi di bagian KONFIGURASI `generator.py` (atau `rho` di
`forecast.sample_scenarios`), jalankan ulang ke folder lain, lalu bandingkan:

| Asumsi | Nilai dasar | Coba |
|---|---|---|
| `DEMAND_TO_SUPPLY` | 0,85 | 0,75 dan 0,95 |
| `PRIORITY_WEIGHT` | A=3, B=2, C=1 | A=5, B=2, C=1 |
| `rho` (korelasi antarlahan) | 0,6 | 0,3 dan 0,8 |
| `--scen` | 100 | 30 dan 300 |
| `BASE_QC_FAIL` | 0,03 | 0,01 dan 0,08 |

Pertanyaannya: apakah urutan metode tetap sama? Kalau iya, kesimpulan proposal
kuat terhadap asumsi.

## Asumsi penting yang harus ditulis di proposal

- Rasio hasil lot normal ~ Beta(18, 2), rata-rata 0,90.
- Peluang terlambat 0/1/2 minggu = 70%/25%/5%; peluang gagal uji mutu 3%.
- Permintaan total = 85% pasokan rencana; prioritas A/B/C = 25%/40%/35%.
- Keputusan diambil di minggu ke-6; lot tiba minggu 7-11; jatuh tempo minggu 9-12.
- Sinyal lahan berkorelasi dengan hasil nyata ditambah derau (lihat `make_instance`).
- Planner manual (B0, B1) memakai volume rencana x 0,87 (rata-rata historis).
- Setelah realisasi, stok bebas dipakai ulang untuk pesanan yang masih kurang, sama untuk semua metode.

## Keterbatasan dan pengembangan

- Hasil bergantung pada asumsi simulator; validasi dengan data EWINDO dilakukan pada tahap pilot.
- Belum ada metrik plan nervousness (perubahan alokasi antarsiklus); butuh simulasi multi-siklus.
- SeedFlow mengoptimalkan WUD, bukan OTIF; bila OTIF penting, tambahkan penalti pesanan tidak lengkap.
