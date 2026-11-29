# Air Quality Analysis — Proyek Akhir Dicoding

## Deskripsi

Proyek ini menganalisis dataset kualitas udara PRSA dari 12 stasiun pemantauan di Beijing selama 1 Maret 2013 sampai 28 Februari 2017. Notebook disusun dengan menggunakan **file template `Proyek_Analisis_Data.ipynb` yang disediakan pengguna**, dengan struktur bagian template tetap dipertahankan dan seluruh bagian analisis diisi sesuai dataset.

Analisis utama menjawab dua pertanyaan bisnis SMART: (1) perubahan rata-rata bulanan PM2.5 dan PM10, dan (2) perbandingan rata-rata PM2.5 antarstasiun. Analisis pola per jam, korelasi Pearson, serta binning kuartil menjadi eksplorasi dan analisis tambahan.

## Struktur folder

```text
Air_Quality_Analysis_Submission/
├── dashboard/
│   ├── dashboard.py
│   └── main_data.csv
├── data/
│   ├── PRSA_Data_<station>_20130301-20170228.csv  (12 file asli)
│   └── air_quality_combined_clean.csv
├── notebook.ipynb
├── README.md
├── requirements.txt
└── url.txt
```

## Pertanyaan bisnis

1. Bagaimana perubahan rata-rata konsentrasi PM2.5 dan PM10 per bulan pada 12 stasiun pemantauan di Beijing selama Maret 2013–Februari 2017, serta bulan mana yang mencatat nilai rata-rata tertinggi dan terendah?
2. Stasiun pemantauan mana yang memiliki rata-rata konsentrasi PM2.5 tertinggi dan terendah di antara 12 stasiun selama Maret 2013–Februari 2017, dan berapa selisih rata-ratanya?

Pertanyaan dan penjelasan SMART dicantumkan dalam notebook pada bagian **Menentukan Pertanyaan Bisnis**.

## Isi notebook

Notebook mengikuti urutan template:

1. Menentukan Pertanyaan Bisnis
2. Import Semua Packages/Library yang Digunakan
3. Data Wrangling — Gathering Data
4. Data Wrangling — Assessing Data
5. Data Wrangling — Cleaning Data
6. Exploratory Data Analysis (EDA)
7. Visualization & Explanatory Analysis
8. Analisis Lanjutan (korelasi dan binning kuartil)
9. Conclusion & Recommendation

Notebook sudah dieksekusi dari folder utama proyek. Sebelum pengumpulan, identitas akun Dicoding (email dan ID/username) pada cell pertama perlu diisi.

## Menjalankan notebook

1. Ekstrak ZIP proyek.
2. Buka terminal pada folder utama `Air_Quality_Analysis_Submission`.
3. Buat environment Python (disarankan) dan install dependensi:

   ```bash
   python -m venv .venv
   # Windows: .venv\\Scripts\\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```

4. Jalankan Jupyter:

   ```bash
   jupyter notebook notebook.ipynb
   ```

5. Pilih **Kernel → Restart & Run All**. Notebook membaca 12 CSV asli dari folder `data/`, membangun data bersih, dan memperbarui `data/air_quality_combined_clean.csv` serta `dashboard/main_data.csv`.

Notebook juga dapat dibuka di Google Colab setelah seluruh folder proyek diunggah ke Google Drive dan diekstrak. Pastikan working directory notebook adalah folder proyek yang berisi `data/` dan `dashboard/`.

## Menjalankan dashboard secara lokal

1. Pastikan dependensi sudah terpasang.
2. Masuk ke folder dashboard:

   ```bash
   cd dashboard
   ```

3. Jalankan aplikasi:

   ```bash
   streamlit run dashboard.py
   ```

4. Aplikasi akan tersedia secara lokal, umumnya di `http://localhost:8501`.

Dashboard menyediakan filter stasiun, rentang tanggal, dan jenis polutan; KPI; tren bulanan; perbandingan stasiun; pola per jam; korelasi; distribusi; serta unduhan data sesuai filter.

## Deploy ke Streamlit Community Cloud

Deployment belum dilakukan karena memerlukan akses ke akun dan repository GitHub milik pengguna. Untuk deploy, unggah folder proyek ke repository GitHub, pilih `dashboard/dashboard.py` sebagai main file, pastikan `dashboard/main_data.csv` dan `requirements.txt` tersedia, lalu salin URL aplikasi yang sudah berhasil dipublikasikan ke `url.txt`.

## Catatan metodologi dan keterbatasan

- Missing value numerik dipertahankan, bukan diubah menjadi nol. Agregasi menggunakan nilai yang tersedia.
- Nilai ekstrem dideteksi dengan aturan IQR, tetapi tidak otomatis dihapus karena dapat merepresentasikan episode polusi yang nyata.
- Pemeriksaan nilai negatif hanya diterapkan pada polutan, curah hujan, dan kecepatan angin. Suhu dan dew point dapat bernilai negatif secara wajar.
- Tahun 2017 pada dataset hanya mencakup Januari dan Februari, sehingga bukan satu tahun penuh.
- Korelasi tidak membuktikan hubungan sebab-akibat.
- Binning kuartil adalah kategori relatif terhadap distribusi dataset ini, bukan standar resmi kualitas udara atau ambang kesehatan.
- Dataset merupakan data historis hingga 28 Februari 2017 dan tidak menggambarkan kondisi udara terkini.
