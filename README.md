# Store Sales Forecasting & Inventory Planning

**Analisis Penjualan, Prediksi Permintaan, dan Perencanaan Inventori Menggunakan SQL Server, Python, Excel, dan Power BI.**

---

## Project Overview

Bagaimana bisnis retail memprediksi permintaan penjualan dan menentukan kebutuhan inventori untuk setiap toko dan kategori produk?

Proyek ini menggunakan dataset Store Sales dari Corporación Favorita, sebuah perusahaan retail di Ekuador, untuk menganalisis pola penjualan, membangun model forecasting, serta menerjemahkan hasil prediksi menjadi estimasi kebutuhan inventori.

Dengan mengintegrasikan **SQL Server, Python, Excel, dan Power BI**, proyek ini mencakup proses analisis mulai dari pengolahan data historis, prediksi penjualan, evaluasi model, hingga simulasi perencanaan inventori.

## Business Problem

Dalam bisnis retail, ketidaktepatan memperkirakan permintaan dapat menyebabkan kelebihan atau kekurangan stok. Kelebihan inventori berpotensi meningkatkan biaya penyimpanan, sedangkan kekurangan stok dapat menyebabkan hilangnya peluang penjualan.

Proyek ini berfokus pada empat pertanyaan bisnis:

1. Bagaimana memprediksi penjualan berdasarkan data historis setiap toko dan kategori produk?
2. Seberapa baik performa model forecasting dibandingkan metode baseline?
3. Bagaimana mengestimasi kebutuhan inventori berdasarkan hasil prediksi penjualan?
4. Bagaimana perubahan permintaan memengaruhi kebutuhan pengadaan inventori?

## Project Objectives

- Mengolah dan menyiapkan data penjualan menggunakan SQL Server.
- Melakukan data cleaning dan feature engineering menggunakan Python.
- Membangun model Machine Learning untuk memprediksi penjualan.
- Mengevaluasi performa model menggunakan MAE dan RMSE.
- Menganalisis kesalahan prediksi berdasarkan kategori produk dan toko.
- Mengestimasi kebutuhan inventori berdasarkan hasil forecasting.
- Membandingkan beberapa skenario perubahan permintaan.
- Menyajikan hasil analisis dalam dashboard interaktif Power BI.

## Dataset

**Store Sales - Time Series Forecasting**

Dataset berasal dari kompetisi Kaggle Store Sales - Time Series Forecasting yang disediakan oleh Corporación Favorita.

Dataset mencakup informasi penjualan harian, toko, kategori produk, transaksi, harga minyak, dan hari libur di Ekuador.

Sumber: [Kaggle — Store Sales - Time Series Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting)

Tabel utama yang digunakan:

| Tabel | Jumlah Baris | Deskripsi |
|---|---:|---|
| train | 3,000,888 | Data historis penjualan |
| stores | 54 | Informasi toko |
| oil | 1,218 | Harga minyak harian |
| holidays_events | 350 | Informasi hari libur dan acara |
| transactions | 83,488 | Jumlah transaksi setiap toko |

Data penjualan dianalisis berdasarkan kombinasi tanggal, toko, dan kategori produk.

## Tools & Technologies

| Tools | Penggunaan |
|---|---|
| SQL Server | Data storage, data preparation, SQL Views, dan data extraction |
| Python | Data cleaning, feature engineering, forecasting, dan evaluation |
| Pandas & NumPy | Data manipulation dan processing |
| Scikit-learn | Machine Learning dan model evaluation |
| SQLAlchemy & PyODBC | Koneksi Python dengan SQL Server |
| Excel | Inventory planning dan scenario simulation |
| Power BI | Dashboard, data visualization, dan business insights |

---

## Analysis Workflow

### 1. Data Preparation — SQL Server

Melakukan pengolahan dan penyimpanan dataset menggunakan SQL Server.

Tahapan:

- Mengimpor dataset ke dalam database `StoreSales`.
- Memeriksa jumlah baris dan struktur tabel.
- Menyiapkan SQL Views untuk kebutuhan analisis.
- Menggabungkan data penjualan dengan informasi toko dan kategori produk.
- Menyiapkan dataset analisis dengan granularitas tanggal, toko, dan kategori produk.

SQL Views yang digunakan:

- `vw_sales_base`
- `vw_sales_calendar`
- `vw_sales_analysis`

### 2. Data Cleaning & Feature Engineering — Python

Melakukan persiapan data sebelum proses forecasting.

Tahapan:

- Mengubah kolom tanggal ke format datetime.
- Menangani missing values dan duplikasi.
- Menghapus data penjualan yang tidak valid.
- Membuat fitur berdasarkan tanggal.
- Membuat fitur lag untuk menangkap pola penjualan historis.

Fitur yang digunakan:

| Fitur | Deskripsi |
|---|---|
| year | Tahun penjualan |
| month | Bulan penjualan |
| day | Tanggal dalam bulan |
| day_of_week | Hari dalam minggu |
| is_weekend | Indikator akhir pekan |
| family | Kategori produk |
| store_nbr | Identitas toko |
| sales_lag_1 | Penjualan satu hari sebelumnya |
| sales_lag_7 | Penjualan tujuh hari sebelumnya |
| sales_lag_14 | Penjualan empat belas hari sebelumnya |
| sales_lag_28 | Penjualan dua puluh delapan hari sebelumnya |

### 3. Sales Forecasting — Machine Learning

Menggunakan `HistGradientBoostingRegressor` untuk memprediksi penjualan berdasarkan fitur historis dan karakteristik toko serta kategori produk.

Konfigurasi model:

| Parameter | Nilai |
|---|---:|
| max_iter | 100 |
| learning_rate | 0.1 |
| max_leaf_nodes | 31 |
| random_state | 42 |

Evaluasi dilakukan dengan membandingkan model utama terhadap `DummyRegressor` sebagai baseline.

Pembagian data menggunakan pendekatan berdasarkan waktu, dengan data sebelum 1 Agustus 2017 sebagai training dan periode 1–15 Agustus 2017 sebagai testing.

Pengujian menggunakan pendekatan rolling one-day-ahead backtesting, yaitu prediksi setiap hari memanfaatkan data penjualan aktual pada hari-hari sebelumnya sebagai fitur lag.

### 4. Model Evaluation

Performa model dievaluasi menggunakan dua metrik:

| Metrik | Model Forecasting | Baseline |
|---|---:|---:|
| MAE | 71.3270 | 579.8083 |
| RMSE | 247.7864 | 1,248.7482 |

Hasil evaluasi menunjukkan bahwa model forecasting menghasilkan nilai MAE dan RMSE lebih rendah dibandingkan baseline.

Prediksi dilakukan pada periode pengujian selama 15 hari, mencakup **1.782 kombinasi unik toko dan kategori produk (54 toko × 33 kategori produk)**, dengan total **26.730 baris hasil prediksi**.

Analisis tambahan dilakukan untuk mengidentifikasi kategori produk dan toko dengan tingkat kesalahan prediksi tertinggi.

### 5. Inventory Planning — Excel

Hasil forecasting digunakan sebagai dasar untuk mengestimasi kebutuhan inventori setiap kombinasi toko dan kategori produk.

Perencanaan inventori menggunakan beberapa parameter:

| Parameter | Nilai |
|---|---:|
| Forecast Period | 15 hari |
| Safety Stock | 20% |
| Initial Inventory | 1.000 unit |

Tahapan analisis:

- Menghitung total forecast sales selama periode pengujian.
- Menghitung safety stock.
- Mengestimasi adjusted demand.
- Menghitung estimated inventory requirement.
- Menghitung net replenishment requirement.
- Melakukan validasi perhitungan kebutuhan inventori.

**Scenario Analysis**

Membandingkan tiga kemungkinan perubahan permintaan:

| Skenario | Perubahan Permintaan |
|---|---:|
| Optimistic | +10% |
| Normal | 0% |
| Pessimistic | -10% |

Simulasi ini digunakan untuk melihat bagaimana perubahan permintaan memengaruhi estimasi kebutuhan pengadaan inventori.

**File:** [Lihat Excel Inventory Planning](excel/Inventori%20Planning.xlsx)

### 6. Business Intelligence — Power BI

Membangun dashboard interaktif untuk menyajikan hasil forecasting, performa model, dan perencanaan inventori.

Dashboard terdiri dari tiga halaman:

**A. Sales Forecast Overview**

Menampilkan:

- Total Actual Sales.
- Total Predicted Sales.
- MAE.
- RMSE.
- Perbandingan penjualan aktual dan prediksi berdasarkan tanggal.
- Perbandingan penjualan aktual dan prediksi berdasarkan kategori produk.

**B. Forecast Performance Analysis**

Menampilkan:

- MAE berdasarkan kategori produk.
- MAE berdasarkan toko.
- Identifikasi kategori dan toko dengan kesalahan prediksi tertinggi.

**C. Inventory Planning & Business Strategy**

Menampilkan:

- Forecast Demand.
- Inventory Requirement.
- Net Replenishment.
- Perbandingan kebutuhan inventori berdasarkan skenario.
- Net Replenishment berdasarkan toko dan kategori produk.

**Dashboard:** [Lihat Power BI Report](powerbi/salesstore.pbix)

---

## Key Findings & Business Insights

### 1. Forecasting Performance

Model `HistGradientBoostingRegressor` menghasilkan performa lebih baik dibandingkan baseline.

| Metrik | Model | Baseline |
|---|---:|---:|
| MAE | 71.3270 | 579.8083 |
| RMSE | 247.7864 | 1,248.7482 |

MAE model sekitar **87,70% lebih rendah** dibandingkan baseline.

Hal ini menunjukkan bahwa penggunaan fitur historis, tanggal, toko, dan kategori produk membantu model menghasilkan prediksi yang lebih akurat dibandingkan pendekatan prediksi rata-rata.

### 2. Forecast Error Analysis

Analisis kesalahan prediksi berdasarkan kategori produk dan toko membantu mengidentifikasi bagian bisnis yang memiliki tingkat kesalahan lebih tinggi.

Informasi ini dapat digunakan sebagai dasar untuk mengevaluasi kebutuhan forecasting pada masing-masing kategori dan lokasi toko.

### 3. Inventory Planning

Hasil forecasting diterjemahkan menjadi estimasi kebutuhan inventori untuk setiap kombinasi toko dan kategori produk.

Perhitungan mempertimbangkan forecast demand, safety stock, dan initial inventory sehingga menghasilkan estimasi net replenishment requirement.

### 4. Demand Scenario Analysis

Simulasi perubahan permintaan sebesar +10%, 0%, dan -10% membantu membandingkan kebutuhan pengadaan inventori dalam kondisi permintaan yang berbeda.

Hasil simulasi dapat digunakan sebagai bahan pertimbangan dalam menyusun perencanaan inventori.

### 5. Business Recommendations

Berdasarkan hasil analisis:

- Menggunakan hasil forecasting sebagai salah satu masukan dalam perencanaan inventori.
- Memperhatikan kategori produk dan toko dengan kesalahan prediksi tinggi.
- Mempertimbangkan safety stock untuk mengantisipasi ketidakpastian permintaan.
- Membandingkan beberapa skenario permintaan sebelum menentukan rencana pengadaan.
- Mengevaluasi hasil prediksi secara berkala menggunakan data penjualan terbaru.
---

## Dashboard Preview

![Power BI Dashboard](images/preview.png)




---

## Repository Structure

```text
Store-Sales-Forecasting/
│
├── python/
│   ├── analysis/
│   │   └── sales.py
│   ├── cleaning/
│   │   └── sales.py
│   ├── model/
│   │   └── sales.py
│   ├── storage/
│   │   └── sales.py
│   ├── transform/
│   │   └── sales.py
│   ├── output/
│   │   └── hasil_forecasting.csv
│   ├── database.py
│   ├── extractor.py
│   ├── main.py
│   └── requirements.txt
│
├── excel/
│   └── Inventori Planning.xlsx
│
├── powerbi/
│   └── salesstore.pbix
├── sql/
│   ├── vw_sales_analysis.sql
│   └── vw_sales_base.sql
│   └── vw_sales_calendar.sql
├── .gitignore
└── README.md
```

## How to Run

### 1. Clone Repository

```bash
git clone https://github.com/GenisGenerik/Store-Sales-Forecasting-Inventory-Planning.git
```

### 2. Install Dependencies

Buat virtual environment dan instal seluruh dependensi:

```bash
cd python
python -m venv .venv
```

Aktifkan virtual environment:

Windows:

```bash
.venv\Scripts\activate
```

Instal dependensi:

```bash
pip install -r requirements.txt
```

### 3. Prepare SQL Server Database

- Siapkan SQL Server dan ODBC Driver 17 for SQL Server.
- Buat database `StoreSales`.
- Import dataset ke dalam tabel yang dibutuhkan.
- Buat SQL Views yang digunakan oleh pipeline.
- Sesuaikan konfigurasi koneksi database pada `python/database.py`.

### 4. Run Python Pipeline

Dari dalam folder `python`, jalankan:

```bash
python main.py
```

Pipeline akan melakukan ekstraksi data, cleaning, feature engineering, training model, evaluasi baseline, dan menyimpan hasil forecasting.

### 5. Open Excel Inventory Planning

Buka file:

```text
excel/Inventori Planning.xlsx
```

Gunakan workbook untuk melihat estimasi kebutuhan inventori dan simulasi perubahan permintaan.

### 6. Open Power BI Dashboard

Buka file:

```text
powerbi/salesstore.pbix
```

Menggunakan Power BI Desktop.

---

## Limitations

- Dataset yang digunakan merupakan data historis dari Corporación Favorita di Ekuador.
- Evaluasi model menggunakan periode pengujian 15 hari, sehingga performa pada periode yang lebih panjang belum dapat disimpulkan dari hasil ini.
- Pengujian menggunakan pendekatan rolling one-day-ahead backtesting, bukan prediksi multi-hari tanpa pembaruan data aktual.
- Fitur lag menggunakan data penjualan aktual dari hari sebelumnya.
- Simulasi inventori menggunakan asumsi initial inventory dan safety stock, bukan data stok aktual setiap toko.
- Skenario perubahan permintaan merupakan simulasi hipotetis, bukan prediksi probabilistik.
- Estimasi kebutuhan inventori belum memperhitungkan lead time pemasok, biaya penyimpanan, dan faktor operasional lainnya.

---

**Project Category:** Data Analytics | Time Series Forecasting | Machine Learning | Inventory Planning | Business Intelligence

**Author:** Genis Generik