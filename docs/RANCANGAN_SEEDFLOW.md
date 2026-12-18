# SeedFlow Intelligence | Rancangan untuk keputusan tim

19 Desember 2026 · Kandidat final untuk PMIA · [Keputusan Q1–Q27](KEPUTUSAN_SEEDFLOW.md) · [Bukti industri](.md/Bukti_Industri_SeedFlow_2026-12-19.md)

## 1. Ide dan pilihan cakupan

**Keputusan yang dijual ke planner** — Ketika estimasi satu lot turun, perlukah kita mengamankan lot cadangan sekarang agar benih siap dikirim tepat waktu? Jika waktu atau otorisasi sudah habis, pesanan mana yang masih bisa dilindungi?

SeedFlow membantu perencana pasokan memutuskan kapan harus bertindak. Sistem mengikuti lot dari rencana mitra hingga kesiapan distribusi, menghitung berapa banyak pesanan yang bisa dipenuhi, lalu menerbitkan rencana tindakan yang dapat diperiksa dan disetujui. Manusia menjalankan keputusan melalui prosedur perusahaan.

| Pilihan | Yang dibuktikan | Konsekuensi |
|---|---|---|
| Hanya memprediksi risiko | Kualitas peringatan | Tidak menunjukkan tindakan atau ACMAP yang dijanjikan di abstrak. |
| **Satu alur lengkap, direkomendasikan** | Nilai menyiapkan pasokan lebih awal dan dampaknya pada pesanan | Satu varietas, satu fasilitas, keputusan terbatas pada opsi lot dan alokasi yang diizinkan. |
| Seluruh fungsi Q1–Q27 sekaligus | Fleksibilitas lintas kebijakan, sumber data dan fasilitas | Membutuhkan pembanding dan validasi lebih banyak sebelum manfaat utama terlihat. |

**Aturan cakupan.** Fitur masuk demo jika mengubah keputusan lot, membuktikan kelayakan rencana, atau diperlukan untuk mengukur hasil. Usulan penundaan di bawah menunggu persetujuan tim. Visi Q1–Q27 tetap tersimpan.

## 2. Grand design

**Sebelum komitmen.** Baca forecast perusahaan, pesanan, stok, cadangan dan daftar penawaran lot tetap. Bandingkan kombinasi lot yang memenuhi kebutuhan dan perhatikan paparan wilayah bersama. Kapasitas, tanggal tanam dan volume penawaran berasal dari mitra. Tidak ada instruksi budidaya atau pekerjaan pelaporan baru.

**Selama produksi.** Hubungkan polygon, wilayah, siklus, pembaruan lapangan dan lot. Perbarui estimasi panen, tanggal tiba, hasil pemeriksaan serta waktu siap kirim. Setiap anomali baru langsung memicu perhitungan ulang. Planner juga dapat meminta perhitungan. Komitmen yang sudah terkunci tetap terlindungi.

**Saat pasokan terganggu.** Bandingkan mempertahankan rencana dengan mengamankan satu penawaran cadangan yang benar-benar tersedia. Periksa tenggat reservasi, kapasitas, jadwal, biaya dan persetujuan. Jika pasokan tetap kurang, hitung alokasi yang sah per pesanan dan tampilkan kekurangan. Sistem dapat mengusulkan verifikasi lapangan atau penyesuaian penerimaan. Optimalisasi rute dan jadwal mesin berada di luar demo.

**Setelah penerimaan.** Ikuti pemeriksaan, pengolahan, pelepasan mutu, pengemasan dan pengiriman sesuai urutan aktual yang disepakati. Rencana boleh mempertimbangkan pasokan masa depan secara bersyarat. Alokasi yang boleh dieksekusi hanya memakai produk sesuai spesifikasi, dilepas petugas berwenang, selesai dikemas, belum kedaluwarsa dan bebas dari blokir atau reservasi lain. Hitung batas kirim mundur dari janji terima. Sebut hasil sebagai kesiapan kirim jika bukti penerimaan pelanggan belum ada.

**Keluaran.** Adaptive Contingency and Mitigation Action Plan (ACMAP) berisi lot dan pesanan terdampak, rencana aktif dan alternatif, jumlah, biaya tambahan bila tersedia, alasan, penanggung jawab, batas tindakan, kondisi pembatalan, langkah jika gagal, status persetujuan dan versi data. Tampilkan juga keputusan mempertahankan rencana atau eskalasi ketika tidak ada opsi layak.

## 3. Satu contoh yang harus bisa dijalankan

Contoh sintetis dalam kemasan identik. Satu tenggat kirim. Forecast total 1.000 sudah mencakup 900 pesanan terkonfirmasi. Stok bebas 200 setelah reservasi lain. Cadangan akhir yang diinginkan 50. Kebutuhan tambahan dari semua lot adalah 850. Jangan mengurangi lot yang sama dua kali saat menilai skenario.

| Skenario hasil lot utama siap pada tenggat | Berat skenario ilustratif | Stok total aktif | Dengan lot cadangan 200 | Kekurangan terhadap 1.000 aktif / baru |
|---|---:|---:|---:|---:|
| 900 | 50% | 1.100 | 1.300 | 0 / 0 |
| 700 | 30% | 900 | 1.100 | 100 / 0 |
| 500 | 20% | 700 | 900 | 300 / 100 |

Asumsikan cadangan pasti siap sebelum tenggat hanya untuk contoh hitung ini. Peluang memenuhi 1.000 naik dari 50% ke 80%. Ekspektasi kekurangan terhadap forecast turun dari 90 menjadi 20 kemasan. Seluruh 900 pesanan terkonfirmasi dapat dipenuhi pada semua skenario baru jika waktu dan syaratnya identik. Pada skenario terakhir masih kurang 150 untuk mencapai target termasuk stok pengaman. Ukuran kekurangan forecast ini terpisah dari WUD pesanan aktual.

**Contoh tindakan.** Penawaran cadangan berlaku sampai Selasa 14.00, proses persetujuan dan reservasi memakan 2 jam. Planner perlu memulai paling lambat Selasa 12.00. Setelah itu keluarkan opsi tersebut bila belum ada konfirmasi perpanjangan. Jika cadangan belum pasti, modelkan kesiapan kedua lot secara bersama. Jangan menjanjikan 80% pada data nyata. Ulangi kasus dengan dua mitra terkena gangguan yang sama.

## 4. System design

Satu aplikasi web dengan basis data lokal dan proses JaamSim terpisah yang dijalankan server saat diminta. Antarmuka awal bisa berupa HTML dan JavaScript sederhana. Gunakan perhitungan inti yang sama untuk tampilan, pengujian dan ekspor bukti. Demo awal membaca satu dataset berversi. Format integrasi EWINDO tetap terbuka.

| Module | Interface yang dibutuhkan pemanggil | Tanggung jawab dan kondisi gagal |
|---|---|---|
| Data | Masukan bertanggal menjadi snapshot tervalidasi | Samakan satuan, kunci identitas dan waktu informasi diketahui. Tahan baris ganda, status ambigu dan jumlah tak konsisten. |
| Prediksi | Snapshot dan tenggat menjadi lintasan kesiapan per lot | Deteksi revisi menyimpang. Estimasi sekali per siklus lalu bagi menurut lot. Jaga jumlah dan korelasi. Sertakan sumber, versi, waktu dan keterbatasan. |
| Keputusan | Snapshot, lintasan, rencana aktif dan kebijakan menjadi rekomendasi serta ACMAP | Bandingkan pilihan sah. Jelaskan dampak per pesanan dan penyebab tidak layak. Tidak ada operasi tulis ke ERP. |
| Simulasi | Snapshot, dua rencana dan versi model menjadi hasil pembanding | Server menjalankan JaamSim terisolasi. Simpan status, versi, seed dan KPI. Jika gagal, rekomendasi tetap terlihat dengan status simulasi gagal. |
| Persetujuan | ID rencana, versi data, peran dan tindakan menjadi catatan keputusan | Planner mengajukan, manajemen menyetujui atau menolak. Cek ulang masa berlaku dan versi. Perubahan data material membatalkan kelayakan persetujuan lama. |

**Data minimum.** ID lahan, siklus, mitra, lot, varietas dan SKU. Waktu kejadian dan waktu tersedia. Estimasi bertanggal serta realisasi volume dan waktu setiap tahap. Saldo per lot, reservasi, status mutu dan kemas. Pesanan terbuka, prioritas, izin pecah dan tenggat. Penawaran cadangan dengan biaya, wilayah, status izin dan masa berlaku. Satu siklus boleh memiliki banyak lot. Tolak penggabungan lintas asal dalam demo. Gunakan data anonim atau sintetis berlabel.

**Prediksi.** Gunakan estimasi terakhir planner dan median waktu proses sebagai pembanding. Uji satu model kuantil berbasis pohon untuk hasil siklus. Gunakan pasangan galat historis waktu dan volume, durasi proses dan status QC untuk membentuk lintasan kesiapan. Satu model dapat mendukung lima target Q14. Hitung median, P10/P90 dan peluang mencapai target dari lintasan yang sama. Tiga kuantil saja tidak cukup untuk menentukan peluang sembarang kejadian. Bila histori kurang, tampilkan skenario asumsi dan tandai peluang operasional belum terkalibrasi. Pisahkan musim uji dan cegah lot dari siklus sama tersebar antara latih dan uji.

**Optimasi.** Satu mesin keputusan, satu mode hybrid aktif untuk demonstrasi awal. Kunci anggaran, kontrak, identitas, mutu, masa berlaku, ketersediaan dan aturan pengiriman. Lindungi ambang layanan yang dinyatakan wajib oleh manajemen. Untuk opsi layak, dahulukan pemenuhan, keandalan, biaya, sisa berlebih dan stabilitas sesuai Q2. Jika semua opsi gagal, laporkan selisih dan eskalasi. Jangan menurunkan ambang diam-diam. Ukur WUD pada tenggat asli. Keputusan kini harus sama pada skenario yang belum bisa dibedakan. Gunakan enumerasi untuk pilihan lot kecil dan alokasi kemasan bulat. Jangan klaim MILP sudah teruji.

**Siklus.** Perbarui data berkala, olah tiap anomali unik, simpan semua hasil. Duplikasi pengiriman peristiwa yang sama tidak menggandakan rencana. Hanya pelanggaran ambang kritis manajemen yang memicu notifikasi. Ambang ini terpisah dari pemicu optimasi. Admin mengelola konfigurasi teknis. Riwayat dapat ditinjau di web.

## 5. Cakupan implementasi PMIA

| Wajib untuk demo final | Penyederhanaan yang diusulkan |
|---|---|
| Satu varietas cabai hibrida, satu SKU, satu fasilitas, beberapa mitra, wilayah, lot dan pesanan | Tunda tambahan komoditas, gudang, kemasan dan jalur integrasi. |
| Polygon dan satu sinyal lingkungan bertanggal, laporan progres, histori, risiko wilayah bersama | Pertahankan polygon Q12. Gunakan satu fitur vegetasi prahitung bila tersedia. Tunda pemrosesan citra langsung, EVI tambahan dan fallback lokasi. |
| Pilihan lot tetap, komitmen terkunci, cadangan, alokasi dan satu ACMAP lengkap | Tunda mesin optimasi antrean, pengadaan otomatis dan pustaka semua kombinasi intervensi. |
| Mode hybrid dan parameter kebijakan manajemen | Tunda pilihan antarmuka weighted dan constraint-only Q16. Uji aturan pembanding di eksperimen. |
| Web dengan tampilan kondisi, keputusan dan hasil perbandingan. Persetujuan dan audit berjalan. | Tunda panel admin lengkap, notifikasi eksternal dan koneksi ERP. Gunakan akun peran demo dan peringatan kritis dalam web. |
| Simulasi JaamSim di server atas permintaan, rencana aktif dibandingkan dengan rekomendasi terpilih | Satu model dengan antrean pada tahap yang terbukti membatasi, durasi tahap lain sebagai jeda. Tanpa editor skenario untuk manajemen. |

**Urutan pengerjaan.** (1) Pastikan skema bisa merekonstruksi satu episode dan uji JaamSim tanpa antarmuka grafis pada server. (2) Jalankan contoh hitung lewat HTML sederhana, termasuk kasus cadangan kedaluwarsa. (3) Hubungkan model prediksi, keputusan, pengajuan dan audit. (4) Hubungkan simulasi dua rencana dan ukur hasil. (5) Ulangi dengan praktisi jika tersedia, lalu bekukan versi demo, bukti dan klaim proposal. [Catatan JaamSim](https://jaamsim.com/docs/JaamSim%20Release%20Notes%202026-01.pdf#page=59) mendokumentasikan mode headless. Integrasi server tim masih perlu diuji.

**Pengecualian tetap.** Tanpa model demand sendiri, pengaturan tanam petani, input wajib petani, penulisan ERP, penggabungan banyak asal, atau perubahan transaksi otomatis. Pilot nyata bersifat opsional. Data sintetis tidak membuktikan penghematan EWINDO.

## 6. Evaluasi terhadap praktik industri

**Kesimpulan per 19 Desember 2026.** Layak sebagai eksperimen dan demo. Kelayakan operasional masih bergantung pada apakah peringatan tiba sebelum opsi pasokan habis, apakah planner punya kewenangan menindaklanjuti, dan apakah data dapat ditelusuri. Belum ada dasar untuk mengklaim penghematan aktual atau kekosongan fitur di EWINDO.

| Bukti terverifikasi dan batasnya | Implikasi untuk SeedFlow |
|---|---|
| [EWINDO Sustainability Report 2024, hlm. 43–44 dan 52, salinan publik](https://fliphtml5.com/zxokp/uwjx/2024_EWINDO_Sustainability_Report/) menjelaskan koordinasi forecast dan kapasitas serta pemeriksaan saat penerimaan sebelum pemrosesan pabrik. [Bukti pendukung dan konteks Jember](.md/Bukti_Industri_SeedFlow_2026-12-19.md) mencakup praktik lapangan hingga 2025. | Pakai forecast perusahaan. Modelkan inspeksi masuk secara terpisah dari status akhir siap kemas atau kirim. Minta urutan proses satu varietas sebelum mengunci diagram JaamSim. |
| [Kementan, Statistik Sarana Pertanian 2021–2025, Tabel 2.2.3](https://satudata.pertanian.go.id/assets/docs/publikasi/477fa29566ff17d4488da00d955008da.pdf#page=78) mencatat 111.878,12 kg di Jawa Timur dari 126.207,42 kg benih cabai bermutu nasional hingga Oktober 2025, sekitar 88,6%. Agregat ini meliputi benih cabai secara umum. | Uji gangguan serentak antarlot sewilayah. Angka tersebut tidak menunjukkan pangsa EWINDO, tingkat korelasi, lokasi produksi hibrida tertentu, atau probabilitas gagal. Jangan menggunakannya sebagai parameter model. |
| [JDIH Kementan, Permentan 04/2026](https://jdih.pertanian.go.id/peraturan/permentan-04-2026) mencantumkan peraturan produksi, sertifikasi dan pengawasan peredaran benih hortikultura berstatus berlaku. | Simpan referensi status resmi yang relevan. Peluang lolos prediksi tidak dapat menggantikan pelepasan aktual. Konfirmasi bukti per tahap bersama QA. |
| [Praktik Monsanto yang didokumentasikan INFORMS](https://pubsonline.informs.org/do/10.1287/orms.2018.04.08/full/) mencakup optimasi dan simulasi dari lapangan ke fasilitas. [Oracle 26B](https://docs.oracle.com/en/cloud/saas/readiness/scm/26b/scp26b/26B-sc-planning-wn-t69158.htm) sudah mendukung simulasi perubahan prioritas dan pasokan. | Hindari klaim sebagai sistem pertama. Uji pembeda spesifik berupa keterkaitan revisi produksi dengan kesiapan lot, batas tindakan terakhir dan konsekuensi per pesanan. |
| [ESA Sentinel-2](https://www.esa.int/missions/about-us/directorates/earth-observation-programmes/copernicus/sentinel-2) mencantumkan resolusi hingga 10 m dan kunjungan ulang lima hari. | Uji piksel yang benar-benar berada dalam lahan serta ketersediaan citra sebelum keputusan. Bandingkan hasil model dengan dan tanpa fitur vegetasi. Citra tidak mengukur kelulusan mutu benih secara langsung. |

### Bukti dari eksperimen sebelumnya

Penghitungan ulang [rekaman sintetis](../simulation/results/mentah.csv) memakai 180 episode per metode, enam kondisi dan 30 ulangan. Rata-rata WUD turun dari 9,13% pada optimasi deterministik ke 7,86% pada SeedFlow. Rata-rata proporsi pesanan mencapai minimal 99% volume pada tenggat justru turun dari 76,00% ke 63,94%. [Implementasi lama](../simulation/seedflow_sim/allocate.py) memakai ambang 99%, sehingga hasil itu belum menunjukkan OTIF aktual. Simulator lama juga belum mengukur keputusan mengambil cadangan atau dampak antrean JaamSim.

Selisih ini menunjukkan konflik antarukuran pada data buatan. Usulan baru harus menguji apakah tambahan pasokan hulu memperbaiki layanan tanpa menyembunyikan pesanan yang gagal. Jangan gunakan angka peringatan 4,2 minggu, penjualan terselamatkan atau perbaikan operasional EWINDO sampai ada perhitungan yang dapat direproduksi.

## 7. Cara memutuskan apakah sistem lebih baik

Gunakan satu episode keputusan per tanggal observasi, satu SKU dan satu jendela kebutuhan. Kunci target, rencana awal, forecast, tenggat asli, kewenangan serta data yang sudah tersedia. Setelah simulasi atau realisasi selesai, hitung hasil untuk kedua rencana dari episode yang sama.

| Ukuran | Definisi dan sumber | Penggunaan |
|---|---|---|
| Pemenuhan target pasokan siap distribusi | Jumlah episode yang memenuhi volume target pada tenggat dibagi seluruh episode yang sudah jatuh tempo. Gunakan saldo yang memenuhi syarat, aliran kemasan dan pengiriman sah yang sudah dilakukan untuk target itu. | Hasil utama hulu. Laporkan terpisah per tingkat gangguan dan bedakan frekuensi hasil dari probabilitas prediksi. |
| Weighted unmet demand (WUD) | Jumlah kekurangan tiap pesanan pada tenggat asli dikali bobot prioritas, dibagi jumlah permintaan terkonfirmasi dikali bobot yang sama. Gunakan baris pesanan dan realisasi. Jika penyebut nol, laporkan tidak berlaku. | Hasil utama hilir. Gunakan bobot sama antarrencana dan laporkan setiap kelas pelanggan. |
| Latensi perencanaan | Median dan persentil ke-95 waktu dari informasi valid tersedia sampai rencana layak pertama tampil, memakai log peristiwa dan versi rencana. Laporkan juga kasus tanpa solusi, durasi persetujuan dan simulasi secara terpisah. | Menguji janji abstrak. Waktu komputasi saja belum mengukur waktu kerja planner. |
| Pesanan lengkap dan biaya | Proporsi pesanan yang seluruh volumenya siap dikirim pada batas kirim, serta biaya tambahan dibanding rencana aktif dari penawaran yang tervalidasi. | Tampilkan jika layanan memburuk meski WUD turun. Tanpa biaya nyata, gunakan asumsi berlabel atau nyatakan biaya belum diketahui. |

**Syarat mutlak.** Tidak ada alokasi ganda, penggunaan lot tertahan, perubahan kontrak terkunci, kiriman parsial tanpa izin atau eksekusi tanpa persetujuan. Kegagalan satu syarat menghentikan penggunaan operasional sampai diperbaiki.

**Eksperimen pembeda.** Pada kondisi normal, gangguan wilayah dan keterlambatan inspeksi, bandingkan rencana aktif dengan satu rekomendasi pada skenario dan kejutan eksternal berpasangan. Tampilkan satu contoh tetap untuk demo. Untuk penelitian, ulangi dengan seed berbeda antarulangan dan laporkan selisih berpasangan beserta interval kepercayaan. Gunakan aliran acak per lot dan tahap agar perubahan antrean tidak mengubah gangguan dasar. Jangan menghitung durasi antrean yang sama dalam prediksi dan DES dua kali. Untuk penelitian saja, uji tambahan dengan opsi cadangan dinonaktifkan agar manfaat intervensi hulu dapat dipisahkan dari realokasi.

**Kondisi yang menggugurkan klaim.** Jika opsi cadangan selalu terkunci atau laporan selalu tiba setelah batas tindakan, klaim optimasi pasokan hulu belum terbukti. Jika penambahan prediktor tidak memperbaiki keputusan pada episode uji, pertahankan pembanding yang lebih sederhana. Jika biaya atau penurunan layanan melampaui batas manajemen, laporkan trade-off dan jangan menyebut rekomendasi unggul. Target numerik mengikuti baseline dan kebijakan yang dikonfirmasi.

## 8. Bukti minimum untuk langkah berikutnya

Minta satu contoh anonim dari musim yang telah selesai, termasuk forecast versi awal, revisi bertanggal, pemetaan siklus–lot–kemasan, waktu inspeksi dan siap kirim, saldo bebas, reservasi, pesanan dan satu keputusan yang sempat tersedia. Telusuri bersama planner kapan opsi itu terbuka dan tertutup. Satu contoh cukup untuk memeriksa alur. Kalibrasi dan klaim kinerja memerlukan episode lain yang disisihkan.

Tanpa data perusahaan, demonstrasikan skenario yang disepakati menggunakan data sintetis serta tunjukkan asumsi di layar. Jika lot nyata mencampur beberapa asal, batasi uji pada lot yang bisa ditelusuri dan laporkan cakupan yang dikecualikan. Jangan menyimpulkan efektivitas seluruh jaringan.
