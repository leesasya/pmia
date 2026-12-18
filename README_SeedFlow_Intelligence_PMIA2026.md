# SeedFlow Intelligence — Konsep Terkunci dan Evaluasi PMIA 2026

**Nama proyek:** SeedFlow Intelligence  
**Judul kerja:** *An Integrated Predictive–Prescriptive AI Framework for Early Production Risk Detection and Supply Chain Mitigation in Hybrid Seed Operations*  
**Status:** **FROZEN / LOCKED — tidak ada pengembangan konsep, brainstorming fitur, atau perluasan ruang lingkup dalam dokumen ini.**  
**Kategori PMIA:** Business & Technology Innovation Challenge  
**Topik utama yang sementara dipilih dalam pembahasan:** Precision Farming, dengan Seed Production dan Supply Chain sebagai domain implementasi. Pilihan topik resmi belum dikonfirmasi panitia.  
**Tanggal dokumentasi:** 10 Oktober 2026  
**Revisi dokumentasi:** Klarifikasi Q&A V1.0 (definisi anomali, peran AI, tindakan, antarmuka, pengelolaan data, dan prompt audit Astra); **tanpa perubahan konsep atau scope.**  
**Basis:** konsep yang disepakati dalam diskusi tim, ditelaah terhadap *GUIDELINES PMIA 2026*, PT East West Seed Indonesia (EWINDO).  
**Status bukti:** proses internal, data, kendala, dan ketersediaan modul software EWINDO belum dikonfirmasi melalui akses perusahaan. Contoh kuantitatif adalah simulasi hipotetis.

> **Satu kalimat:** SeedFlow adalah software mandiri, *model-agnostic*, yang mendeteksi anomali ketersediaan benih, memahami dampaknya pada janji pemenuhan permintaan, menyiapkan beberapa rencana mitigasi yang layak secara operasional, lalu membantu aktivasi rencana yang disetujui ketika kondisi pemicu terpenuhi—dengan pemantauan hasil dan optimasi ulang.

---

## 1. Masalah, tujuan, dan proposisi nilai

### 1.1 Masalah inti

Dalam produksi benih hortikultura hibrida, realisasi produksi, waktu penerimaan, dan kelayakan mutu suatu lot dapat berubah dibanding rencana awal. Perubahan tersebut dapat menurunkan pasokan **SKU tertentu pada waktu tertentu**, sementara komitmen kepada pelanggan/dealer sudah direncanakan. Informasi risiko yang muncul di hulu tidak otomatis menjadi keputusan pemulihan yang terukur di hilir.

Contoh penyebab: produksi aktual atau estimasi hasil turun, lot penerimaan tertunda, hasil QA membuat sebagian benih tidak layak dirilis, atau stok eligible ternyata lebih rendah dibanding angka rencana. Bukan semua perubahan merupakan kegagalan; sistem harus membedakan **penyimpangan (anomaly)**, **risiko terhadap pasokan (risk)**, dan **akibat aktual terhadap pesanan (impact)**.

### 1.2 Tujuan bisnis tunggal

**Mengurangi dampak gangguan ketersediaan benih terhadap pemenuhan permintaan melalui keputusan mitigasi yang lebih awal, feasible, dapat diaudit, dan disetujui.**

Target ini tidak identik dengan menghilangkan semua *stockout*. Jika total pasokan memang kurang, software tidak dapat menciptakan stok baru; ia dapat mengurangi tingkat keparahan dampak pada komitmen yang diprioritaskan, mempercepat respons, dan membuat trade-off terlihat.

### 1.3 Perubahan dari pendekatan konvensional

- Bukan *monitoring dashboard* saja: menghasilkan **Adaptive Contingency & Mitigation Action Plan**.
- Bukan *ChatGPT wrapper*: data, aturan, optimasi, eksekusi, dan audit berada pada software sendiri; modul AI bisa diganti.
- Bukan ERP pengganti: mengonsumsi data sistem operasional dan mengajukan perubahan yang telah disetujui melalui jalur resmi.
- Bukan optimasi setiap divisi: melacak dampak lintas proses, tetapi **optimasi inti hanya pada pemulihan rencana pasokan dan pemenuhan permintaan**.

---

## 2. Posisi SeedFlow dalam rantai nilai benih: end-to-end

Berikut **peta konseptual rantai proses perbenihan**. Peta ini menjelaskan konteks yang dapat memengaruhi produk; ini **bukan** klaim atas urutan SOP internal EWINDO secara rinci. Tahap boleh berjalan paralel/berulang dan berbeda antarkomoditas.

| Tahap | Apa yang terjadi | Data/relevansi terhadap SeedFlow | Apakah SeedFlow mengendalikan tahap ini? |
|---|---|---|---|
| 1. Riset/pemuliaan & varietas | Mengembangkan dan menguji varietas, menetapkan identitas produk | Varietas, komoditas, hubungan tetua/SKU sebagai metadata konteks | Tidak |
| 2. Rencana produksi | Menentukan target volume, lot, musim, jadwal, sumber produksi | Planned quantity, planned availability, lot ID | Tidak; membaca rencana |
| 3. Produksi benih di lapangan | Penanaman, pertumbuhan, penyerbukan jika diperlukan, produksi biji | Progress, informasi fenologi atau inspeksi, indikasi risiko output | Mendeteksi penyimpangan relevan; tidak mengatur budidaya |
| 4. Panen dan penanganan awal | Panen, ekstraksi/pengeringan sesuai komoditas | Estimasi realisasi dan jadwal penerimaan | Tidak |
| 5. Penerimaan barang (*goods receipt*) | Lot fisik diterima dan dicatat | Received qty, received date, discrepancy | Menggunakan perubahan sebagai sinyal risiko |
| 6. QA dan status lot | Pengujian, tahan/lepaskan/reject sesuai prosedur | QA status, eligible qty, release date | **Tidak pernah mengesampingkan QA** |
| 7. Processing & packaging | Pembersihan, pemrosesan, pengemasan benih siap jual | Ready-to-sell qty dan date | Memperhitungkan waktu; tidak mengoptimalkan jadwal fasilitas pada MVP |
| 8. Inventory & supply planning | Mencatat stok, reservasi, proyeksi ketersediaan | Available-to-promise, lot, lokasi, alokasi terkunci | **Titik keputusan utama SeedFlow** |
| 9. Order & customer commitments | Memenuhi demand dari dealer/pelanggan menurut tanggal | Orders, SLA/komitmen, prioritas yang disetujui, fleksibilitas | Mengoptimalkan pilihan alokasi / rescheduling yang diperbolehkan |
| 10. Fulfillment, shipment, delivery | Picking, dispatch, perjalanan, penerimaan pelanggan | ETA, lead time, delivered qty, delay events | Membaca status dan dampak; tidak membangun vehicle routing |
| 11. Monitoring & review | Mengevaluasi hasil aktual terhadap rencana | Actual fill rate, lateness, cost, keputusan/realisasi | **Mengevaluasi hasil keputusan & re-optimize bila perlu** |

**Definisi hulu–hilir:** *citra end-to-end* diperlukan agar sistem memahami hubungan sebab dan akibat; tidak berarti masing-masing langkah menjadi subproyek otomatisasi tersendiri.

### 2.1 Lokasi kerja nyata SeedFlow

**Observasi:** data produksi/QA/stock dari hulu + pesanan/jadwal dari hilir.  
**Analisis:** anomali pasokan -> estimasi supply pada tiap tanggal -> risiko pada pesanan.  
**Keputusan:** beberapa contingency plan dan satu opsi yang direkomendasikan jika feasible.  
**Eksekusi:** approval -> instruksi ke sistem pemilik transaksi -> konfirmasi -> audit.

---

## 3. Batas ruang lingkup yang DIKUNCI

### 3.1 Primary scope — dibangun/dievaluasi

1. **Anomaly detection fokus availability benih:** deviasi **tidak lazim relatif terhadap pola/ekspektasi yang relevan** pada produksi/output, incoming, waktu ketersediaan, atau status/hasil mutu yang memengaruhi eligible supply. **Kekurangan stok, QA hold, dan keterlambatan yang sudah diketahui tidak otomatis tergolong anomali statistik**; semuanya dapat tetap diproses sebagai risiko atau event operasional.
2. **Production-to-supply impact propagation:** dampak terhadap stok eligible, tanggal tersedia, kebutuhan SKU, order commitments, risiko kekurangan/perlambatan, dan konsekuensi biaya yang diketahui.
3. **Contingency planning:** bandingkan Plan A/B/C; fokus tindakan pada *supply reallocation* yang diizinkan serta penyesuaian rencana/jadwal pemenuhan yang dinegosiasikan atau disetujui.
4. **Conditional mitigation:** aktivasi hanya ketika syarat risiko dan operasional tercapai, dengan validasi ulang dan persetujuan yang diperlukan.
5. **Post-decision monitoring:** cek transaksi dan hasil aktual, catat apakah perlu penilaian ulang.

### 3.2 Secondary scope — konteks, BUKAN domain deteksi tersendiri

- Kemacetan jalan / keterlambatan logistik dari pelaporan atau sistem eksternal.
- Pembaruan ETA, ongkos transportasi, perubahan demand/pesanan, kapasitas pengiriman yang tersedia.
- Perubahan konteks ini **dapat** memicu analisis dampak ulang, tetapi SeedFlow tidak membangun model prediksi macet, tracking armada dari nol, atau algoritma penentuan rute kendaraan.

### 3.3 Di luar scope

- Optimasi siklus pemuliaan, eksperimen genetika, agronomi seluruh komoditas, irigasi, penyerbukan, dan R&D sebagai produk terpisah.
- *Vehicle routing problem*, sistem manajemen truk/armada, prediksi lalu lintas dari CCTV/satelit, atau optimasi seluruh gudang dan procurement.
- Mengganti varietas/SKU sesuka AI, melepas lot yang belum lolos QA, memindahkan stok pelanggan yang sudah terkunci, atau mengeksekusi perubahan kritis tanpa otorisasi.
- Melatih satu *foundation model* khusus perusahaan, bergantung pada memori ChatGPT, atau menjadikan Jev penyelesai matematika alokasi.

### 3.4 Unit MVP yang disetujui dalam diskusi

**Satu SKU benih**, satu gudang/sumber stok, beberapa lot, beberapa pesanan/customer, satu horizon perencanaan yang ditentukan berdasarkan jadwal aktual, satu gangguan ketersediaan utama, dan satu jenis keputusan *supply reallocation/fulfillment adjustment*. Data dan angka dapat berupa simulasi saat bukti internal tidak tersedia; klaim dampak nyata tetap tidak boleh dibuat berdasarkan simulasi saja.

---

## 4. Aktor, tanggung jawab, dan batas kewenangan

| Aktor/peran konseptual | Input/aktivitas | Wewenang yang **tidak** diberikan oleh SeedFlow |
|---|---|---|
| Tim produksi / field inspector | Laporan kondisi lot, progres, proyeksi awal | Tidak otomatis mengubah order pelanggan |
| QA / quality control | Status uji dan pelepasan lot | Tidak dapat dilewati oleh optimizer |
| Inventory/warehouse | On-hand, blocked, reserved, lot, transaksi aktual | Tidak memindahkan stok fisik hanya karena simulasi AI |
| Supply planner | Rencana pasokan, prioritas valid, evaluasi alternatif | Akses keputusan mengikuti kebijakan perusahaan |
| Sales/customer service | Order, tenggat, komitmen, fleksibilitas renegosiasi | Tidak otomatis mengubah janji pelanggan tanpa persetujuan |
| Logistik | ETA, lead time, status perjalanan, biaya estimasi | Tidak diperintahkan untuk melakukan routing otomatis pada MVP |
| SeedFlow backend | Validasi, risk propagation, kalkulasi, solver, catatan keputusan | Bukan *system of record* ERP |
| Pemberi otorisasi | Menyetujui, menolak, atau merevisi rekomendasi | Approval tidak sama dengan transaction success |

**Catatan:** nama jabatan dan pemilik persetujuan aktual EWINDO belum terkonfirmasi; tabel adalah rancangan peran fungsional, bukan bagan organisasi resmi.

---

## 5. Variabel input, faktor yang memengaruhi keputusan, dan sumber data

### 5.1 Data primer (wajib untuk skenario MVP)

| Kelompok | Variabel minimal | Mengapa penting |
|---|---|---|
| Produk/lot | `sku_id`, `lot_id`, `product_spec`, `unit_of_measure` | Mencegah penjumlahan item tak substitutif dan salah satuan |
| Produksi | `planned_qty`, `forecast_qty`, `forecast_snapshot_time`, `expected_ready_date`, `forecast_status` | Perbandingan rencana vs outlook terkini, tanpa *look-ahead bias* |
| Penerimaan | `received_qty`, `receipt_date`, `receiving_status` | Menghitung suplai aktual; memisahkan plan dari realisasi |
| QA | `qa_status`, `eligible_qty`, `release_date`, `expiry/retest_constraints` | Hanya stok yang lolos syarat yang dapat dikomitmenkan |
| Stok | `on_hand`, `reserved`, `blocked`, `available_to_promise`, `warehouse_id` | Mencegah double allocation |
| Permintaan | `order_id`, `customer_id`, `sku_id`, `qty`, `required_date`, `confirmed_status` | Mengukur gap dan konsekuensi waktu |
| Kebijakan | `locked_qty`, `minimum_service`, `allowed_reschedule`, `customer_priority_policy` | Menentukan tindakan feasible, bukan sekadar optimal semu |
| Data transport ringkas | `customer_location`, `distance_or_cost`, `lead_time`, `ship_cutoff`, `estimated_eta` | Menguji ketepatan waktu dan biaya secara terbatas |
| Jejak keputusan | `data_version`, `plan_version`, `approved_by`, `approval_time`, `execution_state` | Reproduksibilitas dan audit |

### 5.2 Data pendukung jika tersedia

- Fenologi, cuaca, dan catatan inspeksi untuk membantu memahami akar risiko produksi, bukan untuk mengoptimalkan semua aktivitas budidaya.
- Catatan teks lapangan: kandidat penggunaan Jev untuk kategorisasi jenis gangguan atau kebutuhan eskalasi.
- Biaya pelayanan dan keterlambatan yang telah disetujui, agar objective function dapat memakai satuan bisnis yang dapat diuji.

### 5.3 Faktor yang memengaruhi optimalitas

**Faktor pasokan:** stok bebas, reservasi, jumlah lot eligible, kualitas, kapan masing-masing lot siap, ketidakpastian output.  
**Faktor permintaan:** jumlah, prioritas, order lock, deadline, elastisitas jadwal, konsekuensi keterlambatan.  
**Faktor proses:** kesiapan processing/packaging dan lead time sebelum barang dapat dikirim.  
**Faktor logistik:** lokasi, jarak, perkiraan waktu sampai, biaya, gangguan ETA yang dilaporkan.  
**Faktor tata kelola:** hak akses, versi data, rule QA, prosedur approval, larangan duplikasi transaksi.

**Pemisahan penting:** *distance* adalah salah satu faktor biaya/kelayakan; bukan objektif tunggal dan bukan pengganti ETA.

---

## 6. Arsitektur produk dan batas model AI

```text
[Data EWINDO / simulasi]
    |  Production snapshots, QA, inventory, order, ETA, field notes
    v
[Ingestion + Validation + Versioning]
    |                         \
    |                          +--> [External disruption events: ETA, traffic, demand]
    v
[Primary availability anomaly detector]    [Optional semantic adapter: Jev]
    |                                          |
    +----------------------+-------------------+
                           v
                 [Impact propagation engine]
                 SKU x date x eligible supply x order commitments
                           |
                           v
                  [Scenario / risk engine]
                           |
                           v
                [Constraint-based optimizer]
                   Plan A / Plan B / Plan C
                           |
                           v
           [Adaptive Contingency & Mitigation Action Plan]
                           |
                           v
            [Planner validation and approval]
                           |
                           v
    [ERP-approved reservation / allocation request, if integrated]
                           |
                           v
              [Confirmation + fulfillment monitoring]
                           |
                           +----> [Reassessment when relevant]
```

### 6.1 Bukan ChatGPT wrapper

Software dan databasenya independen. Modul analitik dapat berupa model statistik/ML lokal atau API eksternal dengan *adapter* terdefinisi. Format kontrak input-output perlu stabil; pergantian model tetap membutuhkan uji ulang akurasi/performa, sehingga *model-agnostic* tidak sama dengan *model-equivalent*.

### 6.2 Tugas setiap modul

1. **Ingestion/validation:** cek timestamp, SKU, lot, units, nilai hilang, status QA, order locks, konflik versi, dan asal data.
2. **Primary anomaly detection:** identifikasi deviasi *yang tidak lazim* pada pola quantity/time/eligible-status terhadap ekspektasi kontekstual atau baseline historis; penyimpangan dari target perencanaan saja tidak cukup untuk disebut anomali. Alarm belum otomatis berarti risiko bisnis. Insiden terkonfirmasi dan kekurangan stok dapat masuk lewat penilaian risiko/event tanpa dipaksa menjadi output detektor.
3. **Jev (opsional):** menilai jenis atau urgensi laporan teks; bukan menghitung stockout, forecast numerik, jadwal, ataupun solusi matematis.
4. **Impact propagation:** cek dependensi lot -> eligible SKU by date -> order by deadline -> potensial gap/cost; event logistik dapat mengubah ETA/biaya.
5. **Risk prediction/scenarios:** baseline, skenario pesimistis/moderat/optimistis jika ketidakpastian dinyatakan; probabilitas hanya boleh ditampilkan sebagai risiko terkalibrasi jika ada model teruji.
6. **Optimization:** cari perubahan alokasi dan/atau jadwal pemenuhan yang memenuhi batasan; boleh menyatakan tidak ada plan feasible.
7. **Approval/execution:** manusia berwenang menyetujui; integrasi dapat mengajukan transaksi, lalu harus menerima konfirmasi dari ERP.
8. **Monitoring:** periksa stok, komitmen, status pengiriman, dampak bisnis dan alasan pembaruan rencana.

---

## 7. Mekanisme end-to-end secara rinci (dari input sampai hasil)

**Fase 0 — Kondisi awal.** Perusahaan memiliki rencana produksi, inventory eligible, forecast incoming, daftar pesanan dan aturan pemenuhan. SeedFlow membuat *snapshot* yang dilabeli waktu sehingga keputusan dapat diaudit.

**Fase 1 — Observasi.** Ada pembaruan estimasi output, pencatatan barang masuk, status QA, atau inventory. Bisa pula ada laporan kontekstual seperti macet/ETA terlambat.

**Fase 2 — Deteksi atau penerimaan event.** Jalur utama menilai apakah data pasokan benih menunjukkan pola tidak lazim (volume, waktu, mutu/eligibility), relatif terhadap ekspektasi yang relevan. Gangguan yang sudah terkonfirmasi dan supply shortage yang jelas dapat memicu *risk assessment* tanpa diberi label anomali. Jalur event eksternal **tidak harus melalui AI anomaly detector**; cukup divalidasi dan diteruskan sebagai peristiwa baru.

**Fase 3 — Penilaian materialitas.** Sistem bertanya apakah deviasi itu berdampak pada SKU/order/periode. Penyimpangan kecil atau stok cadangan besar bisa menghasilkan status *monitor* saja.

**Fase 4 — Impact propagation.** Hubungkan `source_lot -> QA status -> eligible stock by date -> fulfillable orders`. Hitung gap per periode, konsekuensi SLA/komitmen, dan pembatas waktu tindakan. Macet memengaruhi ETA dan mungkin biaya, **bukan otomatis mengurangi stok fisik**.

**Fase 5 — Penyusunan plan.** Buat baseline Plan A (bertahan) dan alternatif Plan B/C (realokasi pasokan eligible yang belum terkunci; rescheduling/renegotiation yang diizinkan). Masing-masing disertai asumsi, konsekuensi, dan status feasible.

**Fase 6 — Perbandingan.** Optimizer mencari plan yang meminimalkan dampak terhadap komitmen, kemudian biaya tambahan, dengan seluruh persyaratan mutu, lot, waktu, reservasi, dan aturan otorisasi sebagai batas keras.

**Fase 7 — Trigger.** Sistem mengidentifikasi apakah cukup monitoring, perlu menyiapkan plan, atau sudah memenuhi kondisi untuk mengajukan aktivasi. Trigger mempertimbangkan gap yang diproyeksikan, lead time tindakan, waktu komitmen, dan kondisi aktual; bukan sekadar `anomaly_score > X`.

**Fase 8 — Review manusia.** Planner memeriksa data terakhir, dampak, dan konsekuensi pada pelanggan. Tim relevan memberi persetujuan/penolakan sesuai kebijakan yang disepakati.

**Fase 9 — Pelaksanaan yang disetujui.** Pada MVP, yang pasti tersedia adalah rencana mitigasi terstruktur yang dapat diekspor. Pada integrasi nyata yang telah disetujui, SeedFlow mengirim **request** reservasi/alokasi ke sistem transaksi resmi. Ia tidak mengklaim sukses sampai sistem tersebut mengonfirmasi.

**Fase 10 — Verifikasi dan monitoring.** Bandingkan requested vs committed vs shipped vs delivered; rekonsiliasi status gagal/berhasil; re-run jika incoming, QA, demand, atau ETA berubah secara material.

### 7.1 Trigger praktis (bukan ambang resmi EWINDO)

- **Monitoring:** belum ada gap komitmen yang material atau tindakan belum diperlukan.
- **Prepare:** gap *forecasted* berpotensi muncul dalam jendela keputusan; buat rencana contingent tanpa mutasi transaksi.
- **Execute candidate:** persyaratan aktivasi dan urgensi terpenuhi; lakukan validasi ulang, otorisasi, dan jika diintegrasikan, submit request.
- **Infeasible/escalate:** seluruh alternatif melanggar batas keras atau tidak dapat menutupi target; tampilkan risiko residu dan kebutuhan keputusan manusia.

Tidak menetapkan persentase trigger universal karena ambang tiap SKU, horizon dan kebijakan EWINDO belum tersedia.

---

## 8. Logika teknis: perhitungan, tujuan, dan batasan

### 8.1 Ketersediaan pasokan

Estimasi sederhana pada tanggal `t`:

```text
Eligible available supply(t)
  = QA-released on-hand stock(t)
  - prior locked reservations(t)
  + confirmed releasable incoming by t
```

**Peringatan:** output panen yang baru diperkirakan dan belum lolos QA **bukan** `confirmed releasable incoming` untuk transaksi aktual. Ia boleh dipakai dalam analisis *scenario/projection* dengan penandaan *conditional* dan status ketidakpastian yang eksplisit. Jangan menghitung stok terreservasi dua kali.

### 8.2 Dampak supply-demand per periode

```text
Potential unmet(t) = max(0, required eligible units by t - projected fulfillable supply by t)
```

Evaluasi sebenarnya perlu memperhatikan tanggal, SKU, lokasi, lead time, status mutu, dan fleksibilitas order; total agregat saja tidak cukup.

### 8.3 Tujuan optimizer

Konsep keputusan utama:

```text
Minimize:
    weighted_unmet_commitments
  + lambda * additional_distribution_or_recovery_cost
  + mu * allowed_lateness_penalty
  + nu * plan_change_penalty
```

Contoh *hard constraints*: SKU harus identik/eligible; lot QA-released; total alokasi <= eligible ATP pada tanggal yang relevan; pesanan terkunci tidak boleh diubah; tanggal dispatch/ETA feasible; perubahan komitmen memerlukan persetujuan; tidak ada kuantitas negatif atau alokasi ganda.

Biaya tambahan dan bobot penalti tidak boleh dianggap fakta EWINDO sebelum ditetapkan oleh pemilik proses. Solver boleh memakai MILP/linear atau constrained optimization; pilihan solver bukan klaim *novelty* utama.

---

## 9. Studi kasus menyeluruh — simulasi hipotetis

**Produk:** satu SKU benih semangka hibrida.  
**Demand hingga akhir horizon:** 1.000 kemasan.  
**QA-released stock kini:** 600 kemasan.  
**Rencana output tambahan semula:** 500 kemasan (belum dirilis, tanggal mendatang).  
**Estimasi output tambahan terbaru:** 250 kemasan (belum dirilis, tanggal mendatang).  
**Perubahan outlook:** supply total proyeksi dari 1.100 menjadi 850; potensi gap 150 jika seluruh estimasi terbaru terealisasi serta lolos QA sebelum deadline.

**Pesanan:** A = 500 (prioritas tinggi), B = 300 (reguler), C = 200 (fleksibel). Ketiganya dalam simulasi mempunyai tanggal dan aturan yang memungkinkan perbandingan alokasi pada waktu supply tersedia; implementasi nyata **harus** memeriksa deadline satu per satu.

| Indikator | Sebelum deviasi | Outlook sesudah deviasi |
|---|---:|---:|
| Stok siap jual | 600 | 600 |
| Incoming yang direncanakan/diestimasi (belum QA) | 500 | 250 |
| Total potensi supply (bukan ATP definitif) | 1.100 | 850 |
| Demand | 1.000 | 1.000 |
| Forecasted total gap | 0 | 150 |

**Contingent plan comparison** — hanya simulasi seandainya 850 unit benar-benar eligible tepat waktu:

| Pesanan | Demand | Plan A (baseline) | Plan B (ubah alokasi yang fleksibel) |
|---|---:|---:|---:|
| A | 500 | 350 | 500 |
| B | 300 | 300 | 300 |
| C | 200 | 200 | 50 |
| Total | 1.000 | 850 | 850 |
| Kekurangan A | — | 150 | 0 |
| Kekurangan C | — | 0 | 150 |

**Interpretasi:** Plan B tidak menambah persediaan. Ia memindahkan dampak kekurangan ke order C **hanya jika** kontrak/jadwal C memang mengizinkan dan keputusan disetujui. Bila C terkunci atau incoming terlambat/tidak lolos QA, Plan B harus diubah/ditolak.

**Skenario eksternal:** kendaraan pengiriman ke B dikabarkan tertunda karena kemacetan 8 jam. Ini *event-triggered reassessment*. Total on-hand tidak berubah, tetapi ETA dan kemungkinan penalti bisa berubah. SeedFlow memperbarui impact/plan yang tersedia; ia tidak mengoptimalkan rute macet.

**Output yang diharapkan:** plan A/B/C yang dinilai menurut batasan; risiko dan keterlambatan residual; rencana alokasi bersyarat; penanggung jawab approval; status `proposed -> approved/rejected -> submitted -> confirmed/failed -> monitored`.

---

## 10. Deliverable software: Adaptive Contingency & Mitigation Action Plan

### 10.1 Lima blok informasi dalam output

1. **Anomaly/event record:** sumber, waktu, SKU/lot, tipe dan status verifikasi; bedakan `statistical_anomaly`, `known_operational_event`, dan `supply_risk` sehingga shortage tidak otomatis diberi label anomali.
2. **Impact assessment:** suplai eligible by date, pesanan/komitmen berisiko, kemungkinan biaya/jadwal.
3. **Alternative plans:** A/B/C, setiap tindakan konkret, biaya/konsekuensi, feasibility, risiko residual.
4. **Trigger/approval:** kapan rencana valid untuk dijalankan dan siapa otorisasinya.
5. **Execution/monitoring:** transaksi yang diajukan, konfirmasi ERP, hasil pengiriman, alasan re-plan.

### 10.2 Contoh keluaran terstruktur (skematis)

```json
{
  "plan_id": "SF-DEMO-001",
  "sku_id": "WATERMELON-F1-SKU-001",
  "data_snapshot_at": "2026-10-10T09:00:00+07:00",
  "risk_type": "forecast_production_shortfall",
  "supply": {
    "qa_released_now": 600,
    "future_output_forecast_not_released": 250,
    "total_projected_if_released_on_time": 850
  },
  "demand_until_horizon": 1000,
  "projected_unmet_units_if_forecast_realized": 150,
  "scenario_status": "contingent_not_executable",
  "alternatives": [
    {"name":"Plan A", "action":"maintain_current_allocation", "high_priority_unmet":150},
    {"name":"Plan B", "action":"propose_reallocation_if_allowed", "high_priority_unmet":0, "flexible_order_unmet":150}
  ],
  "requires": ["updated_QA_release", "real_time_ATP_check", "order_flexibility_approval"],
  "approval_status": "pending",
  "transaction_status": "not_submitted"
}
```

**Penting:** data yang benar-benar disimpan berada di database/software/ERP, bukan memori chat. Sampel JSON adalah kontrak ilustratif, bukan bukti endpoint ERP sudah tersedia.

### 10.3 Tiga tingkat penerapan yang telah disepakati

- **Level 1 — Advisory:** ekspor rencana dan status risiko; tidak mengubah inventori. **Target demo awal.**
- **Level 2 — Approval-based execution:** kirim request yang disetujui melalui interface resmi; rekonsiliasi keberhasilan. **Target implementasi nyata jika akses tersedia.**
- **Level 3 — Controlled automation:** kemungkinan tahap lanjut, **bukan** komitmen MVP, hanya atas otorisasi dan tata kelola perusahaan.

**Aturan stok:** `on-hand` tidak otomatis turun saat alokasi direncanakan. Reservasi yang sudah diterima sistem mengubah reserved/ATP; stok fisik turun hanya saat transaksi barang keluar dicatat resmi.

---

## 11. Metrik penilaian teknis dan nilai bisnis

| Kelompok | KPI | Cara menafsirkan |
|---|---|---|
| Deteksi | Precision/recall gangguan ketersediaan | Alarm yang benar vs salah; bukan akurasi stockout secara otomatis |
| Waktu | Detection lead time | Seberapa dini risiko dikenali sebelum tenggat tindakan |
| Prediksi | MAE/RMSE output atau kualitas interval jika ada data | Jangan pakai hasil produksi masa depan sebagai input keputusan historis |
| Dampak | Projected unmet demand by SKU/date | Gap yang relevan terhadap komitmen, bukan stok agregat saja |
| Mitigasi | Weighted unmet demand | Tingkat kerugian pelayanan menurut bobot kebijakan yang sah |
| Mitigasi | On-time fulfillment rate | Pelayanan sesuai deadline yang realistis |
| Biaya | Incremental recovery cost | Menghindari solusi yang menukar kerugian kecil dengan biaya besar |
| Validitas | Constraint violations = 0 | QA, pesanan terkunci, tanggal, kapasitas, kuantitas |
| Proses | Planning response time | Waktu untuk membuat/mengkaji plan dibanding baseline |
| Eksekusi | Approved/submitted/confirmed/failure rate | Membedakan usulan dari perubahan yang benar-benar terjadi |

**Baseline uji:** rencana statis saat ini, *first-come-first-served* jika relevan, prioritas statis, kemudian optimizer. Uji tambahan dengan/tanpa sinyal lapangan/penilaian Jev hanya jika data memang mendukung dan bukan pergeseran scope.

**Klaim nilai bisnis:** pada tahap konsep kita dapat menyatakan *potensi* mengurangi dampak gangguan, tetapi tidak dapat menetapkan penghematan aktual, persentase penurunan stockout, atau uplift pendapatan tanpa data dan pembandingan yang valid.

---

## 12. Risiko dan kontrol yang sudah melekat pada scope

| Risiko | Potensi kegagalan | Kontrol/desain dalam konsep terkunci |
|---|---|---|
| Data produksi berbeda dari hasil akhir | False trigger / plan prematur | Simpan waktu snapshot, status forecast, validasi ulang sebelum eksekusi |
| Incoming belum lolos QA | Mengkomit stok yang tidak layak | Status *conditional* dan larangan menggunakan sebagai ATP pasti |
| Pesanan terkunci | Mitigasi melanggar kontrak | Hard constraint dan approval |
| Stok berubah saat approval | Double booking | Recheck stok real-time dan transaksi atomic di sistem pemilik data |
| Interpretasi Jev salah | Klasifikasi gangguan keliru | Jadikan opsional, pengujian label ahli, aturan eskalasi, human review |
| Event kemacetan salah/terlambat | ETA keliru | Sumber/timestamp/validitas event; bukan mempercayai semua event tanpa verifikasi |
| ERP tak punya akses tulis | Plan tidak bisa dieksekusi otomatis | Advisory mode tetap dapat bekerja; jangan mengklaim eksekusi ERP tersedia |
| Tidak ada tindakan feasible | Optimizer mengusulkan tindakan palsu | *Infeasible* sebagai output sah, eskalasi manusia |
| Software incumbent punya fungsi setara | Kebaruan tidak terbukti | Nyatakan sebagai *unverified novelty*, bukan klaim *first-ever* |
| Data perusahaan sensitif | Risiko privasi dan komersial | Akses terbatas, persetujuan pemilik data, hindari transfer ke API model tanpa izin |

---

## 13. SWOT konsep yang dikunci

**Strengths:** menyatukan peringatan pasokan dan mitigasi yang dapat diperiksa; alur jelas dari lot ke komitmen pesanan; software mandiri dengan model AI yang dapat diganti; constraint/approval mengurangi keputusan tidak valid.  
**Weaknesses:** kelengkapan data historis dan integrasi lintas divisi belum terverifikasi; nilai forecasting/semantik bergantung data; demo simulasi tidak membuktikan hasil industri.  
**Opportunities:** pemanfaatan data digital operasi perusahaan dan peningkatan kualitas keputusan saat ada gangguan produksi/incoming/QA.  
**Threats:** kemampuan serupa mungkin sudah ada dalam sistem enterprise; pembatasan data/ERP; perubahan kebijakan dan rigiditas kontrak; biaya dan tata kelola integrasi.

---

## 14. Evaluasi berdasarkan rubrik resmi PMIA 2026

**Sumber rubrik:** *GUIDELINES PMIA 2026*, halaman 5: kelayakan dan relevansi **30%**, orisinalitas dan kreativitas **30%**, inovasi dan potensi dampak **40%**. Ini hanya tiga parameter penilaian resmi tahap ide/gagasan; perspektif penilai berikut adalah simulasi kritis, **bukan** nilai panitia. Perhitungan: `total = (score_1/5 × 30) + (score_2/5 × 30) + (score_3/5 × 40)`.

### 14.1 Persona A — Manajemen/eksekutif EWINDO (simulasi)

| Parameter resmi | Bobot | Skor /5 | Kontribusi /100 | Dasar penilaian |
|---|---:|---:|---:|---|
| Kelayakan & relevansi | 30% | **3,2** | **19,2** | Sangat berhubungan dengan continuity dan komitmen pelanggan; tetapi akses data, fleksibilitas order, pemilik keputusan, serta kesiapan ERP belum dibuktikan. |
| Orisinalitas & kreativitas | 30% | **3,0** | **18,0** | Integrasi detect–impact–mitigate menarik; fungsi forecast, ERP, dan supply planning bisa sudah ada. Perbedaan fungsional perlu dibandingkan. |
| Inovasi & potensi dampak | 40% | **4,2** | **33,6** | Potensi melindungi komitmen penting dan mempercepat respons; besarnya nilai finansial belum dapat dihitung. |
| **TOTAL** | **100%** | | **70,8 /100** | **Status: menarik sebagai pilot, belum layak klaim enterprise roll-out.** |

**Keberatan kunci manajemen:** berapa kerugian *baseline* sebenarnya, siapa yang boleh mengubah alokasi, dan apakah platform yang ada belum mengerjakan ini?  
**Keputusan hipotetis:** *conditional interest*; minta demonstrasi konkret satu SKU dengan aturan bisnis yang sah.

### 14.2 Persona B — Systems/optimization engineer (simulasi)

| Parameter resmi | Bobot | Skor /5 | Kontribusi /100 | Dasar penilaian |
|---|---:|---:|---:|---|
| Kelayakan & relevansi | 30% | **2,6** | **15,6** | Konsep dapat dibangun secara modular; risiko terbesar adalah kualitas dan sinkronisasi data, temporal constraints, QA gating, transaction race, integrasi sistem. |
| Orisinalitas & kreativitas | 30% | **3,4** | **20,4** | Risk propagation dengan executable contingent plan lebih kuat daripada alarm biasa, tetapi solver/forecasting sendiri metode mapan. |
| Inovasi & potensi dampak | 40% | **3,8** | **30,4** | Engineering value tinggi jika dapat dibuktikan mengalahkan static allocation pada skenario realistis; belum ada bukti hasil lapangan. |
| **TOTAL** | **100%** | | **66,4 /100** | **Status: MVP advisory feasible; enterprise execution high-risk.** |

**Keberatan kunci engineer:** apakah problem dapat dirumuskan tanpa data bocor masa depan, dan apakah Plan B tetap feasible saat incoming tidak lolos QA atau reserved stock berubah?  
**Keputusan hipotetis:** terima *proof of concept* dengan constraint dan baseline uji; tolak klaim eksekusi otomatis tanpa kontrol transaksi.

### 14.3 Persona C — Orang awam/nonteknis (simulasi persepsi)

| Parameter resmi | Bobot | Skor /5 | Kontribusi /100 | Dasar penilaian |
|---|---:|---:|---:|---|
| Kelayakan & relevansi | 30% | **3,4** | **20,4** | Masalah keterlambatan/kehabisan stok mudah dimengerti, tetapi tahapan QA, ATP, dan otorisasi tidak intuitif. |
| Orisinalitas & kreativitas | 30% | **4,3** | **25,8** | “AI menyiapkan Plan B sebelum barang kurang” terdengar segar tanpa harus memahami software incumbent. Skor persepsi, bukan bukti kebaruan. |
| Inovasi & potensi dampak | 40% | **4,4** | **35,2** | Dampaknya mudah dibayangkan (pelanggan prioritas terlindungi), tetapi belum memahami batas realokasi tidak menambah stok. |
| **TOTAL** | **100%** | | **81,4 /100** | **Status: sangat komunikatif, berisiko overpromise jika tak dijelaskan batasnya.** |

**Keberatan kunci orang awam:** “Kalau stok tetap kurang, apakah AI cuma memilih siapa yang tidak dapat barang?”  
**Keputusan hipotetis:** memahami ide setelah melihat ilustrasi angka, butuh penegasan manfaat bersih dan batas etis/operasional.

### 14.4 Ringkasan tiga lensa

| Persona | Kelayakan 30 | Orisinalitas 30 | Dampak 40 | Total |
|---|---:|---:|---:|---:|
| Eksekutif EWINDO | 19,2 | 18,0 | 33,6 | **70,8** |
| Engineer | 15,6 | 20,4 | 30,4 | **66,4** |
| Orang awam | 20,4 | 25,8 | 35,2 | **81,4** |

**Makna perbedaan:** skor awam lebih tinggi bukan karena produk lebih layak secara teknis, melainkan karena manfaat dan cerita Plan B mudah dipahami. Engineer paling berhati-hati soal kelayakan data, constraint, serta eksekusi; manajemen paling sensitif terhadap nilai bisnis dan duplikasi fungsi existing. Tidak ada ambang kelulusan resmi yang tercantum dalam dokumen; angka-angka ini tidak dapat digunakan untuk memperkirakan probabilitas menang.

### 14.5 Kepatuhan dokumen dan syarat tambahan (bukan skor keempat)

| Persyaratan resmi | Status konsep saat ini |
|---|---|
| Kategori Business & Technology dan relevansi proses EWINDO | **Sesuai secara konseptual**, implementasi aktual belum dibuktikan |
| Pilih satu topik tantangan | **Belum final administratif:** Precision Farming dipilih sementara; jika hanya modul supply, relevansi Supply Chain lebih literal |
| Karya orisinal dan belum didaftarkan pada kompetisi lain | **Belum dapat diverifikasi oleh reviewer** |
| Abstrak tahap awal maks. 1 halaman | **Belum diuji:** README ini bukan abstrak |
| Abstrak berbahasa Indonesia, TNR 11, margin 3 cm, judul 14, metadata 12/10 | **Belum diuji:** perlu dieksekusi saat penulisan abstrak, tidak mengubah ide |
| Abstrak mencakup background, problem, method, solution, expected impact, SWOT, >=4 keywords | **Bahan tersedia di README, belum diformat sebagai abstrak** |
| Proposal konsisten dengan abstrak terpilih | **Harus dijaga**, khususnya jangan menjanjikan auto-execution sebelum memiliki izin/integrasi |
| Proposal maksimal 20 halaman termasuk bagian awal/pustaka/CV | **Belum relevan untuk README; penting pada tahap selanjutnya** |

**Sumber administratif:** *GUIDELINES PMIA 2026* halaman 2–3 (topik), halaman 5 (rubrik), halaman 6 (abstrak), halaman 7–8 (proposal/final). Guidebook menyatakan maksimal satu halaman untuk abstrak ide awal; batas 400 kata berlaku pada **abstrak proposal**, bukan dinyatakan sebagai batas kata untuk abstrak seleksi awal.

---

## 15. Kesimpulan evaluator tanpa menambah ruang lingkup

1. **Konsep layak dipertahankan dalam bentuk terkunci.** Masalah, pengguna, alur, serta output cukup jelas: *availability anomaly/event -> order impact -> precomputed mitigation plan -> conditional, approved action -> verified outcome*.
2. **Nilai jual terkuat bukan nama model AI.** Nilai jualnya adalah kecepatan dan kualitas perubahan dari informasi risiko menjadi *contingency plan* yang feasible dan dapat diuji.
3. **Kelemahan penentu bukan kurang fitur.** Yang belum ada adalah bukti data, fleksibilitas operasi, baseline kinerja saat ini, dan pembeda terhadap software perusahaan.
4. **Batas utama tetap:** anomaly detection pada availability benih; konteks eksternal dapat memicu penilaian ulang; optimasi hanya pemulihan pasokan/pemenuhan; approval sebelum transaksi resmi.
5. **Tidak ada angka manfaat nyata yang dapat disimpulkan saat ini.** Skor PMIA tiga persona adalah simulasi penilaian, bukan penilaian resmi atau validasi ekonomis.

---

## 16. Rujukan dan tingkat kepastian informasi

### 16.1 Referensi primer yang diberikan pengguna

- PT East West Seed Indonesia. (2026). **GUIDELINES PMIA 2026**. Dokumen PDF 8 halaman, terutama halaman 2–3 (kategori/topik), halaman 5 (rubrik), halaman 6 (pedoman abstrak), halaman 7 (proposal). Dibaca dari file yang diunggah ke percakapan.

### 16.2 Sumber konsep

- Hasil diskusi tim dengan asisten mengenai **SeedFlow Intelligence** yang di-*freeze* pada 10 Oktober 2026. Nama, scope, peran Jev, workflow, pilihan mitigasi, dan batas sistem berasal dari rancangan konseptual bersama, **bukan** dari dokumen resmi EWINDO.

### 16.3 Fakta vs asumsi

- **Didukung guidebook:** kategori dan topik, bobot penilaian, substansi/format abstrak dan proposal.
- **Definisi desain disepakati:** pemisahan anomali availability vs event eksternal, model-agnostic, plan A/B/C, approval, action-plan output.
- **Asumsi yang belum divalidasi:** akses/struktur data EWINDO, realitas bottleneck, fleksibilitas order, biaya, alur transaksi ERP, manfaat finansial aktual, performa Jev dan model predictive pada data perusahaan.

**Konsep dibekukan. Dokumen ini merekam keputusan yang telah ada; bukan proposal perluasan fitur.** Bagian selanjutnya adalah klarifikasi pelaksanaan dan lampiran pengiriman ke reviewer, bukan revisi scope.


---

## 17. Addendum klarifikasi Q&A — detail implementasi tanpa perubahan konsep

**Status bagian ini:** penjabaran dari keputusan yang sudah disetujui. Tidak menambah lini deteksi, fitur optimasi baru, atau kewenangan otomatis baru. Semua contoh adalah hipotetis dan bukan data/aturan resmi EWINDO.

### 17.1 Definisi ketat: anomali, deviasi rencana, insiden, risiko, dan dampak

| Istilah | Definisi operasional | Contoh | Konsekuensi dalam SeedFlow |
|---|---|---|---|
| **Anomali statistik/kontekstual** | Pola observasi berbeda secara signifikan dari perilaku yang diharapkan pada **konteks yang sebanding** (misalnya SKU/varietas, musim, lokasi, fase, waktu). | Progres perkembangan suatu lot berada jauh di luar pola historis lot yang sebanding walau hasil panen belum diketahui. | Dapat menghasilkan `anomaly_record` untuk verifikasi serta penilaian risiko. |
| **Deviasi dari rencana** | Perbedaan nilai aktual/proyeksi dari target administratif, yang **belum tentu anomali**. | Rencana 1.000 unit, forecast terbaru 850 unit. | Masuk perhitungan supply gap; baru disebut anomali bila melampaui ekspektasi pola yang relevan. |
| **Insiden/event terkonfirmasi** | Kejadian yang dilaporkan atau diverifikasi sumber operasional. | Produksi suatu lokasi dihentikan karena bencana; kendaraan terlambat. | Lewat event ingestion → impact reassessment, tidak dipaksa melewati model anomali. |
| **Supply risk** | Kemungkinan tidak tersedia stok eligible, pada SKU, kuantitas, lokasi, dan waktu yang diperlukan. | Order jatuh tempo sebelum incoming sempat selesai QA. | Menjadi dasar kontingensi meskipun tidak ada anomali statistik. |
| **Business impact** | Konsekuensi pada komitmen, layanan, biaya, atau keterlambatan yang relevan. | Sejumlah pesanan terancam terlambat atau harus dinegosiasi ulang. | Dievaluasi dalam impact propagation dan plan comparison. |

**Dua contoh pembeda:** (a) produksi sangat tidak biasa tetapi cadangan mencukupi: **anomali ada, shortage belum tentu ada**; (b) produksi normal tetapi permintaan biasa melebihi pasokan yang sudah direncanakan: **shortage bisa ada tanpa anomali**. Karena itu, contoh kekurangan stok di §9 adalah **contoh risiko dan mitigasi**, bukan pembuktian kinerja anomaly detector.

**Data minimum deteksi yang sahih:** observasi bertimestamp, baseline/ekspektasi yang berasal dari konteks sebanding, satuan benar, versi model/aturan, skor deviasi dan mekanisme verifikasi. `anomaly_score` tidak otomatis dapat dibaca sebagai probabilitas gagal produksi. Model yang dipakai belum diputuskan; rule-based threshold terhadap komitmen boleh menjadi *business trigger*, tetapi bukan klaim implementasi model anomaly detection yang canggih.

**Urutan keputusan:** observasi tidak biasa → periksa validitas data dan konteks → estimasi konsekuensi supply → hanya jika material, buat kontingensi. Event operasional terkonfirmasi bisa masuk langsung ke penilaian konsekuensi. Tidak semua deteksi membutuhkan Plan B.

### 17.2 Kasus overproduction dan kapasitas gudang

- **Overproduction** = output melebihi rencana/kebutuhan; **overstock** = inventori melampaui kebijakan stok; **warehouse overload** = kebutuhan kapasitas penyimpanan melebihi kapasitas yang aman/tersedia. Ketiganya tidak sinonim dan tidak selalu anomali.
- Contoh hipotetis: kapasitas setara 1.200 unit, terisi 900, incoming 500; kebutuhan ruang dapat melebihi kapasitas setara **200 unit**, dengan asumsi unit kapasitas sama, periode incoming sama, tidak ada ruang yang dibebaskan, serta semua barang membutuhkan ruang sejenis. Penilaian gudang nyata juga mempertimbangkan kondisi, segregasi lot, dan volume.
- Dalam scope locked, **produksi/incoming yang menyimpang** dapat menjadi sinyal; **kapasitas gudang terlampaui** dinilai sebagai dampak. Sistem dapat mengevaluasi penyesuaian supply allocation / pemenuhan yang memang diperbolehkan jika berdampak pada availability, **bukan** menjalankan warehouse layout optimization, menyewa gudang, melepas QA, atau membuang benih secara otomatis.
- Jika tidak ada mitigasi feasible sesuai wewenang SeedFlow: keluarkan status **`infeasible / needs_escalation`** ke manajemen gudang/supply planner. Mengakui keterbatasan sistem adalah hasil yang valid.

### 17.3 Kasus lokasi produksi terdampak bencana, kebijakan, atau transportasi

- **Kejadian produksi terhenti di Wilayah A** biasanya masuk sebagai *confirmed external/operational event* setelah validasi petugas; bukan harus ditangkap AI secara statistik.
- Event dihubungkan ke lot yang terdampak → revisi *available-date/quantity* proyeksi SKU → penilaian pesanan yang bergantung pada pasokan itu → rencana mitigasi alokasi atau penyesuaian pemenuhan yang feasible.
- **Jangan** otomatis menghentikan **semua penjualan dan pengiriman kepada pelanggan di Wilayah A**. Wilayah sumber produksi berbeda dari wilayah distribusi; pesanan pelanggan mungkin bisa dipenuhi dari sumber lain. Keputusan penghentian operasi, larangan pengiriman, status kebijakan/regulasi, dan tindakan keselamatan hanya berasal dari pihak berwenang atau kebijakan terverifikasi.
- **Kemacetan/ETA berubah** adalah *contextual event*, bukan anomaly detector utama. Dampaknya mungkin berupa keterlambatan atau biaya tambahan **tanpa mengurangi stok fisik**. Tidak ada prediksi lalu lintas ataupun vehicle routing optimizer dalam MVP.
- **Scope analisis** boleh menyebut lini terdampak (produksi, penerimaan, QA, processing, inventory, fulfillment, sales), sedangkan **scope kontrol** tetap hanya mitigasi availability dan pemenuhan yang telah disetujui. *Dapat melihat dampak* ≠ *berwenang mengubah semua proses*.

### 17.4 Pembagian peran model AI vs perhitungan dan solver

| Bagian | Fungsi | Kandidat metode (belum dipilih secara empiris) | Tidak boleh diklaim |
|---|---|---|---|
| Contextual anomaly detection | Mengidentifikasi pola pasokan/progres yang tidak lazim relatif terhadap ekspektasi yang sebanding. | Model residual forecasting kontekstual atau Isolation Forest jika cocok dengan data. | Forecast rencana turun = otomatis anomali. |
| Quantitative risk prediction | Memperkirakan jumlah/waktu output dan ketidakpastiannya. | Model statistik, XGBoost/LightGBM, atau metode lain setelah benchmarking. | Interval buatan adalah probabilitas terkalibrasi. |
| Optional semantic interpretation | Mengkategorikan laporan teks lapangan dan kebutuhan verifikasi. | **Jev (TypeSafe AI)**; model bahasa seperti GPT **hanya kandidat adapter** bila memang diperlukan dan diizinkan. | LLM/Jev menghitung optimasi stok atau menggantikan QA/ERP. |
| Impact propagation | Menghitung relasi lot–SKU–QA–tanggal–order serta konsekuensi. | Data/process model dan business logic deterministik, dengan input ketidakpastian dari predictor. | Semua hubungan dependensi perlu GNN/LLM. |
| Mitigation optimization | Membandingkan Plan A/B/C yang memenuhi batasan. | Linear/Mixed-Integer Linear Programming atau constraint optimization sesuai formulasi. | Solver adalah model generatif atau bisa menciptakan stok. |
| Execution and authorization | Memastikan plan boleh diaktifkan dan status transaksi terverifikasi. | Approval workflow, aturan bisnis, ERP transaction/acknowledgement. | Persetujuan berarti perubahan fisik stok sudah berhasil. |

**Model-agnostic** berarti antarmuka prediksi/output didefinisikan jelas dan engine tidak melekat pada satu vendor, **bukan** berarti model dapat ditukar tanpa validasi kualitas. **Jev tidak sama dengan JEPA**; JEPA bukan model yang dimaksud pengguna. Tidak ada komitmen melatih GPT, Jev, GAN, GNN, atau *foundation model* baru. Jika tidak ada laporan teks relevan, Jev tidak perlu dipanggil.

**Data kontrak prediksi ilustratif:** `sku_id`, `lot_id`, `prediction_at`, `available_by`, `predicted_quantity`, `uncertainty_descriptor`, `qa_release_assumption`, `model_version`. Angka estimasi belum otomatis menjadi kuantitas yang boleh dicatat sebagai ATP.

### 17.5 Bentuk deliverable: web app dan action card seperti Jira (bukan Jira baru)

**Bentuk produk:** web app mandiri; antarmuka dibagi secara konseptual menjadi **Risk Overview → Impact Analysis → Contingency Comparison → Execution & History**. Ini adalah penyajian fungsi V1.0 yang sudah disepakati, bukan perluasan produk. Hasil analisis harus dapat ditelusuri kembali ke data snapshot sumber.

**Output bisnis utama:** satu objek terstruktur **Adaptive Contingency & Mitigation Action Plan**, bukan jawaban AI dalam bentuk paragraf. Rencana memuat: identitas gangguan/risiko, lot/SKU, dampak pelanggan/jadwal, alternatif A/B/C, perubahan alokasi yang disarankan, risiko residu, *trigger*, prasyarat QA dan inventory, *owner/PIC*, status persetujuan, serta status eksekusi/konfirmasi.

**Action card contoh hipotetis (representasi, bukan tiket Jira riil):**

```yaml
action_id: ACT-DEMO-024
related_anomaly_id: ANM-DEMO-001
related_plan_id: SF-DEMO-001
sku_id: SKU-001
title: Review approved-supply reallocation
assigned_role: Supply Planner
proposed_action: Reallocate only unlocked, QA-eligible supply
approval_owner: Authorized Operations Approver
trigger: Material supply-at-risk and action window reached
status: pending_approval
execution_mode: advisory_mvp  # tidak melakukan perubahan ERP
requires_revalidation: [latest_atp, qa_release, order_lock, dates]
expected_output: Approved plan or documented rejection/escalation
```

**Pelaksana menurut jenis tugas:** AI/predictor mengestimasi kondisi; optimizer memilih *candidate plan* secara matematis; manusia melakukan verifikasi dan otorisasi; **MVP advisory** menyerahkan eksekusi operasional kepada staf melalui sistem resminya. **Integrasi Level 2 (jika disetujui)** boleh mengirim request reservasi/alokasi terotorisasi ke ERP, dengan hasil `submitted`, `confirmed`, atau `failed`; tugas fisik (picking/pengiriman/koordinasi pelanggan) tetap manusia/sistem operasional resmi. **Tidak ada otonomi AI untuk menghapus atau mengurangi stok fisik**.

**Contoh life cycle plan/action:** `detected_or_event_received → assessed → proposed → pending_approval → approved/rejected → submitted_if_integrated → confirmed/failed → monitored/closed`. Ini rangkuman *status konseptual*; tidak mengharuskan sistem mengeksekusi tahapan yang belum diberi integrasi. Revalidasi data terbaru diperlukan saat pengajuan dan sebelum transaksi, karena stok dapat berubah setelah perhitungan plan.

**Perbedaan angka stok:** `on_hand` = fisik/catatan stok, `reserved` = telah dikomitmenkan, `ATP` = eligible yang masih dapat dijanjikan menurut aturan. Rekomendasi alokasi tidak mengurangi `on_hand`; reservasi resmi dapat mengurangi ATP; pengeluaran fisik mengikuti transaksi inventory resmi.

### 17.6 Data yang disimpan: lokasi, pemilik, jejak audit, dan retraining

**Prinsip tata kelola:** data operasional resmi tetap mengacu pada *system of record* perusahaan (ERP, QA, inventori, produksi). SeedFlow menyimpan **snapshot bertimestamp dan referensi seperlunya** serta catatan hasil prosesnya sendiri; tidak otomatis menyalin seluruh database EWINDO. Deployment di infrastruktur yang diizinkan; tidak ada kewajiban memakai cloud publik maupun menyimpan data di ChatGPT. Transfer informasi sensitif ke API eksternal mensyaratkan izin dan kontrol akses.

| Rekaman yang disimpan | Kunci/isi utama | Manfaat |
|---|---|---|
| `operational_snapshot` | snapshot ID, sumber data, waktu, versi, SKU/lot, quantity, status QA, order/ETA relevan | Rekonstruksi keputusan sesuai informasi saat itu; hindari look-ahead bias. |
| `anomaly_record` | ID, jenis anomali, waktu, observed/expected/context, skor, versi model, **validated_label** bila tersedia | Audit false positives dan evaluasi detector. |
| `external_event_record` | Event ID, jenis, waktu sumber, bukti/validasi, area/lot/shipment terkait | Bedakan gangguan nyata dari anomali yang diprediksi. |
| `risk_impact_record` | Risk ID, linked anomaly/event, affected SKU/order, deadline, consequence estimate, assumptions | Jelaskan sebab hubungan risiko–komitmen. |
| `contingency_plan` | Plan ID, alternatif, constraint/parameter version, trade-off, trigger, outcome expected | Bandingkan dan reproduksi hasil solver. |
| `action_approval_log` | PIC, approver, status, komentar/alasan, waktu, data version | Audit akuntabilitas dan wewenang. |
| `execution_outcome` | ERP request ID bila ada, acknowledgement, shipped/delivered statuses, aktual biaya/layanan | Memisahkan rencana dari realisasi. |
| `model_evaluation_log` | dataset/label version, model version, metric, evaluasi bias/data drift, keputusan update | Memutuskan apakah model perlu diperbaiki. |

**Tidak semua kejadian yang tersimpan menjadi label pelatihan.** Rangkaian pemanfaatannya:

1. **Record:** simpan observasi, prediksi, versi model, tindakan, approval, dan hasil aktual.
2. **Validate:** petugas/domain expert menilai benar-salahnya anomali dan konteks dampaknya; kejadian terkonfirmasi tidak diberi label anomali hanya karena muncul di log.
3. **Evaluate:** ukur precision/recall, alarm palsu, forecast error, outcome plan, kecepatan keputusan, dan constraint violations dibanding baseline.
4. **Retrain only when justified:** bila data historis tervalidasi cukup, kebijakan data mengizinkan, serta model pengganti lolos *offline evaluation* dan persetujuan. Tidak ada online auto-training per anomali.

**Pembedaan tambahan yang krusial:** jika Plan B sukses mencegah keterlambatan, hasil aktual tepat waktu **tidak otomatis berarti prediksi risiko awal salah**. Perlu log tindakan dan baseline/counterfactual yang kredibel untuk menilai manfaat intervensi. Jev/GPT eksternal tidak otomatis mendapat training ulang dari record ini; pengubahan model vendor mengikuti kapabilitas dan izin yang tersedia. Solver deterministik **tidak memerlukan retraining**; yang dinilai adalah parameter, objective, constraint, dan kualitas rencana.

### 17.7 Batas klaim dan status verifikasi setelah klarifikasi

- Anomali statistik ≠ deviasi target ≠ stok kurang ≠ event terkonfirmasi; masing-masing harus diberi status/tipe yang berbeda di penjelasan maupun implementasi.
- Output MVP adalah **rencana tindakan yang diaudit dan dijalankan oleh manusia**; API ERP dan transaksi otomatis berizin adalah kemungkinan **Level 2**, bukan fakta implementasi saat ini.
- Menganalisis dampak lintas divisi **tidak memberikan kuasa mengoptimalkan atau menghentikan seluruh divisi**.
- Tidak boleh mengklaim deteksi anomali akurat, manfaat finansial aktual, akses database EWINDO, approval real-time, ataupun kapabilitas vendor tertentu tanpa pembuktian.
- **Rubrik dan skor di §14 tidak diubah** oleh addendum. Evaluasi masih bersifat simulasi tiga persona berdasarkan guidebook.

---

## 18. Prompt serah-terima untuk Astra / Codex — audit independen atas dokumen LOCKED

> **Cara memakai:** Berikan file README ini **bersama** `GUIDELINES PMIA 2026.pdf` kepada Astra (atau reviewer berbasis Codex). Salin prompt berikut. Reviewer boleh **mengusulkan koreksi/pemolesan dan mencatat ide opsional secara terpisah**, tetapi **jangan menerapkan perubahan konsep/scope/fungsi secara otomatis**. Jika PDF tidak tersedia, reviewer harus secara tegas menyatakan verifikasi administratif belum dapat dilakukan penuh.

```text
Peranmu: reviewer independen untuk kompetisi Panah Merah Innovation Award (PMIA) 2026, bertindak sekaligus sebagai (1) eksekutif/operasional perusahaan perbenihan, (2) systems & optimization engineer, dan (3) pembaca awam nonteknis yang cermat. Lakukan kritik tajam, bukan validasi yang hanya menyenangkan penyusun.

INPUT WAJIB:
A. README_SeedFlow_Intelligence_PMIA2026.md (seluruhnya, termasuk klarifikasi Q&A dan draf abstrak paling akhir).
B. GUIDELINES PMIA 2026.pdf (rubrik dan persyaratan asli).

BATAS NON-NEGOTIABLE:
- Konsep SeedFlow Intelligence V1.0 sudah LOCKED. Jangan melakukan brainstorming solusi alternatif, perluasan fitur, penambahan domain anomaly detector, pengubahan jenis keputusan mitigasi, atau mengubah README secara langsung.
- Primary detection: pola yang tidak lazim terkait availability benih (produksi, incoming, QA/eligibility, stok). Kekurangan stok yang jelas atau insiden terkonfirmasi tidak otomatis berarti anomaly statistik.
- External events (macet, ETA, bencana, perubahan demand) dapat masuk sebagai konteks/event untuk impact reassessment, bukan lini anomaly detector terpisah.
- Impact propagation dapat lintas lini, tetapi optimizer hanya menangani supply reallocation dan fulfillment adjustment yang diizinkan.
- Output utama adalah Adaptive Contingency & Mitigation Action Plan dengan approval manusia; MVP advisory. Tidak ada pengurangan stok fisik otomatis atau ERP execution tanpa persetujuan dan integrasi resmi.
- Software mandiri dan model-agnostic; Jev dari TypeSafe AI HANYA kandidat opsional untuk interpretasi semantik, BUKAN JEPA, bukan solver, bukan syarat seluruh perhitungan.
- Angka demo, score reviewer, biaya, forecast, dan efek bisnis hipotetis bukan fakta EWINDO.

TUGAS REVIEW:
1. Ringkas konsep LOCKED dalam maksimal 150 kata dan identifikasi satu tujuan bisnis, input utama, jalur data/event, pemicu, output action, dan batas kewenangan.
2. Buat audit konsistensi internal per bagian README: anomali vs shortage; forecast vs QA-released/ATP; projected vs executable plan; advice vs ERP transaction; sumber kebenaran vs snapshot; biaya/ETA; overproduction dan disaster context.
3. Uji formulasi engineering: dependensi lot→SKU→order, timestamp, nonanticipativity, QA hard constraints, order locks, race conditions, fallback saat event/AI salah, auditability, data security, risiko retraining dari data tidak tervalidasi. Jangan mengarang data atau SOP EWINDO.
4. Nilai menurut ketiga parameter guidebook tahap ide: kelayakan & relevansi (30%), orisinalitas & kreativitas (30%), inovasi & potensi dampak (40%). Beri skor 1–5 per parameter untuk masing-masing persona, hitung kontribusi dan total /100, alasan, serta bandingkan dengan skor historis di README (jelaskan alasan bila berbeda). Jangan mengklaim sebagai skor juri resmi.
5. Audit kepatuhan abstrak ide awal: bahasa Indonesia, paling banyak satu halaman (kelayakan diperkirakan jika belum dirender), TNR, margin, identitas, minimal 4 kata kunci, dan isi background/problem/method/solution/expected impact/SWOT. Bedakan ketentuan abstrak ide awal dari abstrak proposal maksimum 400 kata.
6. Review draf abstrak paling akhir: kejelasan, kebaruan yang jujur, klaim yang bisa dibuktikan, konsistensi dengan scope dan potensi keberatan juri. Jika perlu perbaikan redaksional, berikan revisi alternatif TERPISAH tanpa mengubah konsep; tunjukkan kalimat yang harus diganti dan alasannya.
7. Bedakan tiga kelompok: (A) kesalahan fakta/inkonsistensi yang WAJIB diperbaiki tanpa mengubah ide; (B) kekurangan bukti/validasi yang masih terbuka; (C) saran di luar scope yang hanya boleh dicatat sebagai OPTIONAL/REQUIRES USER APPROVAL—jangan eksekusi C.
8. Buat verdict GO / CONDITIONAL GO / NO-GO untuk tahap ide, dengan 3–5 alasan yang dapat diuji dan prioritas severity Critical/High/Medium/Low.

FORMAT OUTPUT:
- Executive verdict (maksimal 200 kata)
- Tabel isu dengan kolom: severity, lokasi README, masalah, bukti, konsekuensi, perbaikan dalam scope
- Tabel penilaian 3 persona × 3 parameter berbobot dengan perhitungan eksplisit
- Audit kepatuhan guidebook (sertakan halaman PDF jika tersedia)
- Review abstrak dan usulan polishing terpisah
- Daftar pertanyaan yang belum dapat dijawab dengan data saat ini
- Daftar optional suggestions (jika ada), tandai memerlukan persetujuan pengguna

Dilarang menyamakan istilah 'Jev' dengan 'JEPA', mengarang angka keberhasilan implementasi, atau menyatakan integrasi sistem internal EWINDO telah terjadi jika belum ada bukti. Jika informasi dari sumber tidak cukup, tulis 'belum dapat diverifikasi'.
```

---

## 19. Draf abstrak PMIA 2026 — versi diskusi, **belum diajukan**

**Catatan format:** Draf ini untuk seleksi **ide awal**, bukan abstrak proposal. Guidebook menetapkan **maksimal satu halaman**, berbahasa Indonesia, judul TNR 14 bold centered; kategori/topik TNR 12 bold centered; identitas TNR 10 centered; isi TNR 11 justify, spasi tunggal, jarak setelah paragraf 12 pt; margin 3 cm; minimal empat kata kunci. **Susunan akhirnya perlu diuji dalam editor dokumen** setelah identitas tim dimasukkan. Pedoman tidak menetapkan batas 400 kata untuk abstrak tahap ide awal; angka 400 kata berlaku pada tahap abstrak proposal.

### SeedFlow Intelligence: Sistem Kecerdasan Buatan Prediktif–Preskriptif untuk Deteksi Anomali dan Mitigasi Risiko Ketersediaan Benih Hibrida

**Kategori:** Business & Technology Innovation Challenge  
**Topik utama (sementara):** Precision Farming  
**Ketua tim\*:** [Nama Ketua] | **Anggota:** [Nama Anggota] | **Institusi:** [Nama Perguruan Tinggi] | **Dosen Pembimbing:** [Nama Dosen]

**Abstrak**

Ketidakpastian proses produksi, penerimaan, dan kelayakan mutu benih dapat mengubah jumlah serta waktu ketersediaan produk, sehingga berpotensi mengganggu pemenuhan permintaan meskipun perencanaan telah disusun. Tantangan utamanya bukan hanya mengenali penyimpangan, tetapi juga menerjemahkan perubahan kondisi produksi menjadi keputusan mitigasi yang cepat, terukur, dan dapat dilaksanakan. **SeedFlow Intelligence** diusulkan sebagai aplikasi web mandiri berbasis kerangka *predictive–prescriptive AI* untuk menghubungkan risiko ketersediaan benih hibrida dengan perencanaan pasokan. Sistem mengintegrasikan data perkembangan produksi, estimasi output, penerimaan lot, status pengujian mutu, inventori, pesanan, dan jadwal pemenuhan. Deteksi anomali kontekstual ditujukan untuk mengenali pola pasokan yang tidak lazim; gangguan operasional yang telah terkonfirmasi diterima sebagai masukan peristiwa tanpa harus dikategorikan sebagai anomali. Selanjutnya, *impact propagation* memperkirakan SKU, periode, dan komitmen pemesanan yang berisiko, sedangkan *constraint-based optimization* membandingkan alternatif rencana mitigasi berupa realokasi stok yang memenuhi syarat dan penyesuaian pemenuhan yang diizinkan. Luaran utama berupa **Adaptive Contingency & Mitigation Action Plan** yang memuat risiko, dampak, alternatif tindakan, kondisi aktivasi, serta persetujuan manusia sebelum pelaksanaan. Pengujian awal direncanakan menggunakan simulasi satu SKU dan sejumlah lot/pesanan dengan pembandingan terhadap alokasi konvensional. Kekuatan konsep terletak pada keterhubungan prediksi dengan tindakan terstruktur; kelemahannya adalah kebutuhan data dan validasi lintas proses. Peluangnya ialah pemanfaatan informasi operasional yang sudah ada, sedangkan ancamannya meliputi keterbatasan integrasi, rigiditas komitmen, dan kemungkinan tumpang tindih dengan sistem eksisting. Inovasi ini diharapkan mempercepat kesiapan respons dan mengurangi potensi dampak gangguan pasokan tanpa mengesampingkan mutu maupun otorisasi operasional.

**Kata kunci:** deteksi anomali; benih hibrida; kecerdasan buatan prediktif–preskriptif; perencanaan kontingensi; optimasi pasokan; mitigasi risiko.
