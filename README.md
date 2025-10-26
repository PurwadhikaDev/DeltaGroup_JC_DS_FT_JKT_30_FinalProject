<!-- Banner -->
<p align="center">
  <img src="Logo Saudi Arabia Used Cars.png" alt="Saudi Arabia Used Cars Logo" width="400">
</p>

<h1 align="center">Purwadhika Final Project – Used Car Price Prediction</h1>

<p align="center">
  <b>Machine Learning | Streamlit App | Tableau Dashboard</b>
</p>

---

### 🔰 Deskripsi Proyek
Proyek ini merupakan bagian dari **Final Project Purwadhika – Job Connector Data Science (JCDS 3004)** yang berfokus pada pengembangan solusi **prediksi harga mobil bekas di Arab Saudi** menggunakan metode Machine Learning. Model yang dikembangkan mampu memberikan estimasi harga berdasarkan fitur kendaraan seperti merek, model, tahun produksi, kapasitas mesin, kondisi, dan jarak tempuh.

Proyek ini memiliki tiga output utama:
✅ **Exploratory Data Analysis (EDA) + Insight Bisnis**  
✅ **Machine Learning Model (CatBoost Regressor)**  
✅ **Web App Prediksi Harga (Streamlit)**  
✅ **Dashboard Data Visualisasi (Tableau)**  

---

## 📊 Business Understanding

### ✅ 1. Problem Statement
Transaksi jual beli mobil bekas di Arab Saudi memiliki pasar yang besar dan terus berkembang. Namun, penetapan harga sering kali tidak objektif karena dipengaruhi oleh negosiasi dan persepsi subjektif. Hal ini menyulitkan pembeli maupun penjual untuk menentukan harga yang wajar sesuai kondisi pasar.

### ✅ 2. Business Objective
Membangun model prediksi berbasis Machine Learning yang:
- Membantu pengguna mengetahui estimasi harga mobil bekas secara akurat.
- Mengurangi risiko salah harga (overpricing / underpricing).
- Menjadi alat analisis harga berdasarkan atribut kendaraan.

### ✅ 3. Output
Output utama dari proyek ini:
- Model prediksi harga mobil bekas berbasis **CatBoost Regressor**.
- Web App prediksi interaktif menggunakan **Streamlit**.
- Dashboard analisis pasar mobil Arab Saudi menggunakan **Tableau**.
- Dokumentasi analisis lengkap dalam notebook `.ipynb`.

### ✅ 4. Machine Learning Task
Regression – memprediksi nilai harga (berupa numerik / continuous).

### ✅ 5. Performance Metrics
Model dievaluasi menggunakan:
- **MAE** (Mean Absolute Error)
- **RMSE** (Root Mean Squared Error)
- **R² Score**

---

## 🧾 Dataset
Dataset yang digunakan berisi informasi mobil bekas yang dijual di Arab Saudi. Dataset terdiri dari atribut seperti:

| Fitur             | Deskripsi |
|------------------|-----------|
| Make             | Merek mobil |
| Year             | Tahun produksi |
| Mileage          | Jarak tempuh |
| Engine_Size      | Kapasitas mesin |
| Fuel_Type        | Jenis bahan bakar |
| Transmission     | Tipe transmisi |
| Price            | Harga (target) |

> 📌 Dataset bersifat internal dan digunakan **untuk keperluan edukasi (Final Project)**.

---

## 🔧 Tech Stack & Tools
| Category | Tools |
|----------|-------|
| Language | Python |
| Libraries | pandas, numpy, matplotlib, seaborn, scikit-learn, catboost |
| Modeling | CatBoost Regressor |
| Deployment | Streamlit |
| Visualization | Tableau |
| Notebook | Jupyter Notebook |

---

## 📈 Dashboard Analisis (Tableau)
Dashboard interaktif yang menggambarkan analisis fitur harga mobil bekas:
🔗 https://public.tableau.com/views/SaudiArabiaUsedCarDahsboard-Finpro/ProductDashboard1?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link

---

## 🤖 Machine Learning Model
Model terbaik yang digunakan adalah **CatBoost Regressor** karena:
✅ Mampu menangani data kategorikal  
✅ Performa tinggi  
✅ Minim preprocessing  
✅ Cepat dan stabil  

📌 Model tersimpan dalam file: `model_catboost.sav`

---

## 🚀 Deployment Web App
Aplikasi prediksi harga dibangun menggunakan **Streamlit**.  
📌 File: `app.py`  
🔗 **Link Streamlit Deployment: (Coming Soon)**

---

## 🔧 Cara Menjalankan Project
### 1. Clone repository
```bash
git clone https://github.com/username/repo-name.git
cd repo-name
````

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Jalankan aplikasi Streamlit

```bash
streamlit run app.py
```

---

## 📁 Struktur Repository

```
├── app.py                          # Streamlit web app
├── Final_Finpro.ipynb              # Notebook analisis & modelling
├── model_catboost.sav              # Saved ML model
├── UsedCarsSA_Clean_EN.csv         # Dataset cleaned
├── Logo Saudi Arabia Used Cars.png # Banner
├── catboost_info/                  # Auto-generated CatBoost logs
```

---

## 🧠 Insight Utama Proyek

✓ Harga mobil dipengaruhi signifikan oleh **merek, tahun, jarak tempuh, dan ukuran mesin**
✓ Mobil Jepang seperti **Toyota & Nissan** mendominasi pasar mobil bekas
✓ Mobil dengan **tahun lebih baru & jarak tempuh rendah** memiliki nilai tinggi
✓ **CatBoost** menghasilkan error rendah dan performa stabil untuk dataset ini

---

## 👨‍💻 Authors

| Name                      | Role                       | Program              |
| ------------------------- | -------------------------- | -------------------- |
| **Muhammad Alif Hidayah** | Data Analyst & ML Engineer | Purwadhika JCDS 3004 |
| **Reza Afriansyah**       | Data Wrangler & Research   | Purwadhika JCDS 3004 |

---

## 📜 License

Project ini dibuat untuk keperluan edukasi & Final Project Purwadhika.
Hak distribusi terbatas – penggunaan hanya untuk pembelajaran.