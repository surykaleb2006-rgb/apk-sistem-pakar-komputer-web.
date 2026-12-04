SISTEM PAKAR DIAGNOSIS KERUSAKAN KOMPUTER

1. Deskripsi Aplikasi

Sistem Pakar Diagnosis Kerusakan Komputer merupakan aplikasi berbasis web yang dibuat untuk membantu pengguna mengidentifikasi kemungkinan kerusakan komputer berdasarkan gejala yang dialami.

Aplikasi ini menerapkan metode Artificial Intelligence (AI), yaitu Forward Chaining dan Certainty Factor untuk menghasilkan diagnosis berdasarkan gejala yang dipilih pengguna.

2. Tujuan Aplikasi

Tujuan pembuatan aplikasi ini adalah:

- Membantu pengguna mengenali kerusakan komputer.
- Memberikan informasi mengenai kemungkinan penyebab kerusakan.
- Memberikan solusi atau rekomendasi perbaikan.
- Menerapkan metode kecerdasan buatan dalam proses diagnosis.

3. Fitur Aplikasi

1. Halaman beranda.
2. Menu konsultasi kerusakan komputer.
3. Pemilihan gejala kerusakan.
4. Proses diagnosis otomatis.
5. Hasil diagnosis kerusakan.
6. Tingkat keyakinan hasil diagnosis.
7. Rekomendasi solusi perbaikan.

4. Teknologi yang Digunakan

- Bahasa pemrograman: Python.
- Framework aplikasi: Streamlit.
- Metode AI: Forward Chaining.
- Metode perhitungan: Certainty Factor.
- Editor kode: Visual Studio Code.

5. Struktur Folder

Sistem_Pakar_Diagnosis_Komputer/
│
├── app.py
├── knowledge_base.py
├── inference_engine.py
├── certainty_factor.py
├── requirements.txt
└── README.md

6. Persyaratan Instalasi

Sebelum menjalankan aplikasi, pastikan perangkat sudah memiliki:

- Python.
- Visual Studio Code.
- Library Streamlit dan library pendukung lainnya.

7. Cara Instalasi

1. Ekstrak folder proyek.
2. Buka folder proyek menggunakan Visual Studio Code.
3. Buka terminal pada Visual Studio Code.
4. Instal seluruh library dengan perintah:

pip install -r requirements.txt

8. Cara Menjalankan Aplikasi

Jalankan perintah berikut pada terminal:

streamlit run app.py

Setelah berhasil dijalankan, buka alamat lokal yang muncul pada terminal untuk mengakses aplikasi.

9. Cara Menggunakan Aplikasi

1. Buka halaman utama aplikasi.
2. Pilih menu konsultasi.
3. Pilih gejala kerusakan komputer yang dialami.
4. Klik tombol diagnosis.
5. Sistem akan memproses gejala menggunakan metode Forward Chaining dan Certainty Factor.
6. Hasil diagnosis akan ditampilkan beserta tingkat keyakinan dan solusi perbaikan.

10. Metode Kecerdasan Buatan

A. Forward Chaining

Forward Chaining merupakan metode penalaran yang bekerja berdasarkan fakta atau gejala yang diberikan pengguna untuk memperoleh suatu kesimpulan berdasarkan aturan yang tersedia.

B. Certainty Factor

Certainty Factor merupakan metode yang digunakan untuk menghitung tingkat keyakinan sistem terhadap suatu hasil diagnosis berdasarkan nilai keyakinan gejala.

11. Pengembang

Nama: [Suryati Mita]

NIM: [241011400495]

Program Studi: Teknik Informatika

Fakultas: Ilmu Komputer

Universitas: Universitas Pamulang

Mata Kuliah: Kecerdasan Buatan

12. Penutup

Aplikasi Sistem Pakar Diagnosis Kerusakan Komputer ini dibuat sebagai salah satu bentuk penerapan ilmu Kecerdasan Buatan dalam menyelesaikan permasalahan di bidang teknologi komputer.

Diharapkan aplikasi ini dapat membantu pengguna memperoleh informasi awal mengenai kemungkinan kerusakan komputer dan solusi penanganannya.