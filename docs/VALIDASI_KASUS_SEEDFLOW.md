# SeedFlow | Tahap 2 — Validasi keputusan lot cadangan

**Pertanyaan.** Ketika dua lot cadangan sama-sama berpeluang siap 80%, apakah cukup memilih yang lebih murah?

**Hasil uji.** Dalam contoh ini, cadangan lintas wilayah lebih sering tersedia saat pasokan utama kurang. Dengan tambahan biaya Rp600.000 dibanding cadangan lokal, peluang memenuhi kedua pesanan naik dari 80% menjadi 95%. Keduanya sama-sama mencapai target pasokan 1.050 kemasan pada 80% bobot skenario. Perbedaan terlihat saat memeriksa kekurangan per pesanan.

> Seluruh volume, harga, waktu, bobot skenario dan kebijakan di sini adalah asumsi uji. Perhitungan ini memeriksa konsistensi keputusan pada [Grand Design §5](GRAND_DESIGN_SEEDFLOW.md#5-system-flow-end-to-end). Kinerja model prediksi, kondisi EWINDO, manfaat finansial dan hasil JaamSim masih perlu diuji.

## 1. Satu kasus dari lahan sampai pesanan

Selasa pukul 09.00, perencana menerima revisi hasil dua lot cabai hibrida dari satu siklus lahan. Pasokan diperkirakan turun jika gangguan wilayah berlanjut. Dua mitra menawarkan masing-masing satu lot utuh berisi 200 kemasan ekuivalen untuk SKU yang sama. Keduanya tetap mengikuti pemeriksaan mutu dan pengemasan. Perencana harus memilih sebelum tahu hasil aktual.

```mermaid
flowchart TD
    A[Revisi hasil lahan] --> B[Hitung pasokan siap kirim]
    B --> C[Saring opsi berdasarkan izin, waktu dan anggaran]
    C --> D[Bandingkan dampak pada dua pesanan]
    D --> E[Ajukan tindakan atau eskalasi]
    E --> F[Catat persetujuan dan cek realisasi]
```

| Masukan pada waktu keputusan | Nilai dan aturan |
|---|---|
| Kebutuhan | Prakiraan 1.000 kemasan mencakup pesanan A sebanyak 600 dan B sebanyak 300. Sisa 100 belum dipesan. Stok pengaman akhir yang diinginkan 50. |
| Persediaan | Dari 250 kemasan, 50 sudah terikat pada pihak lain. Stok bebas 200. Kedua lot utama belum termasuk saldo. |
| Sasaran | Target siap distribusi 1.050. Kebutuhan tambahan dari semua lot 850. Kedua pesanan memiliki satu batas kirim yang sama. |
| Pelanggan | A dipenuhi dahulu, bobot 2. B berbobot 1 dan mengizinkan pengiriman sebagian. Stok pengaman merupakan sasaran akhir setelah melayani pesanan. |
| Opsi tetap | Pertahankan rencana aktif, tambah lot lokal Rp1,2 juta, atau tambah lot lintas wilayah Rp1,8 juta. Biaya merupakan komitmen tambahan penuh, termasuk jika lot terlambat. |
| Batas | Anggaran tambahan Rp2 juta. Kedua lot sekaligus berbiaya Rp3 juta sehingga gugur. Penawaran tutup pukul 14.00. Persetujuan dan reservasi memerlukan dua jam. Diasumsikan opsi diizinkan dan lot kompatibel. |
| Kebijakan uji | Peluang kedua pesanan terpenuhi lengkap harus minimal 80%. Di antara opsi layak, dahulukan kekurangan rata-rata terendah terhadap target 1.050, lalu WUD, keandalan dan biaya. Ambang layanan ini terpisah dari ambang notifikasi. |

**Penting.** Memenuhi kedua pesanan memerlukan 900 kemasan. Memenuhi seluruh prakiraan memerlukan 1.000. Mencapai target termasuk stok pengaman memerlukan 1.050. Ketiganya menjawab pertanyaan berbeda.

## 2. Perbandingan yang adil

Contoh awal Grand Design menganggap cadangan pasti siap. Pengujian ini mempertahankan bobot pasokan utama 50%, 30%, 20% dan memecahnya menjadi lima keadaan bersama. Setiap alternatif menghadapi keadaan yang sama. Nilai dalam tiga kolom terakhir sudah memasukkan stok bebas 200 dan hanya menghitung kemasan yang siap sebelum batas kirim.

| Kondisi | Bobot | Lot utama 1 + 2 | Aktif | Dengan lokal | Dengan lintas wilayah |
|---|---:|---:|---:|---:|---:|
| Pasokan lancar, kedua cadangan siap | 35% | 500 + 400 | 1.100 | 1.300 | 1.300 |
| Pasokan lancar, cadangan lintas wilayah terlambat | 15% | 500 + 400 | 1.100 | 1.300 | 1.100 |
| Gangguan sedang, kedua cadangan siap | 30% | 400 + 300 | 900 | 1.100 | 1.100 |
| Gangguan berat sewilayah, hanya cadangan lintas wilayah siap | 15% | 300 + 200 | 700 | 700 | 900 |
| Gangguan berat, kedua cadangan terlambat | 5% | 300 + 200 | 700 | 700 | 700 |

Setiap opsi cadangan menambah rata-rata 160 kemasan tepat waktu. Ketika pasokan utama tinggal 700 termasuk stok, cadangan lokal tidak tersedia dalam kedua keadaan berat. Cadangan lintas wilayah masih tersedia pada 15 dari 20 poin bobot keadaan berat. Hubungan ini sengaja dibuat untuk menguji risiko bersama. Lokasi berbeda saja tidak cukup untuk menyimpulkan risiko lebih rendah.

### Tabel inti untuk Bab III

| Ukuran | Aktif | Lokal | Lintas wilayah |
|---|---:|---:|---:|
| Biaya tambahan | Rp0 | Rp1,2 juta | Rp1,8 juta |
| Peluang mencapai 1.050 kemasan | 50% | 80% | 80% |
| Peluang kedua pesanan lengkap | 80% | 80% | **95%** |
| Rata-rata kekurangan terhadap target 1.050 | 115 | 70 | **40** |
| Rata-rata kekurangan terhadap prakiraan 1.000 | 90 | 60 | **30** |
| Rata-rata kekurangan pesanan B | 40 | 40 | **10** |
| Permintaan tak terpenuhi berbobot (WUD) | 2,67% | 2,67% | **0,67%** |

**Pemeriksaan manual.** Dengan lintas wilayah, kekurangan terhadap target terjadi pada dua keadaan berat. Rata-ratanya 15% × 150 + 5% × 350 = 40 kemasan. A selalu terpenuhi. Pada keadaan terakhir, B menerima 100 dari 300. Rata-rata kekurangan B adalah 5% × 200 = 10. WUD menjadi 10 ÷ (2 × 600 + 1 × 300) = 0,67%. Kuantitas yang terlambat tidak dihitung siap.

**Arti biaya.** Dibanding lokal, tambahan Rp600.000 mengurangi rata-rata kekurangan pesanan B sebesar 30 kemasan. Biaya tambahan per kemasan kekurangan yang dihindari adalah Rp20.000 untuk perbandingan tersebut. Ini bukan estimasi laba. Untuk menilai kelayakan ekonomi, bandingkan juga dengan rencana aktif dan minta data margin, penalti serta biaya sisa stok. Rekomendasi mengikuti prioritas layanan yang disepakati.

## 3. ACMAP untuk ditinjau manajemen

| Komponen | Tindakan |
|---|---|
| Pemicu | Revisi hasil Selasa 09.00. Perhitungan ulang menunjukkan pesanan B dapat kekurangan 200 kemasan. |
| Rekomendasi | Perencana mengajukan satu lot lintas wilayah utuh, 200 kemasan ekuivalen dengan biaya Rp1,8 juta. Jangan membuka komitmen lot utama atau memakai 50 kemasan milik pihak lain. |
| Batas keputusan | Mulai proses persetujuan dan reservasi paling lambat Selasa 12.00 waktu fasilitas. Selesaikan paling lambat 14.00. Periksa ulang waktu tersisa jika proses sudah berjalan. |
| Persetujuan | Manajemen memeriksa biaya, wewenang, status penawaran dan versi data. Petugas berwenang melakukan reservasi di sistem resmi. Status disetujui tetap menunggu bukti reservasi. |
| Jika gagal | Jika opsi lintas wilayah ditolak atau ditutup, hitung ulang opsi sah. Jika tak ada cadangan, lindungi A dan beri tahu tim komersial tentang risiko B secara internal. Notifikasi manajemen mengikuti ambang kritisnya. |
| Realisasi | Baru catat sebagai stok layak setelah penerimaan, pelepasan mutu dan pengemasan terverifikasi. Ganti proyeksi terkait agar tidak terhitung dua kali. Simpan waktu keputusan, bukti, jumlah aktual dan alasan penyimpangan. |

## 4. Kapan rekomendasi berubah?

Kecuali dinyatakan berbeda, gunakan asumsi kasus utama. Hasil di bawah diperiksa dengan [skrip hitung mandiri](../simulation/validasi_kasus_tahap2.py).

| Uji | Hasil | Alasan |
|---|---|---|
| Selasa 09.00 atau tepat 12.00 | Lintas wilayah | Masih cukup waktu, biaya di bawah batas dan kekurangan terendah. |
| Belum mulai pukul 12.01 atau opsi cadangan tidak diizinkan | Aktif | Tidak ada pengadaan sah. Rencana aktif masih memenuhi ambang 80%. |
| Anggaran Rp1,5 juta | Lokal | Kekurangan target turun dari 115 ke 70. Risiko pesanan B tetap sama. |
| Layanan wajib 96%, atau 95% dengan anggaran Rp1,5 juta | Eskalasi | Tidak ada opsi memenuhi semua aturan. Tampilkan selisih, jangan turunkan ambang otomatis. |
| Seluruh pasokan utama pasti lancar | Aktif | Tambahan tidak memperbaiki layanan dan menambah biaya. |
| Semua cadangan tertahan inspeksi hingga lewat tenggat | Aktif | Cadangan tidak menambah jumlah siap kirim. |
| Kedua cadangan selalu siap | Lokal | Hasil layanan setara sehingga biaya menentukan pilihan. Mengembalikan contoh awal Grand Design. |
| Profil kegagalan kedua cadangan ditukar | Lokal | Pilihan mengikuti waktu ketersediaan, sekalipun label wilayah tidak berubah. |
| B melarang pengiriman parsial | WUD lintas wilayah 1,00% | Saat hanya 700 siap, sisa 100 sesudah A tidak memenuhi pesanan utuh B. |

### Batas hasil dan rencana verifikasi

**Yang teruji.** Aritmetika lima keadaan, perbandingan keputusan dengan informasi yang sama, pengaruh izin, batas biaya, tenggat dan aturan parsial. Ini adalah evaluasi keputusan tetap. Tidak ada pelatihan ML atau eksekusi DES dalam tahap ini.

**Yang perlu dikonfirmasi.** Minta satu episode anonim untuk memastikan opsi cadangan, hak reservasi, waktu persetujuan, harga, status inspeksi, kaitan siklus dengan lot dan izin pengiriman parsial. Estimasi peluang bersama memerlukan banyak episode bertanggal, termasuk kejadian saat cadangan tidak tersedia. Bila bukti belum cukup, pertahankan label skenario ilustratif.

**Rencana uji untuk proposal.** JaamSim akan membandingkan rencana aktif dan satu usulan pada permintaan, gangguan serta kapasitas dasar yang sama. Uji apakah antrean inspeksi membuat lot tambahan terlambat. Mulai pemodelan dari kedatangan sebelum inspeksi agar waktu antrean tidak terhitung dua kali. Ukur jumlah siap, pesanan lengkap, WUD, waktu tunggu dan biaya. Ukur latensi memperoleh rekomendasi dari catatan aplikasi secara terpisah. Pilihan distribusi dan jumlah replikasi mengikuti data serta ketelitian yang dibutuhkan.

**Cara memeriksa ulang.** Dari direktori proyek PMIA, jalankan `python -B simulation/validasi_kasus_tahap2.py`. Pemeriksaan memakai penjumlahan berbobot eksak, tanpa pustaka tambahan atau data EWINDO.
