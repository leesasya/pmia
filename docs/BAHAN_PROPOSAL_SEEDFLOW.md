# Bahan penulisan proposal SeedFlow Intelligence

Panduan untuk penulis PMIA 2026 · Business & Technology Innovation Challenge · Precision Farming

**Keputusan utama dalam kasus ini** adalah apakah perencana perlu mengamankan satu lot cadangan sebelum waktu reservasi habis. Revisi hasil lahan memicu keputusan. Ukuran keberhasilannya adalah jumlah benih yang lolos proses dan siap memenuhi pesanan pada tenggat asli. Dalam contoh tim, cadangan lintas wilayah melindungi pesanan B lebih sering daripada cadangan lokal dengan tambahan biaya Rp600.000. Antrean inspeksi yang panjang bisa menghapus keunggulan itu.

**Paket yang disarankan untuk naskah** mencakup lima tabel isi dan tiga gambar. Tabel dan gambar di bawah sudah dilengkapi angka, lokasi, sumber, serta batas interpretasi. Bagian bertanda *bahan kerja* cukup disimpan tim. Nomor halaman merupakan saran penyuntingan. Naskah, abstrak terkirim, dan gambar asli tetap terpisah.

## 1. Pegangan penulis

| Bahan | Gunakan untuk |
|---|---|
| [Pedoman hlm. 5, 7–8](.pdf/GUIDELINES%20PMIA%202026.pdf#page=5) dan [template Word](.doc/Template_Proposal_PMIA_2026%20%281%29.docx) | Bobot penilaian, struktur, formulir dan format. Maksimum **20 halaman termasuk seluruh bagian awal, pustaka dan CV**. |
| [Abstrak yang dikirim](.pdf/PMIA_2026%20Abstrak%20.pdf) | Pertahankan judul dan inti prediktif–preskriptif, anomali, alokasi multi-lot, reservasi, ACMAP, permintaan tak terpenuhi berbobot dan latensi perencanaan. |
| [Draf Be ep Ge ep](.doc/Proposal_PMIA_Be%20ep%20Ge%20ep.docx) dan [peta revisi](PETA_REVISI_PROPOSAL_SEEDFLOW.md) | Sumber naskah dan peta pemangkasan. Draf sebelumnya terukur 26 halaman. Gunakan pemetaan 14 tabel pada bagian 5 panduan ini. |
| [Grand design](GRAND_DESIGN_SEEDFLOW.md) dan [keputusan tim](KEPUTUSAN_SEEDFLOW.md) | Batas solusi dan peran. Utamakan pencegahan gangguan pasokan masuk, lalu siapkan kontingensi untuk pesanan yang tersisa. Satu varietas cabai hibrida, satu SKU, satu fasilitas. |
| [Validasi kasus tahap 2](VALIDASI_KASUS_SEEDFLOW.md) dan [skrip acuan](../simulation/validasi_kasus_tahap2.py) | **Sumber angka dashboard.** Cadangan dapat terlambat. Contoh awal Grand Design §5 menganggap cadangan pasti siap dan menghasilkan 100% pesanan lengkap. Pakai 95% untuk kasus versi ini. |
| [Bukti industri beserta halaman sumber](.md/Bukti_Industri_SeedFlow_2026-12-19.md) dan [kajian pustaka](.md/Kajian_dan_Spesifikasi_SeedFlow.md) | Cari dasar masalah dan pembanding. Sitir publikasi asli dalam proposal. Tandai asumsi kasus dan bagian yang masih perlu konfirmasi. |

**Alokasi halaman yang disarankan.** Bagian awal 1–4, Bab I 5–6, Bab II 7–8, Bab III 9–13, Bab IV 14, Bab V 15, pustaka 16–17, CV 18–20. Pertahankan A4, margin 2,54 cm, Times New Roman 11 pt, spasi tunggal, dan sitasi APA. Gunakan tabel Word yang bisa disunting. Jika ruang sempit, potong pengulangan sebelum memperkecil teks.

**Cara memenuhi tiga aspek penilaian.** Untuk kelayakan dan relevansi (30), tunjukkan jalur data lahan ke lot dan pihak yang berwenang. Untuk orisinalitas dan kreativitas (30), jelaskan keputusan yang berubah setelah risiko bersama dan waktu proses diperhitungkan. Untuk inovasi dan potensi dampak (40), tampilkan pembanding, sisa risiko, biaya dan satu kondisi ketika usulan gagal. Bobot ini berasal dari parameter penilaian ide pada pedoman, bukan kuota halaman.

## 2. Daftar gambar dan tautan siap pakai

| Urutan dan lokasi | Berkas dan keterangan gambar yang disarankan | Fungsi dan batas |
|---|---|---|
| Gambar 1 · §3.1 hlm. 9 | [Alur lima modul PNG](visual/kasus/alur_sistem.png) atau [SVG](visual/kasus/alur_sistem.svg). *Alur keputusan pasokan SeedFlow dari revisi hasil lahan hingga persetujuan manusia.* Sumber ilustrasi tim. | Versi horizontal berbahasa Indonesia untuk lebar cetak sekitar 15,9 cm. [Desain sistem asli](visual/system_design.png) berukuran 462 × 1.022 piksel. Bila memakai versi asli, periksa panah di latar putih dan perbaiki label “intrepertation made”. Pilih satu gambar. |
| Gambar 2 · §3.1–3.2 hlm. 10 | [Desktop PNG](visual/Desktop.png) · [frame Figma desktop](https://www.figma.com/design/zNweFVG1J6HtGlRHWyqNHe/pmia?node-id=45-2). *Prototipe keputusan pasokan cabai hibrida pada Selasa pukul 09.00.* Sumber rancangan tim, data ilustratif. | Tempel selebar kolom. Pastikan angka biaya, peluang dan tenggat tetap tercantum dalam teks atau tabel. Pembaca harus bisa memahami kasus tanpa membuka Figma. |
| Gambar 3 · §3.4 hlm. 12 | [Grafik peluang PNG](visual/kasus/peluang_pasokan.png) atau [SVG](visual/kasus/peluang_pasokan.svg). *Distribusi hasil tiga rencana pada lima skenario pasokan berbobot.* Sumber perhitungan tim, data sintetis tahap 2. | Setiap batang berjumlah 100%. Hijau tua berarti ≥1.050 kemasan, hijau muda 900–1.049, jingga <900. Pesanan lengkap mencakup kedua bagian hijau. Pada rencana lintas wilayah, 80% + 15% = 95%. |
| Gambar tambahan · hanya jika ruang cukup | [Waktu cadangan PNG](visual/kasus/waktu_cadangan.png) atau [SVG](visual/kasus/waktu_cadangan.svg). *Pengaruh beban awal inspeksi pada kesiapan lot cadangan dalam skenario S4.* Sumber uji antrean deterministik tim di Python. | Ini gambar terbaik bila ingin menonjolkan keterbatasan operasional. Bila hanya tersedia ruang untuk satu grafik dan peluang sudah dijelaskan di tabel, pakai gambar ini menggantikan Gambar 3. |

**Bahan presentasi dan pemeriksaan.** [Mobile PNG](visual/Mobile.png) · [frame Figma mobile](https://www.figma.com/design/zNweFVG1J6HtGlRHWyqNHe/pmia?node-id=46-2) · [perhitungan](visual/Dasar%20perhitungan.png) · [aktif](visual/Aktif.png) · [lokal](visual/Lokal.png) · [lintas wilayah](visual/Lintas%20wilayah.png) · [simulasi](visual/Simulasi.png) · [pengajuan](visual/Pengajuan.png). Mobile hanya menampilkan layar pertama dalam PNG. Dialog simulasi dan pengajuan memberi umpan balik demo. Sebelum mencantumkan tautan, cek akses lihat dari akun di luar tim. Jangan menyertakan tautan edit privat sebagai satu-satunya bukti.

## 3. Lima tabel isi yang direkomendasikan

Template secara eksplisit menyediakan tabel SWOT. Empat tabel lain merupakan pilihan editorial untuk menjawab kebutuhan Bab II dan III. Gunakan judul di atas tabel, satuan pada judul kolom atau baris, serta sumber dan asumsi tepat di bawahnya. Tabel tidak perlu diulang dalam paragraf.

### Tabel 1. Posisi SeedFlow terhadap penelitian dan solusi terdahulu

**Bab II, akhir hlm. 8.** Pertahankan tiga pembanding dan satu baris usulan. Susunan kolom sekitar 25%, 36%, 39%.

| Pembanding | Kemampuan yang relevan | Pertanyaan untuk kasus SeedFlow |
|---|---|---|
| [Jones et al. (2003), Syngenta](https://doi.org/10.1287/inte.33.1.80.12718) | Perencanaan produksi jagung benih musim kedua setelah ketidakpastian hasil dan permintaan berkurang. | Apakah revisi hasil cabai masih memberi cukup waktu untuk mengamankan satu lot sebelum penawaran tutup? |
| [Bertsimas dan Kallus, *From Predictive to Prescriptive Analytics*](https://doi.org/10.1287/mnsc.2018.3253) | Menilai bagaimana informasi prediktif membantu memilih keputusan operasional, termasuk inventori. | Apakah keputusan mengurangi kekurangan pesanan pada tenggat yang sama? |
| [Oracle Backlog Management 26B](https://docs.oracle.com/en/cloud/saas/readiness/scm/26b/scp26b/26B-sc-planning-wn-t69158.htm) | Prioritas pesanan dan simulasi kombinasi jadwal serta sumber pasokan. | Bagaimana waktu inspeksi dan batas reservasi memengaruhi opsi yang layak? |
| SeedFlow, usulan tim | Menelusuri revisi hasil satu siklus hingga kesiapan lot, biaya, dan risiko per pesanan. | Uji apakah cadangan masih siap saat pasokan utama terganggu dan apakah tindakan masih bisa disetujui tepat waktu. |

**Sumber dan cara pakai.** Cantumkan sitasi singkat di sel dan metadata APA dari penerbit di daftar pustaka. Pembeda yang dapat diuji ialah hubungan sinyal lahan, risiko bersama, mutu dan batas tindakan per pesanan. Hindari klaim “pertama”, asumsi produk tertentu digunakan EWINDO, atau pernyataan bahwa kompetitor tidak mampu melakukan fungsi tertentu.

### Tabel 2. Masukan, pemeriksaan, dan keluaran perencanaan

**§3.1 hlm. 9–10.** Fokus pada data yang perlu tersedia dan keputusan yang berubah. Gunakan ini untuk menjaga kaitan dengan Precision Farming meskipun tampilan akhirnya adalah dashboard pasokan.

| Masukan minimum dan sumber calon | Pemeriksaan atau proses | Keluaran |
|---|---|---|
| ID siklus, lahan anonim, revisi volume dan tanggal dari laporan lapangan. Sinyal lingkungan bertanggal bila tersedia. | Cocokkan fase, wilayah dan waktu laporan diterima. Tandai anomali unik dan ketidaklengkapan. | Revisi estimasi hasil dan rentang waktu panen per siklus. |
| ID siklus–lot, waktu tiba, kuantitas, status mutu dan selesai kemas dari operasi serta tim mutu. | Rekonsiliasi pemecahan lot. Konversi ke kemasan ekuivalen, periksa kapasitas dan status pelepasan. | Perkiraan jumlah siap pada tenggat. Hanya pelepasan resmi yang mengubah status aktual. |
| Prakiraan per SKU, pesanan bertenggat, prioritas, saldo, reservasi dan stok pengaman. | Hindari hitung ganda. Kunci stok terikat dan komitmen lama. | Kebutuhan dari lot, kekurangan per pesanan dan prioritas perlindungan. |
| Penawaran lot utuh, kecocokan varietas, harga, izin, waktu tutup dan lama proses. | Saring opsi yang melanggar aturan. Bandingkan kekurangan, keandalan dan biaya. | Rencana aktif, usulan cadangan atau eskalasi, berikut alasan dan batas mulai. |
| Versi data, waktu hitung, persetujuan dan bukti reservasi. | Pisahkan rekomendasi, persetujuan dan pelaksanaan. Periksa ulang bila data berubah. | Riwayat keputusan, status tindakan, latensi dan dasar evaluasi. |

**Sumber.** Grand Design §§4.1–4.5. Nama kolom di atas adalah kebutuhan rancangan. Akses riwayat EWINDO, kualitas data, dan hak reservasi belum dikonfirmasi. Gunakan laporan yang tersedia tanpa mengharuskan perubahan pekerjaan petani.

### Tabel 3. Perbandingan tiga rencana pada satu batas kirim

**§3.4 hlm. 11–12.** Ini tabel angka utama. Kolom pertama sekitar 46%. Gunakan ketiga kolom rencana selebarnya sama. Bila Gambar 3 dipakai, dua baris peluang boleh diringkas dengan tetap menyebut kedua ambang di keterangan gambar.

| Indikator | Aktif | Lokal | Lintas wilayah |
|---|---:|---:|---:|
| Lot tambahan yang dipesan jika disetujui (kemasan ekuivalen) | 0 | 200 | 200 |
| Biaya tambahan yang diasumsikan | Rp0 | Rp1,2 juta | Rp1,8 juta |
| Peluang A dan B lengkap (≥900 kemasan) | 80% | 80% | **95%** |
| Peluang target tercapai (≥1.050 kemasan) | 50% | 80% | **80%** |
| Kekurangan rata-rata terhadap target (kemasan) | 115 | 70 | **40** |
| Kekurangan rata-rata B (kemasan) | 40 | 40 | **10** |
| Permintaan tak terpenuhi berbobot prioritas atau WUD | 2,67% | 2,67% | **0,67%** |

**Sumber.** [Ringkasan komputasi](visual/kasus/ringkasan.csv), tiga baris dengan beban awal 0 jam, cocok dengan [kasus tahap 2](VALIDASI_KASUS_SEEDFLOW.md). Seluruh peluang berasal dari bobot asumsi. Peluang pemenuhan pesanan bertambah **15 poin persentase** dan WUD turun **2 poin persentase** dibanding aktif. Kekurangan terburuk B masih 200 kemasan. Rata-rata kekurangan B sebesar 10 memperhitungkan kemungkinan 0 dan 200.

**Kartu tindakan ACMAP untuk ditempatkan dekat Tabel 3.** Cukup satu kotak atau keterangan singkat dengan elemen berikut. Jika ruang sempit, jadikan catatan di bawah tabel.

- **Pemicu dan usulan.** Selasa 09.00, estimasi dua lot utama turun. Perencana mengajukan satu lot lintas wilayah berisi 200 kemasan ekuivalen seharga Rp1,8 juta dari batas Rp2 juta.
- **Prasyarat dan tenggat.** Periksa kecocokan, izin, versi data, ketersediaan tawaran dan peluang siap setelah inspeksi. Mulai paling lambat **12.00**, selesaikan reservasi paling lambat **14.00** waktu fasilitas. Dua jam adalah asumsi proses persetujuan dan reservasi.
- **Pemilik dan status.** Manajemen menilai dan menyetujui. Petugas berwenang melakukan reservasi pada sistem resmi. Tetap tampilkan “menunggu konfirmasi” sampai bukti reservasi diterima. Saldo siap kirim baru berubah setelah pelepasan aktual.
- **Jika gagal.** Hitung ulang opsi sah. Bila tidak ada cadangan, lindungi A dan sampaikan risiko B kepada tim komersial. Eskalasi jika tidak ada opsi memenuhi batas wajib. Peringatan kritis mengikuti kebijakan manajemen.

### Tabel 4. Tahapan implementasi, sumber daya, dan bukti keberhasilan

**§3.3 hlm. 11 atau 13 sesuai tata letak.** Jika tabel ini diletakkan sebelum perbandingan, tukar nomor Tabel 3 dan 4 beserta rujukannya. Gunakan urutan fase selama jadwal perusahaan belum tersedia.

| Fase dan status | Pelaksana dan kebutuhan | Bukti untuk melanjutkan |
|---|---|---|
| 1. Uji kasus dan desain · tersedia | Tim, skenario sintetis, Python, Figma | Angka bisa dihitung ulang, keputusan berubah ketika waktu atau izin berubah, prototipe memperlihatkan tindakan. |
| 2. Pemetaan data · direncanakan | Perencana, operasi dan mutu. Satu episode anonim dari siklus hingga pengiriman. | Lot, satuan, tanggal, izin dan reservasi dapat ditelusuri tanpa hitung ganda. |
| 3. Prediksi dan optimasi · direncanakan | Tim analitik, riwayat banyak siklus bertanggal, komputer atau server uji. | Bandingkan estimasi dengan acuan sederhana pada periode lebih baru. Uji batas wajib, WUD, pesanan lengkap dan latensi. |
| 4. Uji proses dan web · direncanakan | Tim pengembang dan operasi, satu model JaamSim, data antrean, aplikasi dan pencatatan waktu. | Bandingkan rencana aktif dengan satu usulan pada gangguan yang sama. Periksa jejak lot dan ketepatan waktu. |
| 5. Uji paralel terbatas · bersyarat | Izin EWINDO, perencana, manajemen, petugas reservasi. Satu SKU dan fasilitas. | Catat alasan terima atau tolak, waktu sampai putusan, selisih hasil dan biaya. Tidak ada transaksi otomatis. |

**Biaya yang perlu diminta.** Jam kerja per peran × tarif, server × lama penggunaan, pemetaan data, pemeliharaan, pelatihan dan biaya operasional perubahan rencana. Rp2 juta adalah batas pengadaan pada satu kasus. Angka tersebut tidak mewakili anggaran pengembangan aplikasi. Tunda ROI sampai ada dasar biaya dan manfaat.

### Tabel 5. SWOT dan kelayakan implementasi

**Bab IV hlm. 14.** Pertahankan dua kolom dan empat baris sesuai template. Masukkan implikasi serta mitigasi dalam kolom uraian.

| Aspek | Uraian yang perlu dicakup |
|---|---|
| Strength (Kekuatan) | Secara teknis, hubungan lot dengan pesanan dan batas waktu bisa ditelusuri. Secara operasional, perencana melihat biaya dan risiko sebelum meminta persetujuan. |
| Weakness (Kelemahan) | Estimasi kesiapan bersama memerlukan riwayat kegagalan dan keterlambatan. Saat riwayat belum cukup, gunakan skenario berlabel dan pemeriksaan manual. |
| Opportunity (Peluang) | Uji paralel bersama perencana dan tim mutu dapat menggunakan laporan yang ada. Ukur beban kerja mitra, penerimaan pengguna dan sisa stok per siklus sebagai indikator sosial dan keberlanjutan. |
| Threat (Ancaman) | Gangguan wilayah, antrean inspeksi, penawaran kedaluwarsa dan biaya cadangan dapat menghapus manfaat ekonomi. Uji kondisi berat, batasi akses data mitra dan wajibkan konfirmasi petugas. |

**Tabel administratif di luar penomoran isi.** Pertahankan blok pengesahan untuk ketua (nama, NIM, tanda tangan), dosen pembimbing (nama dan NIP/NIDN), serta pejabat berwenang (jabatan, nama, NIP/NIDN, kota, tanggal dan pengesahan). Blok pimpinan organisasi pada template khusus kategori sosial. Cocokkan jumlah peserta dengan pendaftaran. PDF abstrak memuat dua mahasiswa dan satu pembimbing, sehingga siapkan biodata ketua, satu anggota dan dosen. Mahasiswa mengisi nama, tempat dan tanggal lahir, NIM, prodi/fakultas, perguruan tinggi, jenjang, HP/email, organisasi atau prestasi. Untuk dosen gunakan NIP dan penelitian atau bidang kepakaran. Lengkapi lembar orisinalitas sesuai template, termasuk meterai dan tanda tangan ketua. Jaga abstrak proposal satu paragraf, maksimum 400 kata dan satu halaman, minimal empat kata kunci.

## 4. Bahan kerja angka dan uji skenario

### Apa yang dihitung

**Kondisi awal.** Prakiraan 1.000 sudah mencakup A 600 serta B 300. Sisa 100 belum dipesan. Tambah pengaman 50 untuk memperoleh target 1.050. Saldo 250 dikurangi reservasi pihak lain 50 menyisakan stok bebas 200. Maka 850 harus dipenuhi dari lot. Kekurangan aktual baru bisa dihitung setelah diketahui berapa yang siap tepat waktu. A dipenuhi utuh lebih dahulu, B boleh parsial. Bobot prioritas A dan B masing-masing 2 dan 1.

**Matriks asumsi bersama.** Setiap rencana dipilih sebelum keadaan diketahui. Kolom hasil di bawah sudah termasuk stok bebas. S1–S5 di bagian ini mengikuti urutan lima baris validasi, bukan nomor versi data di Grand Design. Semua kuantitas dalam kemasan.

| Keadaan dan kesiapan cadangan | Bobot | Utama 1 + 2 | Aktif | Lokal | Lintas |
|---|---:|---:|---:|---:|---:|
| S1 · Lancar, keduanya siap | 35% | 500 + 400 | 1.100 | 1.300 | 1.300 |
| S2 · Lancar, lintas terlambat | 15% | 500 + 400 | 1.100 | 1.300 | 1.100 |
| S3 · Sedang, keduanya siap | 30% | 400 + 300 | 900 | 1.100 | 1.100 |
| S4 · Berat, hanya lintas siap | 15% | 300 + 200 | 700 | 700 | 900 |
| S5 · Berat, keduanya terlambat | 5% | 300 + 200 | 700 | 700 | 700 |

**Pemeriksaan manual untuk penulis.**

1. Masing-masing cadangan siap pada 80% bobot skenario, rata-rata 160 kemasan tambahan. Pada gangguan berat, lintas siap pada 15 dari 20 poin bobot atau 75% secara bersyarat. Lokal 0%. Angka ini bergantung pada asumsi hubungan antarlot. Lokasi berbeda saja belum menjamin pasokan independen.
2. Pada S4 lintas, stok bebas 200 + lot 300 + 200 + cadangan 200 = 900. A dan B lengkap, tetapi target masih kurang 150. Pada S5 hanya 700 siap, A menerima 600 dan B menerima 100. Peluang kekurangan B tinggal 5%.
3. Kekurangan rata-rata terhadap target untuk lintas = 15% × 150 + 5% × 350 = 40 kemasan. Untuk B saja = 5% × 200 = 10. Rumus WUD tiap keadaan = (2 × kekurangan A + kekurangan B) ÷ (2 × 600 + 300) × 100%. Rata-ratakan menurut bobot keadaan. WUD lintas = 10 ÷ 1.500 × 100% ≈ 0,67%.
4. Biaya tambahan lintas dibanding lokal = Rp600.000. Rata-rata kekurangan B turun 30 kemasan. Rasionya Rp20.000 per kemasan kekurangan B yang dihindari. Dibanding aktif, rasionya Rp1.800.000 ÷ 30 = Rp60.000. Rasio memasukkan biaya lot penuh dan hanya menghitung manfaat pada B. Untuk menilai keuntungan, minta margin, penalti, biaya proses dan nilai sisa stok.

### Kapan keputusan berubah

**Tabel cadangan untuk penulis.** Masukkan dua contoh sebagai catatan ACMAP bila ruang terbatas. Aturan ilustratif menyaring izin, tenggat, anggaran dan peluang kedua pesanan lengkap minimal 80%. Dari opsi layak, utamakan rata-rata kekurangan target terendah, lalu WUD, keandalan dan biaya. Ambang ini terpisah dari ambang notifikasi kritis.

| Perubahan tunggal dari kasus utama | Keputusan | Alasan |
|---|---|---|
| Selasa 09.00 atau tepat 12.00 | Lintas wilayah | Waktu masih cukup dan kekurangan target terendah. |
| Belum mulai pukul 12.01 | Aktif | Sisa waktu kurang dari dua jam. Rencana aktif masih lolos syarat layanan. |
| Anggaran Rp1,5 juta | Lokal | Lintas gugur. Lokal menurunkan kekurangan target dari 115 ke 70, risiko B tetap 20%. |
| Syarat pesanan lengkap 96% | Eskalasi | Peluang terbaik 95%, selisih satu poin persentase. Tidak ada pelonggaran otomatis. |
| Semua cadangan tertahan sampai lewat tenggat | Aktif | Tambahan biaya tidak menambah kemasan siap tepat waktu. |

### Uji tambahan yang sudah dijalankan di Python

**Pertanyaan.** Apakah lot yang semula bisa menyelamatkan B masih sempat diproses jika ada pekerjaan inspeksi yang tertunda? Uji ini merekonstruksi waktu kedatangan sintetis agar kondisi dasar cocok dengan tahap 2. Kecocokan hasil dasar adalah pemeriksaan implementasi internal. Uji ini belum memvalidasi peluang kejadian, ketepatan model AI atau operasi EWINDO.

| Parameter uji antrean | Nilai dan batas interpretasi |
|---|---|
| Jam acuan | Jam 0 = tenggat kirim pesanan. Semua jam relatif pada uji ini terpisah dari pukul 12.00 dan 14.00 untuk reservasi. |
| Kedatangan sebelum inspeksi | Dua lot utama pada jam −16 dan −15. Satu cadangan pada −10 jika masuk kelas siap dasar atau −1 jika kelas terlambat. Lot aktif tanpa cadangan. Kedatangan ini asumsi baru, bukan hasil pengamatan. |
| Sumber daya | Satu petugas, urutan sesuai kedatangan, inspeksi dua jam per lot. Setelah itu empat jam proses lanjutan tanpa antrean. Semua lot diasumsikan lolos mutu tanpa susut. Beban awal adalah sisa jam kerja petugas pada jam −16. |
| Perhitungan per lot | Mulai inspeksi pada waktu paling akhir antara kedatangan dan petugas bebas. Selesai dua jam kemudian. Hitung siap empat jam setelahnya. Hanya jumlah dengan waktu siap ≤0 yang memenuhi tenggat. |
| Rancangan | Delapan tingkat beban awal 0–7 jam × lima keadaan × tiga rencana tetap = 120 kombinasi deterministik. Gunakan bobot yang sama dalam setiap perbandingan. Ini bukan 120 sampel independen. Tidak perlu p-value atau interval kepercayaan dari enumerasi ini. |
| Pembatas | Perubahan yang diuji hanya beban awal inspeksi. Tidak ada penambahan waktu antrean ke angka siap lama. Parameter tetap dipilih untuk menguji batas waktu. Nilai tujuh jam tidak dapat dijadikan ambang operasional perusahaan. |

**Hasil yang layak ditonjolkan.** Pada S4, cadangan lintas tiba di jam −10. Tanpa beban awal, cadangan siap pada −4. Dengan enam jam beban awal, lot selesai tepat pada tenggat. Dengan tujuh jam beban awal, kedua lot utama selesai diinspeksi pada −5, sehingga cadangan menunggu lima jam dan siap pada +1. Jumlah siap S4 turun dari 900 ke 700. Bila semua skenario diberi beban awal tujuh jam, peluang dua pesanan lengkap untuk lintas turun dari 95% ke 80%, peluang mencapai target dari 80% ke 50%, dan WUD naik dari 0,67% ke 2,67%. Semua opsi memberikan layanan setara. Jika kondisi ini diketahui sebelum reservasi, pilih aktif untuk menghindari biaya tambahan. Biaya yang telanjur disetujui belum tentu dapat dipulihkan.

**Rencana JaamSim untuk tahap berikutnya.** Bandingkan aktif dengan usulan terpilih menggunakan data kedatangan, status mutu, jumlah petugas dan lama proses yang sama untuk lot bersama. Mulai dari sebelum inspeksi. Reproduksi dahulu S4 pada beban 0, 6 dan 7 jam sebagai pemeriksaan. Lalu ganti asumsi dengan catatan operasi bila tersedia. Rekam waktu tunggu per lot, waktu siap, kuantitas, pesanan lengkap, WUD dan biaya pada tenggat asli. Simulasi atas permintaan tetap opsional. Gunakan durasi empiris jika tersedia dan pilih distribusi serta pengulangan hanya bila didukung data. Jangan beri label “hasil JaamSim” pada grafik Python.

### Berkas dan reproduksi

| Berkas | Cara memeriksa |
|---|---|
| [Ringkasan 24 baris](visual/kasus/ringkasan.csv) | Satu baris per beban dan rencana. Saring beban 0 untuk Tabel 3 dan 7 untuk uji pembanding. Persentase sudah berskala 0–100. |
| [Hasil 120 kombinasi](visual/kasus/hasil_skenario.csv) | Saring satu tingkat beban dan satu rencana. Jumlah bobot lima keadaan harus 100%. Untuk menghitung rata-rata, kalikan setiap nilai dengan bobot lalu bagi jumlahnya dengan 100. |
| [Jejak 320 lot](visual/kasus/log_antrean.csv) | Saring S4, lintas wilayah, lot cadangan. Bandingkan jam masuk, waktu tunggu dan jam siap untuk tiap beban. Bobot diulang per lot untuk pelacakan. Jangan menjumlahkannya pada tingkat lot. |
| [Skrip pembuat bahan](../simulation/bahan_proposal.py) | Dari direktori PMIA, jalankan `python -B simulation/bahan_proposal.py` dengan Python 3.10+ dan Matplotlib. Skrip memeriksa 11 keputusan acuan, menulis ulang tiga CSV dan tiga gambar masing-masing dalam PNG dan SVG ke `docs/visual/kasus/`. CSV memakai pemisah titik koma dan desimal koma. |

## 5. Pemetaan draf lama dan bahan yang masih perlu diminta

| Tabel lama di Be ep Ge ep | Tujuan dalam susunan baru |
|---|---|
| 1 · Manfaat pemangku kepentingan | Ringkas di §1.3. Prioritaskan dampak bagi perencana, manajemen dan tim operasional. |
| 2 · Studi terdahulu dan 5 · Alternatif | Gabung menjadi Tabel 1. |
| 3 · Entitas simulator | Tabel 2. Simpan parameter sintetis rinci di berkas kerja. |
| 4 · Tingkat risiko ACMAP | Ganti dengan kartu tindakan setelah Tabel 3. Hapus ambang notifikasi yang tidak disepakati. |
| 6 · DSRM, 7 · Jadwal dan 10 · Sumber daya | Tabel 4. Tanggal dan biaya hanya dicantumkan bila ada dasar. |
| 8 · Skenario dan 9 · Metrik | Tabel 3, Gambar 3 dan keterangan singkat metode pada bagian 4 panduan ini. Hindari penomoran lama B0/B2 untuk opsi cadangan. |
| 11 · Business Model Canvas | Simpan untuk diskusi adopsi. Di Bab III cukup jelaskan biaya, pemilik keputusan dan syarat uji. |
| 12 · SWOT, 13 · Kelayakan dan 14 · Risiko | Gabung menjadi Tabel 5 dengan konsekuensi dan mitigasi. |

**Bukti untuk Bab I.** Gunakan [laporan keberlanjutan EWINDO 2024](https://fliphtml5.com/zxokp/uwjx/2024_EWINDO_Sustainability_Report/) bersama [catatan sumber tim](.md/Bukti_Industri_SeedFlow_2026-12-19.md). Cek halaman cetak 13 dan 43 untuk hubungan prakiraan penjualan dengan kapasitas dan proses produksi, 44 untuk pemeriksaan mutu, serta 52 untuk identitas batch. Dokumentasi tersebut mendukung relevansi proses. Frekuensi kegagalan, lama antrean, kerugian dan kemampuan sistem internal masih perlu konfirmasi. Foto atau grafik NDVI hanya layak bila ada sumber, tanggal, lokasi, izin, metode dan kaitan dengan keputusan kasus.

**Daftar permintaan sebelum mengklaim hasil lapangan.**

| Penanggung jawab | Bahan yang diperlukan | Jika belum tersedia |
|---|---|---|
| Operasi dan mutu | Satu episode anonim lengkap untuk memeriksa hubungan siklus–lot–batch. Untuk estimasi peluang, perlu banyak episode bertanggal termasuk kegagalan. Minta waktu masuk, inspeksi, pelepasan dan kemas, serta saldo terikat. | Gunakan label sintetis dan tampilkan batas asumsi. |
| Perencana dan manajemen | Aturan reservasi, prioritas, izin kirim parsial, toleransi layanan, tawaran yang benar-benar tersedia serta pihak yang menyetujui. | Perlakukan seluruh aturan contoh sebagai kebijakan uji. |
| Keuangan dan komersial | Harga, biaya keterlambatan, margin per kemasan, nilai sisa, pembatalan dan biaya menjalankan sistem. | Gunakan perbandingan biaya tambahan. Hindari estimasi laba atau ROI perusahaan. |
| Tim web dan evaluator | ID episode, waktu informasi valid tersedia, waktu usulan layak pertama tampil, status tidak layak, waktu persetujuan dan waktu simulasi terpisah. Bandingkan dengan perencanaan acuan pada kasus setara. | **Latensi perencanaan masih perlu diukur.** Laporkan median, persentil ke-95, jumlah kasus dan kegagalan. Jendela 09.00–12.00 adalah waktu untuk mulai bertindak. |
| Tim penulis | Cocokkan identitas, seluruh sitasi, tautan eksternal, tanggal, pengesahan, CV dan hasil render Word/PDF. | Sisakan ruang administrasi sebelum mengunci batas halaman. |

**Pemeriksaan akhir.** Jangan memakai angka 4,2 minggu atau 0,72 detik sebagai bukti peringatan dini atau respons pengguna. [Eksperimen alokasi lama](../simulation/results/mentah.csv) memakai metode dan definisi layanan berbeda. Pisahkan hasilnya dari kasus ini. Belum ada dasar untuk menyatakan model prediksi terlatih, integrasi perusahaan aktif, atau pengurangan biaya nyata. Bila harus memangkas lagi, pertahankan hubungan lahan–lot–pesanan, keputusan ACMAP, WUD, cara mengukur latensi dan kondisi ketika cadangan gagal.
