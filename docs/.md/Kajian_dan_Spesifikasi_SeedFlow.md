# SeedFlow Intelligence untuk PMIA 2026

Kajian tim dan spesifikasi rancangan per 15 Desember 2026

Acuan utama ialah [abstrak terkirim](<PMIA_2026 Abstrak .pdf>), [template proposal](<Template_Proposal_PMIA_2026 (1).docx>) dan [pedoman](<GUIDELINES PMIA 2026.pdf>) hlm. 2, 5, 7–8. [Arsip Oktober](README.md) merekam asumsi dan kritik terdahulu. [Draf Word](Draf_Proposal_SeedFlow_PMIA2026.docx) mengembangkan ide untuk tahap proposal. [Kode](Simulasi_SeedFlow.py) dan [hasil](Hasil_Simulasi_SeedFlow.json) memungkinkan tim mengulang contoh. Seluruh angka uji berasal dari data buatan.

## Keputusan yang perlu didemonstrasikan

Seorang perencana harus memilih berapa kemasan benih yang dapat dikirim hari ini untuk pesanan B ketika pesanan A yang lebih penting jatuh tempo kemudian. Lot pengganti mungkin baru tersedia setelah batas kirim A. Jika seluruh stok ditahan, B kehilangan kesempatan menerima barang. Jika seluruh stok bebas dikirim, A menanggung risiko. SeedFlow menghitung konsekuensi kedua pilihan dan semua pembagian yang diizinkan. Perencana melihat tindakan yang masih mungkin, kapan harus mengambil keputusan, dan konsekuensi bagi setiap pesanan.

**Rekomendasi konsep.** Pertahankan Precision Farming sesuai pengajuan. Nilai analitik produksi diuji melalui perubahan estimasi per lot, seberapa dini peringatan muncul, dan perubahan keputusan yang ditimbulkannya. Batasi uji awal pada satu produk benih hibrida, satu gudang, beberapa lot dan baris pesanan. Pengguna utama adalah perencana pasokan. QA memutuskan kelayakan mutu. Petugas inventori mengonfirmasi stok dan reservasi, tim komersial memeriksa kelonggaran komitmen, dan pejabat yang berwenang menyetujui tindakan. Peran ini usulan untuk divalidasi.

## Telaah abstrak yang telah dikirim

| Bagian | Pembacaan kritis | Konsekuensi bagi proposal |
|---|---|---|
| Judul, kategori, topik | Judul final memakai “Optimasi Pasokan dan Perencanaan Kontingensi Adaptif”. Pengguna dan perbandingan dengan alokasi statis sudah eksplisit. Dua kekurangan draf Oktober itu telah ditangani. | Gunakan persis judul final. Tunjukkan hubungan data produksi dan keputusan hilir. |
| Skala hulu dan hilir | [Paparan Glenn Pardede, hlm. 2](https://sdgshub.ui.ac.id/wp-content/uploads/sites/62/2025/11/GLENN-PARDEDE-EAST-WEST-SEED.pdf) menyebut 17.000 petani produksi dan lebih dari 7 juta pengguna produk. [Profil EWINDO 2025, hlm. 3](https://www.panahmerah.id/uploads/COMPRO%202025_c1-2025-09-19-103359.pdf) mencantumkan sekitar 29.000 mitra produksi dan lebih dari 7 juta interaksi dalam 35 tahun. [Rilis 14 Mei 2025](https://beta.panahmerah.id/id/news-detail/ewindo-rayakan-35-tahun-perjalanan-sebagai-sahabat-petani-yang-paling-baik) memakai 17.000 mitra dan membedakan 2,2 juta petani yang dibantu dari sekitar 7 juta petani hortikultura nasional. | Definisi berbeda. Cantumkan sumber dan periode untuk setiap angka. Jangan mengasumsikan 7 juta pelanggan aktif, pesanan, atau penerima manfaat langsung. Gunakan satuan lot dan baris pesanan untuk analisis. |
| Keterputusan informasi | Masalah masuk akal. Frekuensi, biaya, jeda informasi dan perangkat yang digunakan EWINDO belum dibuktikan. | Rekonstruksi satu gangguan anonim. Bandingkan waktu informasi pertama, waktu diketahui perencana, waktu keputusan dan batas kirim. Jika selisihnya nol, alasan intervensi dini melemah. |
| Anomali dan prediksi | Penyimpangan dari target dapat terjadi dalam rentang normal. Istilah “volume riil” berisiko dibaca sebagai kepastian. | Prediksi jumlah siap kirim berikut distribusi waktu kesiapan. Tanggal janji berasal dari pesanan. Hitung cutoff dari kalender dan perjalanan. Biarkan gangguan terkonfirmasi melewati jalur peristiwa. |
| Evaluasi kelayakan otomatis | Otomatisasi menyangkut perhitungan. Izin mengubah transaksi belum dibuktikan. | Keluaran berupa saran. Bekukan ulang jika versi data berubah. Reservasi aktif tetap dihormati. |
| Keunggulan dan bukti | Pembanding statis dapat terlalu lemah. Abstrak menyebut simulasi tanpa hasil numerik. | Uji prioritas dan tenggat terdekat, lalu kebijakan internal jika tersedia. Pisahkan bukti optimasi skala kecil, mutu model, dan waktu respons manusia. |
| Peluang implementasi | Ketersediaan riwayat yang dapat dipakai melatih model masih asumsi. | Minta contoh struktur rekaman tanpa identitas. Jika data historis hanya berisi hasil akhir, mulai dari simulasi dan pencatatan prospektif. |

Dari sisi operasional, keputusan paling penting ialah siapa menanggung kekurangan dan apakah pemindahannya diizinkan. Dari sisi rekayasa, pertanyaan penentu ialah apakah suatu tindakan bisa diambil berdasarkan data yang saat itu tersedia. Bagi pembaca awam, contoh dua pesanan menunjukkan mengapa stok yang sama dapat memberi hasil layanan berbeda. Abstrak asli tetap utuh. Abstrak di draf proposal merupakan uraian tahap berikutnya dalam satu paragraf sesuai template.

## Penelitian, produk, dan implementasi sejenis

Penelusuran terarah dilakukan 15 Desember 2026 melalui halaman penerbit, situs perusahaan dan dokumentasi produk. Frasa pencarian mencakup “managing the seed-corn supply chain”, “seed production planning uncertainty”, “order allocation delay risks”, “multi-period demand fulfillment”, “anomaly detection contextual”, “vegetable seed supply planner o9”, “backorder processing” dan “backlog management”. Kriteria pemilihan ialah kesamaan keputusan, data atau kendala. Sebagian kajian dibaca pada tingkat abstrak penerbit. Penelusuran terbatas ini tidak menetapkan prioritas penemuan global.

| Sumber dan kekuatan bukti | Persamaan | Batas transfer dan implikasi |
|---|---|---|
| [Jones et al., 2003, Interfaces](https://doi.org/10.1287/inte.33.1.80.12718), studi implementasi Syngenta | Keputusan benih jagung hibrida diperbarui setelah informasi produksi berkembang. | Kesempatan produksi musim kedua berbeda dari alokasi kemasan per pesanan. Ambil prinsip keputusan bertahap. |
| [Chandola et al., 2009, ACM Computing Surveys](https://doi.org/10.1145/1541880.1541882), tinjauan | Definisi anomali bergantung konteks. | Tidak memberi ambang untuk benih. Uji per fase dan waktu menuju kesiapan. |
| [Bertsimas dan Kallus, Management Science 66(3)](https://doi.org/10.1287/mnsc.2018.3253), metode dan aplikasi inventori | Menghubungkan prediksi bersyarat dengan kualitas keputusan. | Tujuan dan data industri berbeda. Uji manfaat melalui keputusan, bukan hanya galat ramalan. |
| [Deterministic allocation models, 2019](https://doi.org/10.1016/j.cor.2018.09.002), model dan simulasi | Alokasi pasokan langka lintas periode dan segmen pelanggan, dibandingkan aturan perencanaan. | Kompleksitas hierarki pelanggan belum dibutuhkan. Variasikan horizon dan kelangkaan. |
| [Shidpour et al., 2025](https://doi.org/10.1016/j.sca.2025.100172), model dan contoh numerik | Probabilitas keterlambatan dipakai dalam optimasi alokasi. | Memilih pemasok dan membagi pembelian. SeedFlow menilai pesanan keluar dengan syarat pelepasan lot. |
| [Jarugumilli, 2018, Monsanto](https://doi.org/10.1287/orms.2018.04.08), laporan praktisi | Prediksi hasil, optimasi dan simulasi dalam operasi benih. | Deskripsi perusahaan. Tidak menetapkan efek pada waktu respons perencana di Indonesia. |
| [Enza Zaden, Operational Supply Planner JR105569](https://enzazaden.wd103.myworkdayjobs.com/Enza-Careers/job/Enkhuizen-The-Netherlands/Operational-Supply-Planner_JR105569-1), uraian pekerjaan | Perencana benih sayuran memakai o9 untuk mengidentifikasi risiko pasokan dan mutu serta mengoordinasikan tindakan. | Bukti praktik peran, tanpa studi dampak atau jaminan kesamaan arsitektur. |
| [SAP aATP Backorder Processing](https://help.sap.com/docs/PRODUCT_ID/f132c385e0234fe68ae9ff35b2da178c/6b8eb017a1d1431abde00056a249f72b.html), dokumentasi | Seleksi, pengurutan, penetapan ulang pasokan, stok per batch dan penerimaan mendatang. | Uji tumpang tindih sebelum membangun konektor. |
| [Oracle Backlog Management 26B](https://docs.oracle.com/en/cloud/saas/readiness/scm/26b/scp26b/26B-sc-planning-wn-t69158.htm), dokumentasi | Simulasi prioritas, tanggal, sumber dan pelepasan jadwal. | Kemampuan simulasi sudah tersedia secara komersial. Belum ada bukti EWINDO menggunakan produk tersebut. |

**Klaim yang dapat diuji.** Pada lot dengan ketidakpastian tanggal dan jumlah lolos mutu, apakah pembaruan prediksi sebelum batas kirim dapat memperbaiki alokasi dan mempercepat penyusunan rencana yang dapat disetujui? Pembeda yang diusulkan ada pada jejak dari sinyal lot, status mutu, batas waktu tindakan hingga konsekuensi per pelanggan. Jika sistem yang tersedia telah memberi informasi yang sama pada waktu yang sama, manfaat tambahan SeedFlow harus dibuktikan ulang.

## Kontrak data dan tanggung jawab

Satu baris pesanan dapat diisi dari beberapa lot jika kebijakan membolehkan. Satu lot dapat melayani beberapa baris. Gunakan kunci unik dan satuan kemasan siap jual. Nama kolom berikut rancangan pertukaran data. Untuk demo, berkas lokal berisi data buatan cukup. Riwayat pelatihan dan hasil aktual dipisahkan dari masukan keputusan.

| Rekaman dan pemilik usulan | Kolom minimum dan makna | Validasi dan respons |
|---|---|---|
| Produk dan lokasi, inventori | sku_id, warehouse_id, pack_unit, conversion_version, timezone | Satu produk dan satu sumber. Tolak konversi berat ke kemasan tanpa faktor sah. |
| Perkembangan lot, produksi | lot_id, sku_id, stage, season, source_id tersamar, planned_qty, forecast_qty, eta_receipt, observed_at, known_at, version | Simpan setiap revisi. Jumlah tidak negatif. Data konteks kurang berarti skor anomali tidak tersedia. |
| Penerimaan, gudang | receipt_id, lot_id, received_at, received_qty, posted_at, status | Hubungkan penerimaan parsial dengan lot. Hanya sisa yang belum diterima boleh muncul sebagai incoming. Hindari duplikasi receipt_id. |
| Mutu dan kesiapan, QA dan pengemasan | lot_id, qa_status, released_qty, released_at, packed_qty, ready_at, retest_at, expiry_at | Hanya jumlah lolos yang siap dijual masuk tindakan saat ini. Status hold, reject, kedaluwarsa atau tidak diketahui menghalangi penggunaan lot terkait. |
| Saldo dan hak alokasi, inventori | snapshot_id, lot_id, on_hand, blocked_qty, reservation_id, order_line_id, reserved_qty, lock_status, valid_until, source_version | Rekonsiliasi himpunan stok yang tumpang tindih. Pembatalan reservasi butuh bukti. Konflik saldo memblokir rekomendasi. |
| Komitmen, komersial | order_line_id, sku_id, remaining_qty, due_at, priority_weight, minimum_qty, split_allowed, reschedule_allowed, fixed_qty, customer_token | Tenggat asli tetap tersimpan. Larang bobot buatan pada operasi nyata. Perubahan jadwal memerlukan bukti persetujuan. |
| Pengiriman, logistik | line_id, cutoff_calendar, transit_time, pick_pack_time, ship_window, reported_eta, verified_at | Mundurkan tenggat penerimaan pelanggan menurut waktu perjalanan dan kalender. Jangan menghitung pengemasan dua kali. |
| Gangguan, petugas sumber | event_id, entity_id, type, occurred_at, known_at, evidence_status, supersedes | Event terverifikasi memicu hitung ulang. Laporan salah dicabut melalui versi baru. Perubahan ETA tidak mengurangi stok. |
| Hasil dan audit, perencana | plan_id, snapshot_id, rule_version, model_version, approved_by, decision_at, reason, delivered_at, delivered_qty | Pisahkan usulan, persetujuan dan realisasi. Masking identitas, akses sesuai peran, dan penyimpanan sesuai izin pemilik. |

**Aturan waktu.** Pada waktu t hanya gunakan versi dengan known_at ≤ t. Rekaman kejadian kemarin yang baru diterima besok tidak boleh muncul pada simulasi hari ini. Susun ulang setiap keputusan dari snapshot asli. Sinkronisasi dilakukan pada revisi material dan sebelum persetujuan. Batas usia data harus disepakati pemilik proses. Jangan menerbitkan tindakan bila saldo, QA atau reservasi kritis tidak dapat diperiksa.

## Mekanisme prediktif dan preskriptif

1. **Rekonsiliasi.** Tentukan stok lolos dan siap per lot pada t. Kurangi unit yang diblokir dan terikat tepat sekali melalui identitas unit atau saldo bersih yang telah direkonsiliasi. Keluarkan kebutuhan yang sudah dijamin dari permintaan bebas. Jangan mengurangi reservasi dua kali jika sistem telah memberikan saldo bersih. Rencana dasar tetap mencantumkan komitmen tetap.
2. **Deteksi kontekstual.** Bandingkan perubahan estimasi kuantitas dan pergeseran ETA terhadap revisi historis pada fase, musim dan jarak ke tenggat sebanding. Kandidat awal ialah median dan simpangan absolut median atau MAD. Skor robust = 0,6745 × (residu − median) / MAD. Tetapkan ambang dari jatah alarm validasi. Bila MAD nol atau sampel tidak memadai, tandai skor tidak tersedia. Periksa kesalahan entri sebelum menganggap sinyal sah. Tidak perlu alarm untuk memproses kekurangan yang telah diketahui.
3. **Prediksi.** Target per lot ialah jumlah kumulatif siap jual pada setiap cutoff, termasuk nol jika belum lolos, serta tanggal pertama siap. Bandingkan estimasi terakhir dan median historis dengan regresi kuantil berbasis pohon atau model peluang siap per cutoff. Fitur berupa fase, sisa hari, tren revisi, pola keterlambatan, status penerimaan dan QA saat itu. Hindari fitur hasil akhir. Lot yang masih terbuka saat akhir observasi belum tentu gagal. Tunggu kematangan label atau gunakan analisis waktu tersensor.
4. **Skenario bersama.** Ambil kembali lintasan kesalahan historis berpasangan untuk waktu dan jumlah. Bila beberapa lot berbagi gangguan, sampelkan per episode atau kelompok sumber. Pertahankan korelasi dan konsistensi jumlah kumulatif. Jangan mengalikan peluang marginal tanpa asumsi independensi yang teruji. Tanpa data, gunakan skenario stres tanpa peluang atau bobot hipotetis yang diberi label.
5. **Dampak.** Hubungkan lot ke produk, lokasi dan baris pesanan yang kompatibel. Hitung waktu terakhir mulai tindakan dari batas kirim dikurangi durasi pemeriksaan, persetujuan dan persiapan yang belum dihitung. Tampilkan titik waktu paling awal rencana dasar melanggar janji. Stok akhir cukup tetap dapat menyisakan keterlambatan sebelumnya.
6. **Optimasi.** Untuk setiap cabang s, lot l, pesanan i dan waktu t, x(l,i,t,s) adalah kemasan integer dikirim. Jumlah kumulatif kirim lot tidak boleh melebihi stok bebas pembuka ditambah penerimaan baru yang sudah siap pada cabang tersebut. Setiap kemasan dipakai sekali. Kunci alokasi tetap, patuhi larangan pecah, tanggal, minimum layanan wajib dan masa berlaku. Kekurangan u(i,s) = sisa permintaan awal − pemenuhan tepat waktu. Unit terlambat tidak memperbaiki metrik tenggat asli. Keputusan sebelum cabang teramati sama pada semua cabang yang belum dapat dibedakan. Hanya tindakan sekarang yang boleh diajukan, sisanya kontingensi.
7. **Urutan tujuan.** Minimalkan jumlah p(s) × w(i) × u(i,s) atas semua cabang dan pesanan. Di antara yang setara, minimalkan biaya tambahan yang diketahui lalu perubahan dari rencana aktif. Tanpa biaya sah, lewati tujuan biaya. Tanpa peluang sah, sajikan perbandingan per skenario dan kerugian terburuk. Contoh Python memakai satu keputusan integer dan pemecah seri perubahan terkecil. Formulasi banyak keputusan dapat memakai pemrograman linear bilangan bulat campuran.
8. **Peninjauan.** Jika tidak ada risiko material, pantau. Bila masih ada waktu, siapkan pilihan. Saat jendela keputusan mendekat, cek ulang versi. Jika semua batas keras mustahil dipenuhi, eskalasi ke pengambil keputusan. Kekurangan residual tetap diizinkan bila target layanan bersifat lunak. Bedakan kegagalan data, batas waktu perhitungan dan ketidaklayakan. Catat rencana yang ditolak beserta alasannya. Eksekusi dilakukan staf di sistem resmi.

## Peluang, pilihan dan konsekuensi

Untuk kebijakan π yang tetap pada informasi yang sama, peluang pesanan i kurang pada tenggat adalah jumlah bobot cabang dengan u(i,s)>0. Risiko setidaknya satu pesanan kurang menjumlahkan bobot cabang yang memiliki kekurangan pada pesanan mana pun. Ekspektasi unit kurang memakai jumlah unit, sedangkan skor berbobot memasukkan prioritas. Peluang kedatangan tepat waktu dapat berbeda dari peluang siap jual dan peluang pesanan terpenuhi. Skor anomali, nilai objektif, peluang persetujuan manusia, dan peluang keberhasilan komersial tidak dapat dipertukarkan.

### Simulasi dua lot dan dua tenggat

Hari 0 pukul 09.00, lot L1 berisi 100 kemasan siap. Sebanyak 20 sudah terikat pesanan di luar kasus. Dari 80 bebas, x dapat dikirim ke B sebelum pukul 12.00 hari ini. B membutuhkan 60, bobot 2. A membutuhkan 80, bobot 3, dengan batas kirim hari kedua pukul 12.00. Kedua pesanan boleh dipecah. L2 baru dapat tersedia setelah cutoff B. Misalkan ada tiga kemungkinan jumlah L2 yang siap saat cutoff A. Semua jam, bobot dan aturan ini asumsi simulasi. Tidak ada data EWINDO yang digunakan.

| Jumlah L2 | Bobot dasar | Jika x = 0, kurang A/B | Jika x = 40, kurang A/B | Jika x = 60, kurang A/B |
|---|---:|---:|---:|---:|
| 80 | 60% | 0 / 60 | 0 / 20 | 0 / 0 |
| 40 | 25% | 0 / 60 | 0 / 20 | 20 / 0 |
| 0 | 15% | 0 / 60 | 40 / 20 | 60 / 0 |

| Keputusan hari ini | Ekspektasi unit kurang | Skor berbobot | P(A kurang) | P(B kurang) | P(keduanya penuh) | Skor terburuk |
|---|---:|---:|---:|---:|---:|---:|
| Tahan 80, kirim 0 | 60 | 120 | 0% | 100% | 0% | 120 |
| Tahan 40, kirim 40 | 26 | 58 | 15% | 100% | 0% | 160 |
| Tahan 20, kirim 60 | 14 | 42 | 40% | 0% | 60% | 180 |

Dengan x=60, kekurangan berbobot harapan = 0,60 × 0 + 0,25 × 60 + 0,15 × 180 = 42. Jika A harus dijamin penuh dari stok saat ini, hanya x=0 yang sah. Jika 40 wajib ditahan, x maksimal 40. Perlindungan minimum adalah keputusan pemilik proses. Pada skenario dasar, pengurangan skor ekspektasi disertai kenaikan kerugian terburuk. Jika L2 ternyata nol setelah 60 sudah dikirim, A hanya menerima 20. Sistem tidak dapat menarik kembali kiriman atau menciptakan 60 kemasan. Laporkan kekurangan dan minta keputusan komersial.

### Hasil yang dijalankan dan uji sensitivitas

Jalankan `python Simulasi_SeedFlow.py` dari folder PMIA. Program mengevaluasi semua x yang sah sebelum mengetahui q. Skor lebih kecil lebih baik. Prioritas tetap menyisihkan stok bagi A dahulu. Tenggat terdekat melayani B semaksimal mungkin. Keduanya menerima input identik. Semua nilai di bawah adalah ekspektasi tepat untuk bobot buatan yang diberikan, tanpa sampel acak.

| Kasus, bobot untuk 80/40/0 | Prioritas | Tenggat | Optimasi | x optimum |
|---|---:|---:|---:|---:|
| Dasar 60/25/15 | 120 | 42 | 42 | 60 |
| Menengah 25/45/30 | 120 | 81 | 76 | 40 |
| Risiko tinggi 20/20/60 | 120 | 120 | 112 | 40 |
| L2 pasti tidak siap 0/0/100 | 120 | 180 | 120 | 0 |
| Dasar dan minimal 40 dilindungi | 120 | 58 | 58 | 40 |
| Semua 80 dilindungi | 120 | 120 | 120 | 0 |
| Stok awal 160 termasuk 20 terikat | 0 | 0 | 0 | 60 |

**Mengapa pilihannya berubah?** Untuk 40 kemasan pertama, manfaat mengirim satu ke B adalah 2 poin. Kerugian harapan bagi A sebesar 3 × P(q=0). Untuk kemasan ke-41 sampai 60, kerugian menjadi 3 × P(q<80). Jadi mengirim seluruh 60 menarik jika P(q=80)>1/3. Menahan seluruh stok menarik jika P(q=0)≥2/3 dengan pemecah seri kembali ke prioritas. Di antaranya, kirim 40. Ambang ini hanya berlaku pada konfigurasi contoh. Uji silang analitis ini menjelaskan keluaran enumerasi.

**Risiko salah prediksi.** Jika model memilih 60 berdasarkan bobot dasar tetapi kejadian mengikuti bobot menengah, skornya menjadi 81, lima poin di atas pilihan 40. Jika q ternyata selalu nol, skornya 180 dibanding 120 untuk prioritas. Mengoptimalkan ekspektasi dengan bobot yang benar juga secara matematis tidak bisa lebih buruk dari kebijakan pembanding yang termasuk ruang pilihan. Bukti manfaat nyata harus memakai realisasi yang tidak dilihat saat pemilihan.

### Contoh kartu tindakan pada kasus menengah

| Kolom | Nilai contoh |
|---|---|
| Identitas | SF-01, snapshot hari 0 pukul 09.00, satu produk, L1 dan L2, versi aturan 1 |
| Pemicu | Revisi kesiapan L2 berdampak pada pesanan A dan cutoff B hari ini. Asumsi waktu persiapan 90 menit membuat batas mulai pukul 10.30. |
| Usulan | Ajukan pengiriman 40 kemasan dari L1 ke B, sisakan 40 untuk A. Lindungi 20 milik pesanan lain. |
| Perbandingan | Prioritas 120, tenggat 81, usulan 76. Satuan berupa poin kekurangan berbobot. |
| Dampak | B pasti kurang 20. A berisiko kurang 40 pada cabang q=0 yang berbobot 30%. Tim komersial harus memeriksa izin pengiriman parsial dan memberi tahu konsekuensinya. |
| Kontingensi | Bila q≥40 dan lolos mutu, penuhi 80 untuk A. Jika q=0, layani 40 dan eskalasi sisa 40. Jika batas keras berubah sebelum pengiriman B, batalkan versi dan hitung ulang. |
| Pemilik | Perencana meninjau, inventori dan QA memeriksa, pemberi otorisasi menyetujui. Status usulan menunggu persetujuan, transaksi belum dilakukan. |
| Audit | Simpan waktu keputusan, versi, pilihan, alasan, siapa menyetujui, jumlah dikirim dan diterima, serta waktu aktual. |

## Bukti yang masih harus dikumpulkan

| Pertanyaan uji | Pembanding dan pengukuran | Kapan klaim ditolak atau dipersempit |
|---|---|---|
| Apakah alarm berguna sebelum tindakan? | Bandingkan dengan aturan deviasi sederhana. Cocokkan alarm dengan episode tervalidasi. Catat precision, recall, alarm palsu per minggu, serta waktu tersisa sampai cutoff tindakan. | Alarm datang terlambat atau tidak ada label independen. Laporkan hanya simulasi deteksi. |
| Apakah prediksi menambah informasi? | Pisahkan waktu latih, kalibrasi dan uji akhir. Jaga satu lot dan revisinya dalam satu kelompok. Ukur galat absolut jumlah dan jam, cakupan interval serta Brier dan kurva reliabilitas peluang siap. | Gagal melampaui estimasi terakhir atau kalibrasi tidak memadai. Gunakan rentang skenario. |
| Apakah optimasi meningkatkan layanan? | Putar ulang episode dengan data yang diketahui pada saat itu. Bandingkan prioritas, tenggat, optimasi dengan estimasi lama dan optimasi dengan prediksi baru. Catat skor aktual, persentase per kelas, unit terlambat, tingkat pemenuhan dan skenario terburuk. | Tidak mengungguli pembanding sederhana atau membebani kelompok tertentu melampaui batas. Pertahankan pembanding dan teliti sebabnya. |
| Apakah respons lebih cepat? | Beri kasus sepadan kepada perencana dengan urutan metode diacak dan diseimbangkan. Ukur dari pembaruan valid sampai rencana layak pertama, kemudian waktu persetujuan secara terpisah. Laporkan median, P95, kasus gagal dan jumlah peserta. | Durasi total tidak turun. Jangan mengganti ukuran ini dengan waktu proses komputer. |
| Apakah aman dan ekonomis untuk diuji? | Tolak semua pelanggaran QA, stok, reservasi dan tanggal. Uji data basi, event dibatalkan, solver timeout dan dua rencana bersamaan. Nilai jam kerja yang dihemat dan penalti yang dihindari dikurangi biaya tambahan, integrasi dan pemeriksaan. | Satu pelanggaran keras menahan penggunaan operasional. Tanpa tarif dan frekuensi, manfaat rupiah belum terukur. |

Untuk risiko biner, Brier = rata-rata (p − y)². Periksa apakah frekuensi aktual pada kelompok prediksi sejalan dengan rata-rata prediksi dan tampilkan jumlah sampel per kelompok. [Panduan kalibrasi](https://scikit-learn.org/stable/modules/calibration.html) menjelaskan mengapa Brier saja tidak mengukur kalibrasi secara terpisah. Laporkan selisih berpasangan per episode dan interval ketidakpastian dengan pengambilan ulang per episode bila jumlah episode memadai. Pisahkan hasil menurut musim, fase dan horizon. Keberhasilan intervensi tidak otomatis menjadikan alarm salah.

Dalam uji lokal 301 pengulangan kasus dasar, median waktu pemilihan tindakan adalah 0,0063 ms untuk prioritas, 0,0037 ms untuk tenggat dan 1,2584 ms untuk enumerasi. P95 masing-masing 0,0076, 0,0081 dan 1,8104 ms. Pengukuran mencakup fungsi pemilihan dan validasinya, tanpa pemuatan data, antarmuka, tinjauan pengguna atau persetujuan. Waktu dapat berubah saat diulang. Mesin optimasi lebih lambat pada tolok ukur ini. Penghematan waktu kerja manusia masih hipotesis.

## Prioritas sebelum proposal difinalkan

1. Pastikan tim memakai satu kasus nyata anonim jika diizinkan. Tanyakan pada perencana siapa yang berhak memecah pesanan, bagaimana batas komitmen dibedakan dari prioritas, dan kapan revisi lot biasanya terlihat. Jika tidak tersedia, pertahankan status simulasi.
2. Tunjukkan tiga keputusan untuk satu kasus beserta dampak residualnya. Demonstrasikan satu kondisi seri dan satu kondisi ketika optimasi kalah akibat estimasi keliru. Pastikan tim dapat menjelaskan mengapa 76 lebih kecil dari 81 walaupun B tetap kurang.
3. Lengkapi NIM, angkatan, kontak, biodata, data pembimbing dan persetujuan pada salinan Word. Pernyataan orisinalitas dan tanda tangan harus diperiksa pihak yang bersangkutan. Periksa kembali batas 20 halaman setelah pengisian dan jadwal dari [kanal PMIA](https://info.panahmerah.id/wbs2026).
4. Bukti yang ada meliputi kode pengambilan keputusan dan contoh hitung. Belum ada aplikasi web operasional, model terlatih pada riwayat EWINDO, hasil uji pengguna, akses ERP, ataupun estimasi peluang lolos atau keberhasilan bisnis yang sahih.

Catatan metode kajian untuk tim. Penelaahan memakai prinsip evaluasi bukti dari Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026). [Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents](https://doi.org/10.48550/arXiv.2609.00065). Rujukan ini mendokumentasikan metode telaah, terpisah dari bukti ilmiah SeedFlow.
