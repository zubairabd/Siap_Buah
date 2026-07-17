# SIAP-BUAH: Sistem Informasi & Analisis Prediktif Buah

**SIAP-BUAH** adalah aplikasi dashboard interaktif berbasis web yang dirancang untuk mengonsolidasikan, memvisualisasikan, dan memprediksi data produksi tanaman buah multi-tahun dari Badan Pusat Statistik (BPS) Indonesia. Aplikasi ini mengintegrasikan teknologi visualisasi spasial (peta) dengan kecerdasan buatan (*Machine Learning*) untuk memberikan estimasi tren produksi di masa depan.

Aplikasi ini dikembangkan dalam rangka kegiatan **Penelitian dan Pengabdian Kepada Masyarakat (PKM)** serta pengajuan **Hak Kekayaan Intelektual (HKI)** di lingkungan **Universitas Pelita Bangsa**.

---

## Fitur Utama

1. **Konsolidasi Otomatis Data Multi-Tahun:** Mendeteksi dan menggabungkan seluruh file CSV BPS secara dinamis langsung dari folder sistem.
2. **Pembaruan Mandiri (Auto-Save Permanen):** Memungkinkan pengguna/supervisor mengunggah file data baru secara massal, yang kemudian disimpan secara fisik dan permanen ke dalam sistem.
3. **Visualisasi Spasial Interaktif:** Menampilkan sebaran produksi buah per provinsi menggunakan peta choropleth/scatter mapbox dinamis.
4. **Engine Machine Learning (Estimasi Prediksi):** Menggunakan algoritma *Simple Linear Regression* untuk memproyeksikan tren kuantitas produksi buah hingga tahun 2035 di setiap provinsi lengkap dengan parameter keandalan akurasi ($R^2$ Score).

---

## Library & Teknologi yang Digunakan

Aplikasi ini dibangun menggunakan bahasa pemrograman **Python** dengan memanfaatkan ekosistem *data science* dan *web development* sebagai berikut:

*   **`Streamlit` (v1.x):** Framework utama yang digunakan untuk membangun antarmuka (UI) web dashboard secara interaktif, responsif, dan dinamis.
*   **`Pandas`:** Library fundamental yang digunakan untuk manipulasi data, pembersihan string (*data cleaning*), transformasi bentuk tabel (*melting*), dan manajemen basis data lokal.
*   **`Numpy`:** Digunakan untuk pengelolaan komputasi numerik arrays dan penanganan nilai kosong (*Missing Values* / `NaN`).
*   **`Plotly Express`:** Engine visualisasi grafis yang digunakan untuk merancang peta sebaran geografis (*scatter mapbox*) interaktif berbasis koordinat lintang (*latitude*) dan bujur (*longitude*).
*   **`Scikit-Learn` (`sklearn`):** Library Machine Learning yang digunakan untuk mengimplementasikan algoritma Regresi Linier guna memodelkan tren historis dan memprediksi volume produksi di masa mendatang.

---

## Panduan Instalasi Lokal

Untuk menjalankan aplikasi ini di komputer lokal Anda, ikuti langkah-langkah berikut:

1. **Clone Repository ini:**
   ```bash
   git clone [https://github.com/username-anda/SIAP-BUAH.git](https://github.com/username-anda/SIAP-BUAH.git)
   cd SIAP-BUAH

## Link Sistem
https://siapbuah-x8vqrknvizpvtef9vkgd5b.streamlit.app/
