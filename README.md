# Model Matematika SECIR: Pengaruh Media Sosial terhadap Kondisi Mental

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📖 Deskripsi

Repository ini berisi implementasi model matematika SECIR (Susceptible-Exposed-Content Maker-Infected-Recovery) untuk menganalisis pengaruh interaksi media sosial terhadap kondisi mental pengguna.

### Model SECIR

Model ini terdiri dari 5 kompartemen:
- **S (Susceptible)**: Individu rentan dan berpotensi kecanduan
- **E (Exposed)**: Individu yang terpapar
- **C (Content Maker)**: Individu pembuat konten media sosial
- **I (Infected)**: Individu yang kecanduan media sosial
- **R (Recovered)**: Individu yang sembuh dari kecanduan

## 🎯 Fitur

- ✅ Analisis Kestabilan Titik Ekuilibrium
- ✅ Analisis Keterkontrolan Sistem
- ✅ Analisis Keteramatan Sistem
- ✅ Implementasi menggunakan SymPy dan NumPy
- ✅ Visualisasi hasil analisis

## 📦 Instalasi

### Prerequisites
- Python 3.8 atau lebih tinggi
- pip

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 🔧 Penggunaan

### Menjalankan Analisis Lengkap

```python
from src.stability_analysis import analyze_stability
from src.controllability_analysis import analyze_controllability
from src.observability_analysis import analyze_observability

# Analisis Kestabilan
stability_result = analyze_stability()

# Analisis Keterkontrolan
controllability_result = analyze_controllability()

# Analisis Keteramatan
observability_result = analyze_observability()
```

Atau jalankan file example:
```bash
python examples/run_analysis.py
```

## 📊 Persamaan Diferensial

Model SECIR didefinisikan dengan sistem persamaan diferensial non-linear:

```
dS/dt = πN - S(μ + α₁C + α₂I)
dE/dt = S(α₁C + α₂I) - E(μ + β + ε)
dC/dt = βE + ρI - C(μ + δ + τ)
dI/dt = εE + τC - I(μ + γ + ρ)
dR/dt = δC + γI - μR
```

### Parameter Model

| Parameter | Deskripsi |
|-----------|-----------|
| π | Laju populasi pemilik media sosial |
| α₁ | Laju populasi pembuat konten |
| α₂ | Laju populasi kecanduan medsos |
| β | Laju perubahan terpapar ke pembuat konten |
| ε | Laju perubahan terpapar ke kecanduan medsos |
| τ | Tingkat kemalasan |
| ρ | Tingkat pengaruh lingkungan |
| δ | Kontrol diri dalam membuat konten |
| γ | Kontrol diri untuk bebas kecanduan |
| μ | Tingkat populasi berhenti menggunakan medsos |

## 📈 Hasil Analisis

### Kestabilan
Titik ekuilibrium bebas penyakit P₀ = (S*, 0, 0, 0, R*) adalah **stabil asimtotik total** berdasarkan kriteria Routh-Hurwitz.

### Keterkontrolan
Sistem **tidak terkontrol** dengan rank matriks kontrol = 4 < 5

### Keteramatan
Sistem **tidak teramati** dengan rank matriks observasi = 3 < 5

## 👥 Tim Peneliti

- **Alridho Tristan Satriawan** - 5002221003@student.its.ac.id
- **Dhanar Agastya Rakalangi**
- **Nicholas Joe Sumantri**

Departemen Matematika, Institut Teknologi Sepuluh Nopember (ITS) Surabaya

## 📚 Referensi

1. Ali AS, et al. (2024). Mathematical modelling, analysis and numerical simulation of social media addiction and depression. PLoS ONE 19(3)
2. Side, S., et al. (2020). Model matematika SIR sebagai solusi kecanduan penggunaan media sosial
3. Cahyono, A. S. (2016). Pengaruh media sosial terhadap perubahan sosial masyarakat di Indonesia

## 📄 License

Project ini dilisensikan di bawah MIT License - lihat file [LICENSE](LICENSE) untuk detail.

## 🤝 Kontribusi

Kontribusi, issues, dan feature requests sangat diterima!

## ⭐ Support

Jika project ini bermanfaat, berikan ⭐ di repository ini!