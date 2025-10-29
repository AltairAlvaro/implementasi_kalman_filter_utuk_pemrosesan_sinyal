# Kalman Filter untuk Pemrosesan Sinyal

Implementasi Kalman Filter untuk mengurangi noise pada sinyal menggunakan Python.

## 📝 Deskripsi

Proyek ini merupakan latihan praktikum untuk mata kuliah Pemrosesan Sinyal yang mengimplementasikan Kalman Filter untuk membersihkan noise dari sinyal sinus. Kalman Filter adalah algoritma rekursif yang digunakan untuk mengestimasi state dari sistem linear dinamis dari serangkaian pengukuran yang mengandung noise.

## 🎯 Tujuan

- Memahami konsep Kalman Filter
- Mengimplementasikan Kalman Filter untuk noise reduction
- Memvisualisasikan perbandingan antara sinyal asli, sinyal ber-noise, dan hasil filtering

## 🛠️ Teknologi

- Python 3.x
- NumPy
- Matplotlib

## 📦 Instalasi

1. Clone repository ini:
```bash
git clone <repository-url>
cd "latihan filter kalman"
```

2. Install dependencies:
```bash
pip install numpy matplotlib
```

## 🚀 Cara Menjalankan

Jalankan script Python:
```bash
python Latihan_Kalman_Filter_Pemrosesan_Sinyal.py
```

Program akan menampilkan grafik yang membandingkan:
- Sinyal asli (sinyal sinus murni)
- Sinyal dengan noise (sinyal yang telah ditambahkan Gaussian noise)
- Hasil Kalman Filter (sinyal yang telah dibersihkan dari noise)

## 📊 Parameter Kalman Filter

- **Q (Process Variance)**: 1e-5 - Variasi dari model sistem
- **R (Measurement Variance)**: 0.01 - Variasi dari pengukuran sensor
- **P (Error Covariance)**: 1.0 - Error kovarian awal

## 👨‍🏫 Informasi Perkuliahan

- **Mata Kuliah**: Pemrosesan Sinyal
- **Pertemuan**: 6
- **Dosen**: Nanang Susanto, S.Kom., M.Kom

## 📄 Lisensi

Proyek ini dibuat untuk keperluan akademis.

## 🤝 Kontribusi

Proyek ini merupakan tugas perkuliahan. Saran dan masukan selalu diterima untuk perbaikan implementasi.
