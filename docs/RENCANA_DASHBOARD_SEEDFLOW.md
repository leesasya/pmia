# SeedFlow · Rencana dashboard keputusan pasokan

Tahap 3A · Rencana yang disetujui untuk prototipe [Figma PMIA](https://www.figma.com/design/zNweFVG1J6HtGlRHWyqNHe/pmia?node-id=0-1)

**Tujuan.** Dalam 10 detik, perencana dan manajemen dapat menyebutkan apa yang berubah, pesanan yang berisiko, tindakan yang disarankan, dan batas mulai tindakan. Keempat jawaban terlihat tanpa klik atau gulir di tampilan awal desktop dan mobile.

**Realisasi di Figma.** [Desktop](visual/Desktop.png) dan [mobile](visual/Mobile.png) memakai dialog untuk rincian rencana dan dasar perhitungan. Sorotan rekomendasi tetap pada lintas wilayah. Rincian di bawah mencatat rencana awal.

## Isi tampilan awal

**SeedFlow · Cabai hibrida · Selasa, 09.00 waktu fasilitas · Data ilustratif**

| Pertanyaan | Isi yang ditampilkan |
|---|---|
| Apa yang berubah? | Estimasi hasil dua lot utama turun. Stok bebas 200 kemasan. Dari target 1.050, sebanyak 850 perlu dipenuhi dari lot. |
| Pesanan mana yang berisiko? | Pada rencana aktif, pesanan B berisiko 20% tidak terpenuhi penuh. Dalam kondisi terberat, B hanya menerima 100 dari 300 kemasan. Pesanan A tetap terpenuhi. |
| Apa usulannya? | Ajukan satu lot lintas wilayah berisi 200 kemasan dengan biaya Rp1,8 juta dari anggaran Rp2 juta. Risiko B turun dari 20% menjadi 5% dalam skenario ilustratif. |
| Kapan harus bertindak? | **Mulai paling lambat 12.00.** Persetujuan dan reservasi perlu dua jam. Reservasi selesai paling lambat 14.00. |

**Mengapa lintas wilayah?** Kedua cadangan sama-sama berpeluang 80% mencapai target pasokan. Saat kedua lot utama paling terganggu, hanya cadangan lintas wilayah yang masih tersedia dalam sebagian skenario. Tambahan Rp600.000 dibanding lokal meningkatkan peluang kedua pesanan lengkap sebesar 15 poin persentase.

| Rencana | Biaya tambahan | Kedua pesanan lengkap · 900 kemasan | Target pasokan tercapai · 1.050 kemasan |
|---|---:|---:|---:|
| Aktif | Rp0 | 80% | 50% |
| Lokal | Rp1,2 juta | 80% | 80% |
| Lintas wilayah · disarankan | Rp1,8 juta | **95%** | 80% |

Pesanan A dan B sudah termasuk dalam prakiraan 1.000 kemasan. Stok pengaman 50 membawa target ke 1.050. Angka 850 adalah kebutuhan dari lot, sehingga label “kekurangan 850” akan menyesatkan.

## Satu halaman, dua susunan

**Desktop · 1440 × 900, periksa juga 1366 × 768.** Header ringkas di atas satu baris kondisi pasokan. Di bawahnya, kolom kiri memuat risiko B dan perbandingan tiga rencana. Kolom kanan memuat usulan, biaya, dua tenggat, dan tombol utama. Kedua kolom dimulai sejajar. Semua angka pembanding tampak dalam satu tangkapan layar untuk proposal.

**Mobile · 390 × 844.** Urutkan ulang menjadi kondisi pasokan, risiko B, usulan beserta biaya, lalu batas mulai dan selesai. Setelah itu tampilkan tombol dan rincian perbandingan sebagai tiga baris bertingkat dengan label angka yang konsisten. Gulir hanya vertikal. Pada lebar 360 piksel dan teks diperbesar, utamakan keterbacaan dan izinkan halaman memanjang.

**Arah visual.** Pertahankan identitas hijau tua dari [dashboard desktop](visual/Desktop.png), latar terang, tipografi Plus Jakarta Sans dengan angka sejajar, dan garis pemisah tipis. Sorot jam 12.00 dengan warna amber gelap dan label teks. Tandai rekomendasi dengan tulisan “Disarankan”. Hindari navigasi samping, tab tambahan, dan grafik tren tanpa data historis.

Gunakan ringkasan dan panel kerja dari [riset-2-mcu](../../../work/riset-2-mcu/frontend/src/styles/internal.css) serta pola memilih objek sambil mempertahankan konteks dari [Innovathon](../../Innovathon/website/dashboard/components/Dashboard.tsx).

## Interaksi prototipe

| Kontrol | Respons di halaman yang sama |
|---|---|
| Pilih baris rencana | Sorot pilihan dan tampilkan rincian dampaknya. Label “Disarankan” tetap pada lintas wilayah. Memilih baris hanya membandingkan opsi. |
| Lihat dasar perhitungan | Buka atau tutup rincian stok, prakiraan, dan lima skenario di bawah perbandingan. |
| Ajukan lintas wilayah | Tampilkan pesan “Mode demo. Pengajuan tidak dikirim.” Tombol ini selalu menyebut rencana yang diajukan. |
| Simulasikan opsi terpilih | Tampilkan pesan “Mode demo. Simulasi belum dijalankan.” Hasil simulasi dan pengaturan teknis berada di luar tahap ini. |

Berikan umpan balik saat tombol disorot, difokuskan, atau ditekan. Gunakan area sentuh minimal 44 × 44 piksel. Semua rincian bisa ditutup tanpa kehilangan pilihan. Informasi penting tidak bergantung pada warna atau gerakan kursor.

## Batas dan uji penerimaan

- Gunakan satu cuplikan waktu tetap. Jika kelak dibuat varian pukul 12.01 dan proses belum dimulai, tampilkan rencana aktif. Jika semua opsi gagal memenuhi batas wajib, tampilkan eskalasi. Kedua varian di luar dua tampilan awal.
- Uji tanpa penjelasan lisan. Pembaca harus mengenali risiko B, biaya usulan, dan perbedaan antara mulai pukul 12.00 dan selesai pukul 14.00. Setelah membaca perbandingan, pembaca dapat menjelaskan mengapa 95% dan 80% sama-sama benar untuk opsi yang sama.
- Pertahankan label “Data ilustratif” pada kedua ukuran. [Validasi tahap 2](VALIDASI_KASUS_SEEDFLOW.md) adalah sumber angka. Belum ada hasil ML, JaamSim, atau dampak operasional EWINDO yang dapat diklaim.
