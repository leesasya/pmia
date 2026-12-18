# SeedFlow Intelligence — Grand Design v1.0

**PMIA 2026 · Business & Technology Innovation Challenge · Precision Farming**

19 Desember 2026 · Tim menyetujui arah produk dan cakupan MVP. Detail teknis di bawah menjadi acuan implementasi dan pengujian. Hasil operasional EWINDO masih perlu divalidasi.

**Keputusan utama** — Jika hasil satu lot diperkirakan turun, kapan perencana perlu mengamankan pasokan cadangan agar benih siap dikirim sesuai janji? Jika kesempatan itu sudah lewat, pesanan mana yang masih bisa dipenuhi?

[1. Background](#1-background) · [2. Condition](#2-condition) · [3. Idea](#3-idea) · [4. System Design](#4-system-design) · [5. System Flow End to End](#5-system-flow-end-to-end)

## 1. Background

Satu lot benih cabai hibrida diperkirakan tiba tepat waktu. Namun, hanya sebagian volumenya yang diperkirakan selesai diperiksa, diproses, dan dikemas sebelum batas kirim. Penawaran lot cadangan tutup dua hari sebelum hasil pemeriksaan keluar. Menunggu hasil akhir bisa membuat perencana kehilangan pilihan. Memesan terlalu awal bisa menambah biaya dan stok berlebih.

Kasus ilustratif ini menjelaskan mengapa keputusan pasokan perlu menghubungkan kondisi lahan dengan tenggat pelanggan. Perencana perlu mengetahui **jumlah benih yang akan siap, pesanan yang bergantung padanya, dan waktu terakhir untuk bertindak**. Setiap jawaban dapat berubah selama produksi.

SeedFlow adalah aplikasi web pendukung keputusan bagi perencana pasokan dan manajemen PT East West Seed Indonesia (EWINDO). Tujuan utamanya menjaga ketersediaan benih siap distribusi sejak pemilihan lot mitra. Jika gangguan tetap terjadi, sistem menyiapkan alokasi alternatif dan langkah pemulihan yang bisa diperiksa sebelum disetujui.

### 1.1 Batas proses dan ukuran keberhasilan

| Bagian proses | Keputusan yang didukung | Bukti keberhasilan |
|---|---|---|
| Sebelum penerimaan | Memilih penawaran lot utuh, menyebar risiko, memverifikasi gangguan, dan mengamankan cadangan sebelum tenggat | Lebih banyak kebutuhan terpenuhi tepat waktu setelah memperhitungkan proses dan mutu |
| Setelah penerimaan | Memperbarui jumlah yang layak, menjaga reservasi, dan membagi stok bebas ke pesanan yang sesuai | Kekurangan berbobot turun, pesanan lengkap terlindungi, dan rencana tersedia sebelum batas tindakan |

**Siap distribusi** berarti produk sesuai spesifikasi, telah dilepas oleh petugas berwenang, selesai dikemas, masih berlaku dan tersedia untuk komitmen terkait. Stok yang dicadangkan untuk pesanan tertentu tetap milik pesanan itu. Stok bebas hanya mencakup bagian yang boleh dialokasikan kembali. Tanpa bukti penerimaan pelanggan, hasil diukur sampai kesiapan kirim.

### 1.2 Acuan tim

[Abstrak yang sudah dikirim](.pdf/PMIA_2026%20Abstrak%20.pdf) menetapkan janji inovasi dan evaluasi. [Proposal Be ep Ge ep](.doc/Proposal_PMIA_Be%20ep%20Ge%20ep.docx) menjadi dasar prediksi dan optimasi. [Draf awal](.doc/Draf_Proposal_SeedFlow_PMIA2026.docx) menyumbang aturan kesiapan, reservasi, tenggat dan audit. Dokumen ini merangkum [keputusan Q1–Q27](KEPUTUSAN_SEEDFLOW.md) dan menetapkan cakupan MVP yang telah disederhanakan setelah [tinjauan rancangan](RANCANGAN_SEEDFLOW.md).

## 2. Condition

### 2.1 Current condition — proses yang dilaporkan EWINDO

[Laporan Keberlanjutan EWINDO 2024, hlm. 13, 43–44 dan 52, salinan publik](https://fliphtml5.com/zxokp/uwjx/2024_EWINDO_Sustainability_Report/) menjelaskan hubungan antara perencanaan, produksi mitra, pemeriksaan dan pengemasan. Diagram berikut merangkum tahapan yang dilaporkan. Urutan rinci untuk satu varietas dan fasilitas perlu dikonfirmasi.

```mermaid
flowchart TD
    A[Prakiraan penjualan dan kapasitas] --> B[Produksi mitra dan inspeksi lapangan]
    B --> C[Panen dan penyiapan benih]
    C --> D[Penerimaan dan pemeriksaan mutu]
    D --> E[Penyimpanan dan pemrosesan]
    E --> F[Pengemasan dan distribusi]
```

| Temuan | Implikasi bagi SeedFlow |
|---|---|
| Tim Seed Operation menyelaraskan kapasitas dengan prakiraan penjualan. | Gunakan prakiraan perusahaan beserta tanggal dan versinya. |
| Inspektur lapangan mendampingi produksi. [Studi lapangan Jember 2025](https://digilib.uinkhas.ac.id/49823/) juga memuat laporan tentang penyerbukan dan tonase lolos mutu. | Uji kapan laporan benar-benar sampai ke perencana. Praktik satu lokasi belum mewakili seluruh jaringan. |
| EWINDO memeriksa benih saat penerimaan dan mencantumkan nomor batch pada kemasan. | Bedakan tanggal tiba, hasil inspeksi, pelepasan mutu dan tanggal siap kirim. Verifikasi hubungan lahan dengan batch akhir. |
| [Microsoft Indonesia pada 2021](https://news.microsoft.com/id-id/2021/12/15/ewindo-supports-data-driven-agriculture-system-with-microsofts-technology/) melaporkan penggunaan analitik permintaan dan pelacakan distribusi. | Tinjau fungsi sistem yang sudah berjalan sebelum mengusulkan integrasi. Cakupan teknologi EWINDO saat ini belum terkonfirmasi. |

**Celah yang hendak diuji** adalah apakah pembaruan dari hulu dapat memperbaiki keputusan lot sebelum kesempatan intervensi berakhir. Bukti publik belum menunjukkan frekuensi keterlambatan, nilai kerugian, ketersediaan catatan historis per lot atau hak perencana untuk mengubah pengadaan. Lihat [catatan bukti industri](.md/Bukti_Industri_SeedFlow_2026-12-19.md).

### 2.2 External condition — industri, mutu dan data lingkungan

| Kondisi eksternal | Konsekuensi desain |
|---|---|
| [Kementerian Pertanian, Statistik Sarana Pertanian 2021–2025, Tabel 2.2.3](https://satudata.pertanian.go.id/assets/docs/publikasi/477fa29566ff17d4488da00d955008da.pdf#page=78) mencatat 111.878,12 dari 126.207,42 kg benih cabai bermutu nasional di Jawa Timur hingga Oktober 2025, sekitar 88,65%. | Uji gangguan serentak pada mitra sewilayah. Angka agregat ini tidak mengukur pangsa EWINDO, risiko gagal, atau konsentrasi cabai hibrida tertentu. |
| [Permentan 04/2026](https://jdih.pertanian.go.id/peraturan/permentan-04-2026) mengatur produksi, sertifikasi dan pengawasan peredaran benih hortikultura. | Gunakan status resmi perusahaan beserta sumbernya. Prediksi kelulusan tidak dapat mengesahkan pelepasan lot. |
| [ESA Sentinel-2](https://www.esa.int/missions/about-us/directorates/earth-observation-programmes/copernicus/sentinel-2) mencantumkan resolusi hingga 10 meter dan kunjungan ulang lima hari. | Periksa cakupan piksel, awan dan waktu ketersediaan observasi. Uji apakah fitur vegetasi menambah manfaat terhadap laporan lapangan. |

## 3. Idea

### 3.1 Cara kerja dan nilai bagi pengguna

SeedFlow menghitung kebutuhan produk dari prakiraan EWINDO, pesanan dan saldo yang sah. Perencana membandingkan kombinasi lot yang ditawarkan mitra. Setelah komitmen dikunci, sistem mengikuti perubahan estimasi dan mempertahankan seluruh kewajiban yang masih berlaku.

| Fungsi | Pertanyaan pengguna | Keluaran |
|---|---|---|
| Prediksi | Berapa kemasan yang berpeluang siap pada setiap tenggat? | Estimasi pusat, rentang, peluang kekurangan dan penyebab yang dapat ditelusuri |
| Optimasi | Opsi mana yang masih sah dan paling membantu? | Pilihan lot, alokasi tiap pesanan, risiko tersisa dan biaya tambahan jika tersedia |
| Kontingensi | Siapa yang perlu bertindak, kapan, dan apa penggantinya jika gagal? | *Adaptive Contingency and Mitigation Action Plan* (ACMAP) untuk ditinjau manusia |
| Simulasi | Bagaimana antrean dan kapasitas fasilitas mengubah hasil? | Perbandingan rencana aktif dengan satu rekomendasi terpilih di web |

Nilai bagi perencana diukur dari kecepatan memperoleh rencana layak dan perubahan layanan. Manajemen dapat memeriksa konsekuensi biaya dan risiko. Mitra serta petugas operasional tetap menggunakan proses yang sudah ada.

### 3.2 Analisis pesaing dan pembanding

| Pembanding | Kemampuan yang relevan | Uji pembeda SeedFlow |
|---|---|---|
| [SAP S/4HANA Backorder Processing](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/73a1a457ef816b10e10000000a441470.html) | Memeriksa ulang konfirmasi pesanan ketika ketersediaan berubah | Apakah sinyal produksi memberi waktu untuk mengamankan lot sebelum stok berubah? |
| [Oracle Backlog Management 26B](https://docs.oracle.com/en/cloud/saas/readiness/scm/26b/scp26b/26B-sc-planning-wn-t69158.htm) | Mendukung simulasi prioritas, tanggal dan sumber pasokan | Apakah memasukkan inspeksi mutu, pengemasan dan batas reservasi mengubah pilihan yang layak? |
| [Praktik optimasi industri benih di Monsanto, INFORMS](https://pubsonline.informs.org/do/10.1287/orms.2018.04.08/full/) | Menghubungkan operasi lapangan, fasilitas, simulasi dan optimasi | Berapa manfaat yang masih diperoleh dengan data terbatas, penawaran lot tetap dan satu fasilitas? |

Pembeda yang diusulkan adalah hubungan yang dapat ditelusuri dari **revisi hasil lahan hingga batas tindakan dan dampak per pesanan**. Belum ada bukti bahwa EWINDO memakai produk pembanding tersebut atau bahwa fungsi serupa belum tersedia secara internal.

### 3.3 Kelayakan dan syarat pembuktian

| Aspek | Penilaian | Bukti atau tindakan yang diperlukan |
|---|---|---|
| Teknis | Demo layak diuji dengan data sintetis | Jalankan contoh hitung bagian 5 dan uji JaamSim tanpa antarmuka grafis di server. |
| Data | Bergantung pada keterlacakan dan waktu pencatatan | Rekonstruksi satu musim anonim. Minta versi rencana, revisi, penerimaan, hasil mutu, lot kemasan dan pesanan yang dapat dihubungkan. |
| Operasional | Bergantung pada wewenang dan waktu tersisa | Konfirmasi pemilik keputusan, daftar opsi sah, tenggat, serta contoh tindakan yang benar-benar tersedia. |
| Ekonomi | Dampak finansial belum diketahui | Hitung margin dari tambahan unit yang benar-benar terselamatkan dan biaya pemulihan yang dihindari, dikurangi biaya cadangan, implementasi dan operasi. Hindari penghitungan ganda. |
| Adopsi dan kerahasiaan | Dapat diuji secara paralel tanpa transaksi | Gunakan data berizin, samarkan ID mitra, batasi akses polygon dan tampilkan alasan rekomendasi. |

Jika setiap laporan datang setelah batas tindakan atau semua lot selalu terkunci, manfaat intervensi hulu belum terbukti. Dalam kondisi itu, ukur manfaat peringatan dan realokasi hilir secara terpisah.

### 3.4 Cakupan implementasi yang disetujui

| Area | MVP kompetisi | Pengembangan setelah MVP |
|---|---|---|
| Operasi | Satu varietas cabai hibrida, satu SKU, satu fasilitas, beberapa mitra, wilayah, lot dan pesanan | Tambahan produk dan fasilitas setelah data tersedia |
| Pemantauan | Polygon, histori, progres, satu sinyal lingkungan bertanggal dan fitur vegetasi prahitung bila tersedia | Resolusi titik atau wilayah serta pemrosesan citra langsung |
| Keputusan | Pemilihan lot utuh, diversifikasi, penawaran cadangan, alokasi kemasan dan ACMAP. Satu mode hybrid | Mode berbobot dan berbasis batasan yang dapat dipilih terpisah |
| Aplikasi | Web, dataset berversi, akses tiga peran, persetujuan, audit dan peringatan kritis di aplikasi | Koneksi sumber perusahaan, administrasi lengkap dan kanal notifikasi eksternal |
| Simulasi | Satu model JaamSim di server, dua rencana per permintaan, hasil dalam web | Detail fasilitas tambahan jika pengukuran mendukung |

**Di luar cakupan** — menetapkan volume atau jadwal tanam petani, mewajibkan laporan baru dari petani, membuat model permintaan, menggabungkan lot lintas asal, menjadwalkan mesin secara optimal atau menulis transaksi ke ERP. Demo web dan hasil simulasi wajib tersedia. Pilot lapangan bergantung pada kesediaan mitra.

## 4. System Design

Satu aplikasi web mengelola data, prediksi, optimasi dan keputusan. Basis data lokal menyimpan versi masukan, hasil dan riwayat. Server menjalankan JaamSim dalam proses terpisah saat pengguna memintanya. Perencana dapat meninjau rekomendasi tanpa menunggu simulasi.

```mermaid
flowchart TD
    A[Data Integration] --> B[Predictive Intelligence]
    A --> C[Prescriptive Intelligence]
    B --> C
    C --> D[Decision Management]
    D -->|Opsional| E[Simulation Engine]
    E -->|Hasil| D
    D --> F[Persetujuan manusia]
```

| Modul | Masukan | Keluaran yang diterima modul berikutnya |
|---|---|---|
| 4.1 Data Integration | Data asal dan waktu keputusan | Salinan data tervalidasi atau daftar masalah yang harus diperbaiki |
| 4.2 Predictive Intelligence | Salinan data, riwayat dan tenggat | Estimasi kesiapan setiap lot, skenario bersama, anomali dan tingkat keterbatasan bukti |
| 4.3 Prescriptive Intelligence | Data, skenario, kebijakan dan rencana aktif | Rencana terpilih, konsekuensi per pesanan, ACMAP atau alasan tidak ada solusi |
| 4.4 Decision Management | Rekomendasi, identitas pengguna dan versi kebijakan | Pengajuan, permintaan simulasi, keputusan dan catatan audit |
| 4.5 Simulation Engine | Data keputusan yang sama, dua rencana dan versi model | Hasil perbandingan, waktu selesai dan status simulasi |

### 4.1 Data Integration

Gunakan skema internal SeedFlow. Pada MVP, baca dataset uji yang formatnya diketahui. Setelah perusahaan memberikan contoh data, petakan kolom melalui adapter sesuai sumber yang diizinkan. Simpan data asli sesuai izin, versi pemetaan, waktu kejadian dan waktu pertama informasi tersedia. *Snapshot* adalah salinan tetap berisi informasi yang dapat diketahui pada saat keputusan dibuat.

| Kelompok data | Isi minimum | Aturan integritas |
|---|---|---|
| Produk dan permintaan | Komoditas, varietas, SKU, berat kemasan, periode, versi forecast, cakupan pesanan, stok pengaman | Gunakan satuan yang sama dan tandai bagian pesanan yang sudah tercakup. |
| Mitra dan lahan | ID mitra, lahan, polygon, wilayah, siklus tanam, estimasi dan revisi bertanggal | Satu siklus pada satu lahan dapat menghasilkan beberapa lot. Setiap lot memiliki satu asal. |
| Penawaran dan komitmen | ID penawaran, lot, volume tetap, masa berlaku, biaya, waktu pengurusan, status dan izin perubahan | Satu penawaran hanya bisa diambil sekali. Komitmen terkunci tidak boleh dipilih ulang. |
| Progres dan mutu | Tahap, pengamatan lingkungan, volume, revisi panen, penerimaan, status pemeriksaan, pelepasan, kemasan dan kedaluwarsa | Pisahkan proyeksi dan realisasi. Gunakan realisasi untuk menggantikan proyeksi bagian yang telah diterima. |
| Stok dan pesanan | Saldo lot, blokir, reservasi terkait, ID pesanan, sisa permintaan, prioritas, izin parsial, janji terima dan waktu angkut | Cegah alokasi ganda. Pertahankan tenggat asli dan hubungan reservasi dengan pesanan. |
| Kebijakan dan jejak keputusan | Batas risiko, anggaran, versi model, ID rencana, pengguna, waktu, alasan dan hasil aktual | Setiap rekomendasi dan simulasi menunjuk versi data dan kebijakan yang dipakai. |

**Kebutuhan bersih.** Untuk satu SKU dan satu jendela waktu, hitung permintaan sebagai pesanan terkonfirmasi ditambah sisa forecast yang belum tercakup. Tambahkan target stok pengaman dan kurangi stok layak yang tersedia untuk kebutuhan itu. Kurangi penerimaan pasti hanya jika belum masuk saldo atau skenario lot. Batasi hasil minimum pada nol. Jika cakupan forecast ambigu, tahan perhitungan sampai definisinya jelas.

**Data bermasalah.** Pisahkan duplikasi identik dari catatan yang saling bertentangan. Konflik identitas, volume, satuan atau reservasi yang memengaruhi hasil menghalangi rekomendasi untuk cakupan terkait. Data lingkungan yang hilang ditandai beserta dampaknya. Jangan mengisi status mutu yang belum diketahui sebagai lolos.

### 4.2 Predictive Intelligence

Prediksi menjawab berapa kemasan dari setiap lot yang diperkirakan siap **pada batas kirim tertentu**. Batas kirim dihitung dari waktu terima yang dijanjikan dikurangi waktu angkut menurut kalender operasi.

1. **Deteksi perubahan.** Bandingkan revisi volume, tanggal dan progres dengan revisi historis pada fase sebanding. Mulai dari aturan deviasi yang dapat dijelaskan. Pisahkan kesalahan input dari anomali produksi. Peristiwa terkonfirmasi seperti lot ditahan tetap diproses walau detektor belum memberi sinyal.
2. **Estimasi siklus.** Uji satu model regresi kuantil berbasis pohon untuk hasil siklus lahan. Bandingkan dengan estimasi terakhir petugas. Gunakan hanya pengamatan sebelum waktu keputusan.
3. **Turunkan ke lot.** Bagi estimasi sisa hasil menurut porsi lot dan jadwal terakhir. Jumlah realisasi dan estimasi sisa harus konsisten dengan total siklus yang diperbarui. Lot dari siklus yang sama berbagi risiko hasil. Gangguan wilayah dapat memengaruhi beberapa siklus sekaligus.
4. **Bentuk lintasan kesiapan.** Gunakan pasangan galat waktu dan volume historis serta durasi proses dan status mutu untuk memperkirakan tanggal panen, kedatangan, hasil inspeksi dan kemasan siap kirim. Hitung jumlah kumulatif pada tiap tenggat. Jangan menjumlahkan kuantil tiap lot secara langsung.
5. **Laporkan ketidakpastian.** Sajikan median, P10–P90 dan peluang memenuhi target dari distribusi bersama yang sama. Validasi peluang per kejadian pada musim terpisah. Jika histori belum memadai, gunakan skenario berlabel asumsi. Tiga kuantil saja tidak menentukan peluang seluruh kejadian.

Pemantauan berjalan berkala dan saat data baru diterima. Setiap anomali unik memicu optimasi ulang. Pengiriman ulang peristiwa dengan ID sama tidak menggandakan rencana. Perencana juga dapat meminta perhitungan manual. Ambang notifikasi tidak menyaring pemicu optimasi.

### 4.3 Prescriptive Intelligence

**Keputusan yang diizinkan.** Sebelum komitmen, pilih atau lewati setiap penawaran lot utuh dari daftar yang sah. Setelah komitmen, pertahankan lot terkunci dan periksa apakah cadangan masih dapat diamankan. Untuk distribusi, tentukan jumlah kemasan bulat dari lot yang memenuhi syarat bagi tiap pesanan. Kuantitas penawaran tetap tidak berarti seluruh lot harus dikirim ke satu pelanggan.

**Batas waktu tindakan.** Hitung mundur dari waktu penutupan opsi, waktu persiapan, perjalanan dan batas proses yang berlaku. Jika tindakan harus memenuhi beberapa tenggat, gunakan waktu mulai paling awal di antara batas tersebut. Opsi yang terlambat, tidak diizinkan atau belum dapat diverifikasi tidak masuk daftar rekomendasi siap disetujui.

**Mode hybrid untuk MVP.** Periksa semua kombinasi penawaran kecil yang dapat dievaluasi dalam demo. Terapkan aturan keras terlebih dahulu, lalu bandingkan pilihan yang lolos menurut urutan berikut. Bobot prioritas pelanggan berlaku di dalam perhitungan kekurangan.

| Urutan | Tujuan | Ukuran pembanding |
|---|---|---|
| 1 | Pemenuhan | Ekspektasi kekurangan terhadap target siap distribusi, lalu kekurangan pesanan berbobot pada tenggat asli |
| 2 | Keandalan | Peluang memenuhi target dan perlindungan pesanan lengkap |
| 3 | Biaya | Biaya tambahan yang terverifikasi dibanding rencana aktif |
| 4 | Inventori | Sisa di atas target cadangan dan paparan kedaluwarsa |
| 5 | Stabilitas | Jumlah komitmen fleksibel atau alokasi yang perlu diubah |

Aturan keras mencakup izin, kompatibilitas, volume tersedia, mutu, kapasitas, reservasi, ketentuan kirim parsial, anggaran dan tingkat layanan yang diwajibkan manajemen. Saat biaya wajib tetapi tidak diketahui, tandai opsi perlu verifikasi. Keputusan hari ini harus sama untuk semua skenario yang belum dapat dibedakan. Tindakan berikutnya hanya boleh bergantung pada informasi yang sudah terungkap.

**ACMAP.** Simpan pemicu, lot, pesanan, perbandingan rencana, jumlah, biaya, batas tindakan, pemilik, prasyarat, alasan, alternatif jika gagal dan status persetujuan. Jika rencana aktif terbaik, tampilkan alasan mempertahankannya. Jika tak ada opsi memenuhi aturan wajib, tampilkan batas yang dilanggar, jumlah terdampak dan pihak yang perlu menangani. Sistem tidak melonggarkan kebijakan secara otomatis.

### 4.4 Decision Management

| Peran | Tindakan di web | Batas kewenangan |
|---|---|---|
| Perencana pasokan | Memeriksa anomali, menelusuri lot, menghitung ulang, membandingkan hasil, meminta simulasi dan mengajukan ACMAP | Tidak mengesahkan usul sendiri |
| Manajemen | Menetapkan kebijakan dan ambang kritis, meninjau opsi, menjalankan simulasi, menyetujui atau menolak | Tidak mengubah parameter simulasi atau melewati status mutu |
| Administrator | Mengelola akses, pemetaan dan konfigurasi teknis | Tidak menyetujui keputusan bisnis melalui hak admin |

**Tiga tampilan web.** Ringkasan menampilkan target dan lot berisiko. Detail keputusan memperlihatkan pilihan, alasan, pesanan terdampak, tenggat dan ACMAP. Tampilan perbandingan menampilkan hasil dua rencana, asumsi dan riwayat keputusan. Semua hasil dapat diakses sesuai peran. Hanya pelanggaran ambang kritis manajemen menghasilkan peringatan dalam aplikasi.

**Siklus keputusan.** Usulan dapat diajukan, disetujui, ditolak atau kedaluwarsa. Sebelum persetujuan, periksa versi saldo, komitmen, mutu, kebijakan dan masa berlaku opsi. Jika perubahan material membuat rekomendasi usang, blokir persetujuan dan hitung ulang. Penolakan mempertahankan rencana lama. Persetujuan dicatat terpisah dari bukti bahwa staf benar-benar melakukan reservasi atau pengiriman melalui sistem resmi. Rekonsiliasi dilakukan saat realisasi masuk.

### 4.5 Simulation Engine

Server menjalankan satu model *discrete-event simulation* (DES) JaamSim memakai snapshot terisolasi. [Dokumentasi JaamSim](https://jaamsim.com/docs/JaamSim%20Release%20Notes%202026-01.pdf#page=59) menjelaskan mode tanpa antarmuka grafis. Integrasi dengan server tim adalah bagian pengujian MVP.

| Unsur | Rancangan |
|---|---|
| Entitas dan kejadian | Lot dan pesanan. Kedatangan lot, mulai dan akhir inspeksi, pelepasan, selesai kemas serta batas kirim. |
| Kapasitas dan antrean | Modelkan satu tahap yang menghambat aliran, misalnya inspeksi penerimaan. Gunakan satu antrean dan jumlah petugas sesuai skenario. Tahap lain memakai durasi terukur atau asumsi berlabel. |
| Waktu proses | Prioritaskan catatan durasi. Uji Erlang-k2 jika sesuai data. Waktu siap yang sudah memuat antrean harus diuraikan sebelum tahap tersebut disimulasikan ulang. |
| Perbandingan | Rencana aktif dan satu rekomendasi terpilih menerima permintaan, gangguan eksternal dan kapasitas dasar yang sama. Perbedaan berasal dari tindakan dalam rencana. |
| Kendali | Server menyiapkan masukan dan membaca hasil tanpa ekspor manual. Manajemen hanya memilih rekomendasi. Peneliti mengubah asumsi pada eksperimen terpisah. |
| Hasil | Tampilkan jumlah siap, kekurangan per pesanan, waktu tunggu, utilisasi, biaya dan selisih kedua rencana. Simpan versi model, parameter, seed, waktu serta status proses. |

Demo menggunakan kejadian tetap yang dapat diputar ulang. Eksperimen probabilistik memakai replikasi berpasangan dengan seed berbeda antarulangan dan gangguan yang cocok per lot dan tahap. Satu lintasan tetap hanya menunjukkan hasil kasus tersebut. Jika proses gagal atau melewati batas waktu, tampilkan statusnya tanpa menimpa rekomendasi atau rencana aktif.

## 5. System Flow End to End

Kelima alur mengikuti urutan modul di bagian 4. Bagian 5.4 dapat langsung berakhir pada keputusan manusia. Jika diminta, bagian 5.5 mengembalikan hasil simulasi ke layar yang sama sebelum pengguna memutuskan.

**Kasus uji bersama.** Seluruh angka di bagian ini sintetis. Satu varietas, satu SKU, satu tenggat kirim. Pada Selasa pagi, petugas memperbarui estimasi hasil salah satu lahan. Dua lot utama sudah terikat. Mitra lain menawarkan satu lot cadangan yang harus dipesan utuh.

### 5.1 Data Integration — menetapkan kebutuhan

```mermaid
flowchart TD
    A[Data perusahaan dan lahan] --> B[Samakan identitas dan satuan]
    B --> C{Data konsisten?}
    C -->|Tidak| D[Tahan data dan catat masalah]
    C -->|Ya| E[Simpan snapshot dan target]
```

Forecast 1.000 kemasan sudah mencakup pesanan A sebanyak 600 dan B sebanyak 300. Sisa prakiraan tanpa pesanan adalah 100. Saldo 250 mencakup 50 yang dipesan pihak lain. Stok bebas 200. Target stok pengaman akhir 50.

**Hasil modul** — Target siap distribusi 1.050 kemasan, termasuk stok pengaman. Kebutuhan tambahan dari lot utama dan cadangan adalah **1.050 − 200 = 850 kemasan**. Snapshot S1 merekam informasi yang tersedia pada Selasa 09.00. Kedua lot utama belum masuk saldo awal.

### 5.2 Predictive Intelligence — memperbarui kesiapan

```mermaid
flowchart TD
    A[Revisi hasil dan sinyal lahan] --> B[Deteksi anomali]
    B --> C[Perbarui hasil per siklus]
    C --> D[Turunkan estimasi ke lot]
    D --> E[Hitung pasokan per tenggat]
```

Revisi Selasa 09.00 menghasilkan satu anomali baru. Sistem memperbarui estimasi hasil, kedatangan dan kesiapan setelah pemeriksaan dan pengemasan. Dua lot dari siklus yang sama tidak menerima dua kali estimasi total lahan.

| Skenario | Bobot asumsi | Lot 1 siap | Lot 2 siap | Total lot utama | Dengan stok awal 200 |
|---|---:|---:|---:|---:|---:|
| Lancar | 50% | 500 | 400 | 900 | 1.100 |
| Terganggu | 30% | 400 | 300 | 700 | 900 |
| Berat | 20% | 300 | 200 | 500 | 700 |

**Hasil modul** — Pada rencana aktif, hanya kondisi lancar memenuhi target 1.050. Risiko kekurangan terhadap target berbobot 50%. Peringatan memicu perhitungan ulang meskipun manajemen belum menerima notifikasi apa pun.

### 5.3 Prescriptive Intelligence — memilih tindakan

```mermaid
flowchart TD
    A[Rencana aktif dan opsi cadangan] --> B[Periksa izin dan tenggat]
    B --> C[Hitung alokasi per skenario]
    C --> D{Ada rencana layak?}
    D -->|Ya| E[Susun ACMAP atau pertahankan rencana]
    D -->|Tidak| F[Eskalasi dan jelaskan kekurangan]
```

Untuk menguji hitungan, anggap lot cadangan 200 kemasan pasti siap pada tenggat jika dipesan tepat waktu, sesuai spesifikasi, diizinkan dan masuk anggaran. Pada penggunaan nyata, masukkan ketidakpastian cadangan bersama lot utama. Pesanan A berbobot 2 dan B berbobot 1. A dilayani dahulu dan B mengizinkan pengiriman parsial.

| Hasil per skenario | Aktif | Dengan cadangan | Kekurangan pesanan aktif | Kekurangan pesanan baru |
|---|---:|---:|---|---|
| Lancar | 1.100 | 1.300 | Tidak ada | Tidak ada |
| Terganggu | 900 | 1.100 | Tidak ada | Tidak ada |
| Berat | 700 | 900 | B kurang 200 | Tidak ada |

| Ukuran yang dibandingkan | Aktif | Dengan cadangan |
|---|---:|---:|
| Peluang mencapai target 1.050 termasuk stok pengaman | 50% | 80% |
| Peluang memenuhi kedua pesanan terkonfirmasi (900 kemasan) | 80% | 100% |
| Ekspektasi kekurangan terhadap forecast 1.000 | 90 | 20 |
| Ekspektasi kekurangan terhadap target 1.050 | 115 | 30 |
| Ekspektasi kekurangan pesanan berbobot (WUD) | 2,67% | 0% |

Pada rencana aktif, kekurangan terhadap forecast adalah 100 pada kondisi terganggu dan 300 pada kondisi berat. Rata-rata tertimbangnya 0,30 × 100 + 0,20 × 300 = 90. Kekurangan pesanan hanya terjadi saat kondisi berat. WUD ekspektasian adalah 0,20 × 200 ÷ (2 × 600 + 1 × 300) = 2,67%. Cadangan melindungi seluruh pesanan, tetapi masih menyisakan kekurangan 150 terhadap target termasuk stok pengaman pada kondisi berat.

**Hasil modul** — Usulkan lot cadangan jika seluruh syarat wajib terpenuhi. Jika manajemen mensyaratkan peluang minimum di atas 80% untuk target 1.050, kedua rencana gagal memenuhi syarat. Laporkan kekurangan dan eskalasi.

### 5.4 Decision Management — meninjau, menyetujui dan mencatat

```mermaid
flowchart TD
    A[Perencana meninjau ACMAP] --> B[Ajukan rencana]
    B --> C{Masih berlaku?}
    C -->|Tidak| D[Hitung ulang]
    C -->|Ya| E{Manajemen setuju?}
    E -->|Tidak| F[Catat alasan dan pertahankan rencana]
    E -->|Ya| G[Catat persetujuan dan tunggu realisasi]
```

Contoh ACMAP yang muncul di web untuk snapshot S1 jika kebijakan mengizinkan opsi cadangan.

| Isi | Keputusan yang dapat ditinjau |
|---|---|
| Pemicu dan dampak | Revisi hasil pukul 09.00. Pesanan B berisiko kurang 200 kemasan pada kondisi berat. |
| Usulan dan biaya | Amankan satu lot cadangan utuh 200 kemasan. Tampilkan harga penawaran dan sisa anggaran. Angka biaya tidak diasumsikan dalam contoh ini. |
| Waktu terakhir | Penawaran ditutup Selasa 14.00. Persetujuan dan reservasi memerlukan dua jam. Mulai paling lambat 12.00 waktu fasilitas. |
| Penanggung jawab | Perencana mengajukan, manajemen menyetujui, petugas berwenang mengonfirmasi reservasi dalam sistem resmi. |
| Jika gagal | Jika proses belum dimulai setelah pukul 12.00, tarik opsi tanpa perpanjangan. Pertahankan reservasi lain, hitung ulang alokasi dan eskalasikan kekurangan B sesuai kebijakan. |
| Penutupan | Catat siapa yang memutuskan, waktu, alasan, versi, bukti reservasi serta volume dan waktu aktual. Bandingkan dengan prediksi. |

**Hasil modul** — Usulan tetap dapat ditinjau tanpa simulasi. Pengguna menerima peringatan hanya jika ambang kritis yang ditetapkan manajemen dilanggar. Persetujuan tidak menambah saldo gudang. Ketika data baru masuk, siklus berulang dari 5.1.

### 5.5 Simulation Engine — menguji dua rencana atas permintaan

```mermaid
flowchart TD
    A[Pilih rekomendasi di web] --> B[Kunci snapshot dan dua rencana]
    B --> C[Server menjalankan JaamSim]
    C --> D{Proses berhasil?}
    D -->|Ya| E[Tampilkan selisih KPI]
    D -->|Tidak| F[Tampilkan status gagal]
    E --> G[Kembali ke keputusan]
    F --> G
```

Perencana atau manajemen dapat memilih **Jalankan simulasi** sebelum memutuskan. Server memutar ulang S1 untuk rencana aktif dan rekomendasi. Misalnya, kedua rencana menghadapi keterlambatan inspeksi yang sama. Lot tambahan mungkin membuat antrean lebih panjang. Jika 200 kemasan tambahan terlambat selesai, asumsi kesiapan pada 5.3 perlu ditinjau sebelum menyetujui cadangan.

**Hasil modul** — Web menampilkan selisih KPI, kondisi uji, waktu simulasi dan versi rencana. Tabel 5.3 adalah contoh perhitungan skenario, terpisah dari hasil JaamSim yang baru tersedia setelah model dijalankan. Hasil untuk versi lama tetap dapat dibaca dengan penanda kedaluwarsa.

### 5.6 Evaluasi akhir dan kriteria penerimaan

| Ukuran | Cara mengukur dan membaca hasil |
|---|---|
| Pemenuhan target siap distribusi | Bagi jumlah episode yang mencapai target pada tenggat dengan total episode jatuh tempo. Hitung stok layak dan pengiriman sah untuk target yang sama tepat satu kali. Laporkan stok pengaman secara terpisah. |
| *Weighted unmet demand* (WUD) | Jumlah kekurangan pada tenggat asli dikali bobot tiap pesanan, dibagi jumlah permintaan terkonfirmasi berbobot. Jika penyebut nol, tandai tidak berlaku. Tampilkan hasil per prioritas. |
| Latensi perencanaan | Ukur median dan persentil ke-95 sejak informasi valid tersedia sampai rencana layak pertama tampil. Laporkan kasus tanpa solusi, waktu persetujuan dan simulasi secara terpisah. |
| Waktu tersisa untuk bertindak | Waktu mulai paling lambat dikurangi waktu peringatan pertama yang dapat digunakan. Nilai negatif berarti peringatan terlambat. Laporkan pula kejadian yang tidak terdeteksi. |
| Perlindungan layanan dan biaya | Periksa proporsi pesanan 100% siap pada batas kirim, biaya tambahan, sisa stok dan pelanggaran aturan. Ukur OTIF pelanggan hanya dengan bukti penerimaan aktual. |

**Mengapa ukuran layanan perlu dipisahkan.** Dalam [hasil sintetis terdahulu](../simulation/results/mentah.csv), 180 episode per metode menghasilkan rata-rata WUD 9,13% untuk optimasi deterministik dan 7,86% untuk SeedFlow. Namun, proporsi pesanan mencapai minimal 99% pada tenggat turun dari 76,00% menjadi 63,94%. [Kode lama](../simulation/seedflow_sim/allocate.py) menggunakan ambang 99%. Hasil ini menjadi alasan menguji pesanan lengkap secara eksplisit. Hasil tersebut belum memvalidasi pilihan lot cadangan, JaamSim atau dampak di EWINDO.

**Uji penerimaan sebelum demonstrasi**

- [ ] Reproduksi tabel 5.3 dari satu dataset berversi. Pastikan forecast, reservasi, hasil siklus dan penerimaan parsial tidak dihitung dua kali.
- [ ] Uji kondisi normal, gangguan sewilayah, inspeksi tertunda, cadangan kedaluwarsa dan kasus tanpa solusi. Bandingkan pula hasil dengan opsi cadangan dinonaktifkan untuk memisahkan manfaat hulu dari realokasi.
- [ ] Pastikan tiap anomali unik memicu satu perhitungan ulang. Uji kondisi nonkritis dan kritis dengan kebijakan yang sama untuk memastikan hanya notifikasi yang berubah.
- [ ] Tolak penggunaan lot tertahan, pelanggaran komitmen, persetujuan data usang dan pengiriman parsial tanpa izin. Tidak boleh ada pelanggaran aturan wajib.
- [ ] Jalankan dua rencana melalui web dengan masukan setara. Verifikasi hasil dapat diulang serta kegagalan simulasi tidak mengubah rencana aktif.
- [ ] Saat histori tersedia, pisahkan musim dan siklus latih dari periode uji. Bandingkan dengan estimasi petugas, periksa cakupan P10–P90 dan kalibrasi peluang. Laporkan selisih KPI berpasangan beserta ketidakpastiannya.

**Batas klaim.** Demo membuktikan mekanisme jika kasus uji berhasil. Bukti manfaat industri memerlukan episode operasional yang representatif, tindakan yang benar-benar tersedia dan pembanding praktik setempat. Satu musim anonim cukup untuk memeriksa alur awal, belum cukup untuk menyimpulkan manfaat seluruh jaringan.
