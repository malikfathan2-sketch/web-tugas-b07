import base64
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="RainPlan Bandung | Dokumentasi Proyek Fisika B07",
    page_icon="🌧️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp { background: #0b132b; color: #f1f5f9; }
    [data-testid="stSidebar"] { background: #0f172a; border-right: 1px solid #1e293b; }
    [data-testid="stSidebar"] * { color: #e2e8f0 !important; }
    .hero {
        background: linear-gradient(125deg, #0284c7 0%, #1e3a8a 100%);
        padding: 28px 32px; border-radius: 16px; color: white;
        margin-bottom: 24px; border-left: 6px solid #38bdf8;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.35);
    }
    .hero-kicker {
        color: #bae6fd; font-size: 12px; font-weight: 700;
        letter-spacing: 1.2px; text-transform: uppercase;
    }
    .hero h1 { color: #ffffff !important; font-size: 36px; margin: 8px 0 6px 0; font-weight: 800; }
    .hero p { color: #e2e8f0 !important; margin: 0; font-size: 15px; }
    .section-heading {
        display: flex; align-items: center; gap: 10px; margin: 10px 0 4px 0;
    }
    .section-number {
        background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.4);
        border-radius: 8px; padding: 4px 10px; font-size: 12px; font-weight: 800;
    }
    .section-title { color: #f8fafc; font-size: 24px; font-weight: 750; }
    .section-note { color: #94a3b8; font-size: 13.5px; margin: 0 0 18px 2px; }
    div[data-testid="stMetric"] {
        background: #1e293b; border: 1px solid #334155;
        padding: 14px 16px; border-radius: 12px;
    }
    .stButton button, .stDownloadButton button { border-radius: 9px; }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


def section_heading(number, title, note=None):
    st.markdown(
        f'<div class="section-heading"><span class="section-number">{number}</span>'
        f'<span class="section-title">{title}</span></div>',
        unsafe_allow_html=True
    )
    if note:
        st.markdown(f'<p class="section-note">{note}</p>', unsafe_allow_html=True)


def classify_rainfall(value):
    if value < 1.0:
        return "Tidak Hujan (Cerah / Berawan)"
    elif value < 20.0:
        return "Hujan Ringan"
    elif value < 50.0:
        return "Hujan Sedang"
    elif value < 100.0:
        return "Hujan Lebat"
    return "Hujan Sangat Lebat / Ekstrem"


def baca_csv_pintar(nama_file):
    with open(nama_file, "r", encoding="utf-8", errors="ignore") as f:
        baris_awal = [f.readline() for _ in range(30)]
    skip = 0
    for idx, baris in enumerate(baris_awal):
        if "-END HEADER-" in baris:
            skip = idx + 1
            break
        if baris.lower().startswith(("time,", "date,", "tanggal,", "year,")):
            skip = idx
            break
    return pd.read_csv(nama_file, skiprows=skip)


data_dummy = pd.DataFrame({
    "Tanggal": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04"],
    "Suhu_C": [24.5, 23.1, 26.0, 22.8],
    "Kelembapan_%": list((80, 90, 75, 95)),
    "Curah_Hujan_mm": [12.4, 58.2, 2.0, 110.5]
})
data_dummy["Kategori"] = data_dummy["Curah_Hujan_mm"].apply(classify_rainfall)

st.markdown("""
<div class="hero">
    <div class="hero-kicker">Bidang Kebumian · Tema 07 · Kelompok B07 · Prodi Fisika</div>
    <h1>🌧️ RainPlan Bandung — Documentation Portal</h1>
    <p>Sistem Prediksi Curah Hujan Berbasis Machine Learning untuk Mendukung Perencanaan Aktivitas di Kota Bandung<br>
    <strong>Dosen Pengampu:</strong> Nanang Dwi Ardi, S.Si., M.T.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div style="background: rgba(56, 189, 248, 0.12); border: 1px solid rgba(56, 189, 248, 0.35); padding: 14px; border-radius: 12px; margin-bottom: 12px;">
        <div style="font-size: 11px; color: #7dd3fc; font-weight: 700; letter-spacing: 0.5px;">PRODI FISIKA • SEMESTER 1</div>
        <div style="font-size: 18px; color: #f8fafc; font-weight: 800; margin-top: 2px;">🧭 Menu Dokumentasi</div>
    </div>
    """, unsafe_allow_html=True)

    menu = st.radio(
        "Pilih bagian:",
        [
            "Ringkasan",
            "Algoritma & Source Code",
            "GUI & Simulasi",
            "Data & Analisis",
            "Flowchart & Sistem",
            "Laporan & Dokumentasi"
        ]
    )

    st.markdown("---")
    st.markdown("**📊 Progres Dokumentasi B07**")
    st.progress(88, text="88% — Data, ML & Prototipe Aktif")

    st.markdown("---")
    st.markdown("**👥 Anggota Kelompok B07**")
    st.info(
        "1. **Citra Suci Rachmawati**\n"
        "2. **Malik Fathan Annisyaf**\n"
        "3. **Muhammad Farrel Alfarisi**\n"
        "4. **Najya Belva Putri Bratania**"
    )
    st.caption("Dosen Pengampu:\nNanang Dwi Ardi, S.Si., M.T.")

if menu == "Ringkasan":
    section_heading("00", "Ringkasan proyek", "Gambaran menyeluruh sistem analisis dan prediksi curah hujan RainPlan Bandung.")
    st.write(
        "Proyek **RainPlan Bandung** dirancang untuk mengolah data meteorologi historis wilayah Kota Bandung "
        "(-6.9175°S, 107.6191°E) dari **Open-Meteo API** dan **NASA POWER**, melatih model *ensemble* "
        "**Random Forest** dan **HistGradientBoosting** untuk memprediksi curah hujan 7 hari ke depan (*t+1* s.d. *t+7*), "
        "serta menghubungkannya ke aplikasi perencanaan aktivitas masyarakat di Kota Bandung."
    )

    try:
        df_ringkas = baca_csv_pintar("data_openmeteo.csv")
        kol_hujan_r = [c for c in df_ringkas.columns if "precip" in c.lower() or "rain" in c.lower()][0]
        kol_tgl_r = df_ringkas.columns[0]
        jml_data = f"{len(df_ringkas):,} Hari"
        max_hujan = f"{pd.to_numeric(df_ringkas[kol_hujan_r], errors='coerce').max():.1f} mm"
        rentang_tgl = f"{df_ringkas[kol_tgl_r].iloc[0]} s.d. {df_ringkas[kol_tgl_r].iloc[-1]}"
    except Exception:
        jml_data, max_hujan, rentang_tgl = "2.522+ Hari", "110.5 mm", "2020-01-01 s.d. 2026"

    a, b, c = st.columns(3)
    a.metric("Total Observasi Historis", jml_data, "Wilayah Kota Bandung")
    b.metric("Curah Hujan Maksimum", max_hujan, "Rekor Harian")
    c.metric("Rentang Periode Data", rentang_tgl, "Open-Meteo & NASA")

    st.markdown("---")
    st.link_button("🚀 Buka Live Aplikasi RainPlan Bandung", "https://deplexo.com", type="primary")

    section_heading("01", "Peta dokumentasi sistem")
    cards = st.columns(3)
    with cards[0]:
        with st.container(border=True):
            st.markdown("**💻 01 · Algoritma & Source Code**")
            st.caption("Pipeline Python lengkap: akuisisi API, feature engineering, model RF & HGB, serta kode aplikasi GUI.")
    with cards[1]:
        with st.container(border=True):
            st.markdown("**🌦️ 02 · GUI & Simulasi**")
            st.caption("Dashboard Weather Bento Grid dari data asli, simulator parameter atmosfer, dan dokumentasi GUI RainPlan.")
    with cards[2]:
        with st.container(border=True):
            st.markdown("**📊 03 · Data & Analisis**")
            st.caption("Eksplorasi interaktif 2.522+ baris dataset Open-Meteo & NASA POWER beserta grafik distribusi.")

elif menu == "Algoritma & Source Code":
    section_heading("01", "Algoritma & source code", "Alur komputasi, kode model Machine Learning (Random Forest & HistGradientBoosting), dan kode aplikasi GUI.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Titik Koordinat", "Bandung", "-6.9175°S, 107.6191°E")
    c2.metric("Model ML", "RF & HGB", "Ensemble Regressor")
    c3.metric("Horizon Prediksi", "7 Hari", "t+1 s.d. t+7")
    c4.metric("Ambang Hujan", ">= 1.0 mm", "Klasifikasi BMKG")

    tab_alg, tab_ml, tab_gui = st.tabs(["🧠 1. Alur Algoritma", "🌲 2. Source Code Machine Learning", "🖥️ 3. Source Code Aplikasi GUI"])

    with tab_alg:
        st.subheader("Tahapan Pemrosesan & Pemodelan Data")
        steps = [
            ("1", "Akuisisi & Penggabungan Data", "Mengambil data historis harian Bandung (-6.9175, 107.6191) dari Open-Meteo API sejak 2020-01-01 dan menggabungkannya dengan dataset NASA POWER (konversi tekanan kPa ke hPa)."),
            ("2", "Pembersihan Data (Data Cleaning)", "Menyaring nilai anomali sensor (-900, NaN, RH > 100%, tekanan ekstrem) dan mengisi kekosongan menggunakan interpolasi linear."),
            ("3", "Rekayasa Fitur (Feature Engineering)", "Membentuk fitur musiman siklik (sin/cos Day-of-Year), fitur lag (1, 2, 3, 7, 14 hari), serta statistik rolling window (3, 7, 14 hari)."),
            ("4", "Pelatihan & Evaluasi Model", "Melatih Random Forest Regressor dan HistGradientBoosting Regressor dengan pembagian kronologis 80% data latih dan 20% data uji (MAE, RMSE, dan Akurasi)."),
            ("5", "Prediksi 7 Hari & Integrasi RainPlan", "Memprediksi curah hujan t+1 hingga t+7 dari rata-rata kedua model dan menyalurkannya ke aplikasi perencanaan aktivitas RainPlan Bandung.")
        ]
        for number, title, description in steps:
            with st.container(border=True):
                st.markdown(f"**{number}. {title}**")
                st.caption(description)

    with tab_ml:
        st.subheader("Kode Lengkap Pipeline Machine Learning (`model_ml.py`)")
        try:
            with open("model_ml.py", "r", encoding="utf-8") as f_ml:
            isi_kode_ml = f_ml.read()
            st.download_button("⬇️ Unduh File Python ML (model_ml.py)", data=isi_kode_ml, file_name="model_ml_b07.py", mime="text/x-python")
            st.code(isi_kode_ml, language="python")
        except Exception:
            st.warning("File `model_ml.py` belum ditemukan di GitHub.")

    with tab_gui:
        st.subheader("Kode Aplikasi RainPlan Bandung (`app_gui.py`)")
        try:
            with open("app_gui.py", "r", encoding="utf-8") as f_gui:
                isi_kode_gui = f_gui.read()
                st.download_button("⬇️ Unduh File Aplikasi GUI (app_gui.py)", data=isi_kode_gui, file_name="app_gui_b07.py", mime="text/x-python")
                st.code(isi_kode_gui, language="python")
         except Exception:
            st.info("⏳ Menunggu unggahan file app_gui.py ke GitHub (atau akses langsung prototipe web RainPlan Bandung melalui tombol di bawah).")
            st.markdown("---")
            col_link1, col_link2 = st.columns(2)
            with col_link1:
                st.link_button("📂 Repository GitHub Kelompok B07", "github.com", use_container_width=True)
            with col_link2:
                st.link_button("🌐 Buka Aplikasi RainPlan Bandung", "deplexo.com", type="primary", use_container_width=True)
