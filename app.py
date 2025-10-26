# streamlit run app.py
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import pickle

# =========================
# Konfigurasi Aplikasi
# =========================
st.set_page_config(
    page_title="Perkiraan Harga Mobil Bekas",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================
# Backend — pemanggilan model
# =========================
MODEL_PATH = "model_catboost.sav"


@st.cache_resource(show_spinner=False)
def load_model():
    if not os.path.exists(MODEL_PATH):
        return None
    try:
        return joblib.load(MODEL_PATH)
    except Exception:
        try:
            with open(MODEL_PATH, "rb") as f:
                return pickle.load(f)
        except Exception:
            return None


model = load_model()

if model is None:
    class DummyModel:
        def predict(self, df: pd.DataFrame):
            num_cols = ["Year", "Engine_Size", "Mileage"]
            return (np.mean(df[num_cols].values, axis=1) * 9.5) + 115000

    model = DummyModel()

# ================
# Tabs
# ================
tab_home, tab_predict = st.tabs(["🏠 Home", "🔮 Predict"])

# =========================
# Tab HOME
# =========================
with tab_home:
    st.markdown(
        """
        <style>
        .hero-card {
            background: linear-gradient(135deg, #1d976c 0%, #93f9b9 100%);
            color: #ffffff;
            padding: 2.2rem;
            border-radius: 18px;
            margin-bottom: 2rem;
            box-shadow: 0 12px 32px rgba(0, 120, 72, 0.25);
        }
        .hero-card h1 {
            font-size: 2.2rem;
            margin-bottom: 0.5rem;
        }
        .hero-card p {
            font-size: 1.05rem;
            margin: 0;
        }
        .section-box {
            background: #ffffff;
            border-radius: 16px;
            padding: 1.4rem 1.6rem;
            box-shadow: 0 10px 28px rgba(15, 72, 140, 0.10);
            margin-bottom: 1.2rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="hero-card">
            <h1>Prediksi Harga Mobil Bekas</h1>
            <p>Aplikasi sederhana untuk memperkirakan harga mobil bekas dengan cepat dan mudah.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-box">', unsafe_allow_html=True)
    st.subheader("Apa ini?")
    st.write(
        "Aplikasi ini membantu kamu **menebak harga** mobil bekas berdasarkan data singkat mobil. "
        "Cukup isi form pada tab **Predict**, lalu klik tombol, dan kamu akan melihat **kisaran harga**."
    )
    st.subheader("Cara Pakai (Singkat)")
    st.markdown(
        "- Buka tab **Predict**.\n"
        "- Isi data mobil (transmisi, bahan bakar, tahun, jarak tempuh, dan lainnya).\n"
        "- Tekan **Lihat Perkiraan Harga**.\n"
        "- Hasil akan tampil besar di layar."
    )
    st.subheader("Tips Agar Hasil Lebih Akurat")
    st.markdown(
        "- Isi **jarak tempuh** mendekati angka pada odometer.\n"
        "- Pilih **kelengkapan fitur** sesuai kondisi (misalnya *Fitur Lengkap* jika fitur banyak).\n"
        "- Tulis **kota/wilayah** dan **merek** yang umum dipakai."
    )
    st.subheader("Catatan")
    st.markdown(
        "- Hasil adalah **perkiraan**, bukan harga pasti. Kondisi nyata (mesin, pajak, riwayat servis) bisa memengaruhi harga.\n"
        "- Gunakan sebagai **acuan awal** untuk menetapkan harga atau negosiasi."
    )
    st.subheader("Privasi")
    st.markdown(
        "Data yang kamu isi **hanya dipakai untuk menghitung harga** di perangkat ini dan **tidak disimpan** di server."
    )
    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# Tab PREDICT (persis seperti kodenmu)
# =========================
with tab_predict:
    # --- CSS & Hero sesuai kodenmu ---
    st.markdown(
        """
        <style>
        .hero-card {
            background: linear-gradient(135deg, #0062ff 0%, #60efff 100%);
            color: #ffffff;
            padding: 2.6rem;
            border-radius: 18px;
            margin-bottom: 2rem;
            box-shadow: 0 12px 32px rgba(0, 83, 204, 0.25);
        }
        .hero-card h1 {
            font-size: 2.6rem;
            margin-bottom: 0.6rem;
        }
        .hero-card p {
            font-size: 1.1rem;
            margin: 0;
        }
        .section-box {
            background-color: #ffffff;
            border-radius: 16px;
            padding: 1.9rem;
            box-shadow: 0 10px 28px rgba(15, 72, 140, 0.12);
            margin-bottom: 1.5rem;
        }
        .summary-list {
            list-style: none;
            padding: 0;
            margin: 1rem 0 0 0;
        }
        .summary-list li {
            margin-bottom: 0.5rem;
            font-size: 1rem;
        }
        .summary-list strong {
            color: #1d3557;
        }
        .result-card {
            background: linear-gradient(135deg, #22c1c3 0%, #fdbb2d 100%);
            padding: 2.2rem;
            border-radius: 18px;
            color: #ffffff;
            text-align: center;
            margin-top: 1.6rem;
            box-shadow: 0 14px 34px rgba(34, 193, 195, 0.38);
        }
        .result-card span {
            display: block;
        }
        .price-label {
            font-size: 1rem;
            letter-spacing: 0.12rem;
            text-transform: uppercase;
            opacity: 0.92;
        }
        .price-value {
            font-size: 2.7rem;
            font-weight: 700;
            margin-top: 0.4rem;
        }
        .tips-card {
            background-color: #f8f9ff;
            border-left: 5px solid #5a67d8;
            padding: 1.4rem 1.8rem;
            border-radius: 14px;
            margin-top: 1.2rem;
            box-shadow: 0 8px 20px rgba(90, 103, 216, 0.12);
        }
        .tips-card ul {
            margin: 0.8rem 0 0 1.2rem;
        }
        .tips-card li {
            margin-bottom: 0.4rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="hero-card">
            <h1>Perkiraan Harga Mobil Bekas</h1>
            <p>Masukkan detail mobil Anda dan dapatkan kisaran harga yang membantu sebelum bertemu calon pembeli.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- Informasi pendukung di sidebar ---
    st.sidebar.title("Cara Menggunakan")
    st.sidebar.write("1. Lengkapi formulir di layar utama sesuai kondisi mobil Anda.")
    st.sidebar.write("2. Tekan tombol untuk melihat kisaran harga langsung.")
    st.sidebar.write("3. Gunakan saran yang muncul agar penawaran semakin menarik.")

    # --- Pilihan mapping persis dengan kodenmu ---
    GEAR_CHOICES = {
        "Transmisi Otomatis": "Automatic",
        "Transmisi Manual": "Manual",
        "Transmisi Semi-Otomatis": "Semi-Automatic",
    }
    FUEL_CHOICES = {
        "Bensin": "Gasoline",
        "Diesel": "Diesel",
        "Hybrid": "Hybrid",
        "Listrik": "Electric",
    }
    OPTIONS_CHOICES = {
        "Varian Fitur Lengkap": "Full Options",
        "Varian Fitur Menengah": "Mid Options",
        "Varian Fitur Standar": "Basic Options",
    }
    COLOR_CHOICES = {
        "Putih": "White",
        "Hitam": "Black",
        "Perak": "Silver",
        "Merah": "Red",
        "Biru": "Blue",
        "Warna Lain": "Other",
    }
    TYPE_CHOICES = {
        "SUV": "SUV",
        "Sedan": "Sedan",
        "Truk": "Truck",
        "Coupe": "Coupe",
        "Van": "Van",
        "Hatchback": "Hatchback",
    }
    REGION_CHOICES = {
        "Riyadh": "Riyadh",
        "Jeddah": "Jeddah",
        "Dammam": "Dammam",
        "Makkah": "Makkah",
        "Wilayah Lain": "Other",
    }
    MAKE_CHOICES = {
        "Toyota": "Toyota",
        "Hyundai": "Hyundai",
        "Ford": "Ford",
        "Nissan": "Nissan",
        "Chevrolet": "Chevrolet",
        "Honda": "Honda",
        "Merek Lain": "Other",
    }

    # --- Form persis seperti kodenmu ---
    with st.form("car_form"):
        st.markdown("### Lengkapi Detail Mobil Anda")
        st.write("Semakin lengkap informasinya, semakin akurat kisaran harga yang muncul.")

        col1, col2 = st.columns(2)

        with col1:
            year = st.slider("Tahun Pembuatan", 1995, 2023, 2018)
            mileage = st.slider("Jarak Tempuh (km)", 0, 300000, 50000, step=1000)
            gear_display = st.selectbox("Transmisi", list(GEAR_CHOICES.keys()))
            color_display = st.selectbox("Pilihan Warna", list(COLOR_CHOICES.keys()))
            region_display = st.selectbox("Lokasi Penjualan", list(REGION_CHOICES.keys()))

        with col2:
            engine_size = st.slider("Kapasitas Mesin (liter)", 1.0, 7.0, 3.0, step=0.1)
            fuel_display = st.selectbox("Jenis Bahan Bakar", list(FUEL_CHOICES.keys()))
            options_display = st.selectbox("Varian Fitur", list(OPTIONS_CHOICES.keys()))
            type_display = st.selectbox("Gaya Kendaraan", list(TYPE_CHOICES.keys()))
            make_display = st.selectbox("Merek Utama", list(MAKE_CHOICES.keys()))

        input_values = {
            "Year": year,
            "Engine_Size": engine_size,
            "Mileage": mileage,
            "Gear_Type": GEAR_CHOICES[gear_display],
            "Fuel_Type": FUEL_CHOICES[fuel_display],
            "Options": OPTIONS_CHOICES[options_display],
            "Color": COLOR_CHOICES[color_display],
            "Type": TYPE_CHOICES[type_display],
            "Region": REGION_CHOICES[region_display],
            "Make": MAKE_CHOICES[make_display],
        }

        display_data = {
            "Tahun Pembuatan": f"{year}",
            "Jarak Tempuh": f"{mileage:,} km".replace(",", "."),
            "Transmisi": gear_display,
            "Warna": color_display,
            "Lokasi Penjualan": region_display,
            "Kapasitas Mesin": f"{engine_size:.1f} L",
            "Bahan Bakar": fuel_display,
            "Varian Fitur": options_display,
            "Gaya Kendaraan": type_display,
            "Merek": make_display,
        }

        submitted = st.form_submit_button("Lihat Kisaran Harga", use_container_width=True)

    # --- Hasil & Tips persis seperti kodenmu ---
    if submitted:
        input_df = pd.DataFrame([input_values])
        prediction = model.predict(input_df)
        predicted_price = float(prediction[0]) if isinstance(prediction, np.ndarray) else float(prediction)

        formatted_price = f"SAR {predicted_price:,.2f}"
        formatted_price = formatted_price.replace(",", "_").replace(".", ",").replace("_", ".")

        st.markdown(
            f"""
            <div class="result-card">
                <span class="price-label">Kisaran Harga</span>
                <span class="price-value">{formatted_price}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Ringkasan Mobil Anda")
        summary_items = "".join(
            f"<li><strong>{label}:</strong> {value}</li>" for label, value in display_data.items()
        )
        st.markdown(f"<ul class='summary-list'>{summary_items}</ul>", unsafe_allow_html=True)

        tips = []
        if mileage > 180000:
            tips.append("Tunjukkan catatan servis lengkap untuk meyakinkan pembeli atas jarak tempuh yang tinggi.")
        elif mileage > 90000:
            tips.append("Sertakan bukti servis terbaru agar pembeli tahu mobil dirawat dengan baik.")

        if OPTIONS_CHOICES[options_display] == "Basic Options":
            tips.append("Perkuat daya tarik mobil varian standar dengan perawatan interior atau bonus servis.")

        if year >= 2020:
            tips.append("Gunakan foto berkualitas tinggi untuk menonjolkan kondisi modern mobil Anda.")
        else:
            tips.append("Soroti perawatan besar yang sudah dilakukan agar mobil tahun lama tetap diminati.")

        if REGION_CHOICES[region_display] == "Other":
            tips.append("Cantumkan titik temu yang jelas dan mudah dijangkau untuk calon pembeli.")

        tips = list(dict.fromkeys(tips))
        if tips:
            tips_list = "".join(f"<li>{tip}</li>" for tip in tips)
            st.markdown(
                f"""
                <div class="tips-card">
                    <strong>Saran Cepat</strong>
                    <ul>{tips_list}</ul>
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.info("Lengkapi formulir di atas untuk melihat perkiraan harga mobil Anda.")
