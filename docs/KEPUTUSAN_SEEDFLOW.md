# SeedFlow Intelligence | Keputusan Q1–Q27

19 Desember 2026 · Ringkasan persetujuan tim sebelum penyederhanaan implementasi. Lihat [rancangan untuk ditinjau](RANCANGAN_SEEDFLOW.md) untuk usulan cakupan demo. Keputusan produk berikut belum membuktikan ketersediaan data atau kewenangan di EWINDO.

**Acuan.** [Abstrak terkirim](.pdf/PMIA_2026%20Abstrak%20.pdf) tetap. [Proposal Be ep Ge ep](.doc/Proposal_PMIA_Be%20ep%20Ge%20ep.docx) menjadi dasar. [Draf sebelumnya](.doc/Draf_Proposal_SeedFlow_PMIA2026.docx) menyumbang aturan kesiapan, reservasi, tenggat tindakan dan audit. README utama mengarsipkan diskusi lama. Keputusan di bawah memperbarui arah diskusi tersebut.

| No. | Keputusan yang disetujui |
|---|---|
| Q1 | Cakupan menyeluruh dari pemilihan pasokan, pemantauan produksi, intervensi dan penerimaan hingga pemenuhan dan kontingensi. Utamakan pencegahan di hulu. |
| Q2 | Urutan tujuan bisnis adalah pemenuhan, keandalan, biaya, efisiensi inventori, lalu stabilitas rencana. |
| Q3 | Keberhasilan diukur pada pasokan siap distribusi. Panen, penerimaan dan mutu merupakan titik ukur antara. |
| Q4 | Gabungkan pesanan, forecast, stok dan cadangan. Pesanan yang sudah masuk forecast hanya dihitung sekali. |
| Q5 | Gunakan forecast EWINDO. Tim tidak membangun model permintaan. |
| Q6 | Komoditas, varietas, lot dan SKU punya fungsi berbeda. Fokus satu komoditas dahulu. |
| Q7 | Cabai hibrida sementara, bergantung pada akses data. |
| Q8 | Pilih mitra dan diversifikasi risiko. Volume yang ditawarkan dan jadwal tanam adalah input tetap. |
| Q9 | Pilih lot utuh sebelum komitmen. Setelah terkunci, lindungi komitmen dan nilai opsi yang masih sah. |
| Q10 | Verifikasi lapangan, pasokan alternatif, penyesuaian penerimaan dan kontingensi hilir dapat diusulkan jika tersedia dan diizinkan. |
| Q11 | Gunakan histori, data lingkungan dan laporan yang sudah ada. Tanpa kewajiban pelaporan baru bagi petani. |
| Q12 | Revisi terakhir memilih resolusi adaptif. Polygon menjadi fokus MVP. Dukungan titik dan wilayah menyusul. |
| Q13 | Pantau lingkungan, vegetasi, progres dan risiko bersama. Kontribusi setiap fitur perlu diuji. |
| Q14 | Estimasikan volume panen, tanggal panen, kedatangan, penerimaan mutu dan volume siap distribusi. |
| Q15 | Tampilkan estimasi pusat, kuantil, peluang kejadian dan skenario yang konsisten. |
| Q16 | Manajemen dapat memilih weighted, constraint-based atau hybrid. Syarat wajib berlaku di semua mode. |
| Q17 | Rekomendasi langsung tersedia. Atas permintaan, server menjalankan JaamSim dengan salinan data terisolasi. Hasil dilihat di web. |
| Q18 | Manajemen menguji rekomendasi. Hanya peneliti mengatur parameter eksperimen secara terpisah. |
| Q19 | Bandingkan rencana aktif dan satu rekomendasi terpilih pada kondisi setara. |
| Q20 | Monitoring berkala dan saat data berubah. Planner juga bisa menghitung ulang secara manual. |
| Q21 | Setiap anomali memicu optimasi ulang tanpa penyaringan dampak tambahan. |
| Q22 | Semua hasil dapat diakses di web dan diaudit. Hanya kasus kritis memicu notifikasi. |
| Q23 | Ambang kritis ditentukan manajemen dan hanya mengatur notifikasi. |
| Q24 | Planner mengusulkan, manajemen memutuskan, administrator mengelola akses dan konfigurasi. Staf operasional tetap memakai sistem asal. |
| Q25 | Skema internal ditetapkan dahulu. Pemetaan sumber mengikuti data yang diizinkan. Simpan data asli sesuai izin dan riwayat transformasi. |
| Q26 | Satu lahan dapat menghasilkan beberapa lot. Penggabungan lintas asal berada di luar solusi saat ini. |
| Q27 | Prediksi per siklus lahan, kemudian estimasi per lot dengan risiko bersama dan kendali jumlah. |

**Komitmen demonstrasi.** Web interaktif dan hasil simulasi wajib. Pilot terbatas jika mitra bersedia. Tidak ada transaksi otomatis atau perubahan cara kerja petani. Pemilihan teknologi lain, ambang angka, izin data, prosedur perusahaan dan klaim dampak belum ditetapkan.
