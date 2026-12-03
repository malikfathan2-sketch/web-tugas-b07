import base64
import streamlit as st
import pandas as pd

st.set_page_config(page_title="RainPlan Bandung | Proyek Fisika B07", page_icon="🌧️", layout="wide")

st.markdown("""
<style>
    .stApp { background: #0b132b; color: #f1f5f9; }
    [data-testid="stSidebar"] { background: #0f172a; border-right: 1px solid #1e293b; }
    [data-testid="stSidebar"] * { color: #e2e8f0 !important; }
    .hero { background: linear-gradient(125deg, #0284c7, #1e3a8a); padding: 26px 30px; border-radius: 16px; color: white; margin-bottom: 22px; border-left: 6px solid #38bdf8; }
    .hero-kicker { color: #bae6fd; font-size: 12px; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; }
    .hero h1 { color: #fff !important; font-size: 34px; margin: 6px 0; font-weight: 800; }
    .hero p { color: #e2e8f0 !important; margin: 0; font-size: 14.5px; }
    div[data-testid="stMetric"] { background: #1e293b; border: 1px solid #334155; padding: 14px; border-radius: 12px; }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

def classify_rainfall(v):
    if v < 1.0: return "Tidak Hujan (Cerah / Berawan)"
    elif v < 20.0: return "Hujan Ringan"
    elif v < 50.0: return "Hujan Sedang"
    elif v < 100.0: return "Hujan Lebat"
    return "Hujan Sangat Lebat / Ekstrem"

def baca_csv_pintar(nama_file):
    with open(nama_file, "r", encoding="utf-8", errors="ignore") as f:
        baris = [f.readline() for _ in range(30)]
    skip = 0
    for i, b in enumerate(baris):
        if "-END HEADER-" in b:
            skip = i + 1
            break
        if b.lower().startswith(("time,", "date,", "tanggal,", "year,")):
            skip = i
            break
    return pd.read_csv(nama_file, skiprows=skip)

data_dummy = pd.DataFrame({
    "Tanggal": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04"],
    "Suhu_C": [24.5, 23.1, 26.0, 22.8],
    "Kelembapan_%": list((80, 90, 75, 95)),
    "Curah_Hujan_mm": [12.4, 58.2, 2.0, 110.5]
})

st.markdown("""
<div class="hero">
    <div class="hero-kicker">Bidang Kebumian · Tema 07 · Kelompok B07 · Prodi Fisika</div>
    <h1>🌧️ RainPlan Bandung — Documentation Portal</h1>
    <p>Sistem Prediksi Curah Hujan Berbasis Machine Learning untuk Mendukung Perencanaan Aktivitas di Kota Bandung<br>
    <strong>Dosen Pengampu:</strong> Nanang Dwi Ardi, S.Si., M.T.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🧭 Menu Dokumentasi B07")
    menu = st.radio("Pilih bagian:", ["Ringkasan", "Algoritma & Source Code", "GUI & Simulasi", "Data & Analisis", "Flowchart & Sistem", "Laporan & Dokumentasi"])
    st.markdown("---")
    st.progress(88, text="Progres: 88% Siap")
    st.markdown("**👥 Anggota Kelompok B07**")
    st.info("1. **Citra Suci Rachmawati**\n2. **Malik Fathan Annisyaf**\n3. **Muhammad Farrel Alfarisi**\n4. **Najya Belva Putri Bratania**")
    st.caption("Dosen Pengampu:\nNanang Dwi Ardi, S.Si., M.T.")
if menu == "Ringkasan":
    st.header("00 · Ringkasan Proyek RainPlan Bandung")
    st.write("Sistem pengolahan data meteorologi historis Kota Bandung (-6.9175°S, 107.6191°E) dari **Open-Meteo API** dan **NASA POWER**, menggunakan model *ensemble* **Random Forest** dan **HistGradientBoosting** untuk memprediksi curah hujan 7 hari ke depan yang terhubung ke aplikasi **RainPlan Bandung**.")
    try:
        df_r = baca_csv_pintar("data_openmeteo.csv")
        kh = [c for c in df_r.columns if "precip" in c.lower() or "rain" in c.lower()][0]
        jml, maks, rtg = f"{len(df_r):,} Hari", f"{pd.to_numeric(df_r[kh], errors='coerce').max():.1f} mm", f"{df_r[df_r.columns[0]].iloc[0]} s.d. {df_r[df_r.columns[0]].iloc[-1]}"
    except Exception:
        jml, maks, rtg = "2.522+ Hari", "110.5 mm", "2020-01-01 s.d. 2026"
    a, b, c = st.columns(3)
    a.metric("Total Observasi Historis", jml, "Kota Bandung")
    b.metric("Curah Hujan Maksimum", maks, "Rekor Harian")
    c.metric("Rentang Periode Data", rtg, "Open-Meteo & NASA")
    st.link_button("🚀 Buka Live Aplikasi RainPlan Bandung", "https://deplexo.com", type="primary")

elif menu == "Algoritma & Source Code":
    st.header("01 · Algoritma & Source Code")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Koordinat", "Bandung", "-6.9175°S, 107.6191°E")
    c2.metric("Model ML", "RF & HGB", "Ensemble Regressor")
    c3.metric("Horizon", "7 Hari", "t+1 s.d. t+7")
    c4.metric("Ambang Hujan", ">= 1.0 mm", "Standar BMKG")
    t1, t2, t3 = st.tabs(["🧠 1. Alur Algoritma", "🌲 2. Kode Machine Learning", "🖥️ 3. Kode Aplikasi GUI"])
    with t1:
        st.markdown("1. **Akuisisi Data:** Mengambil data historis Bandung dari Open-Meteo API & NASA POWER.\n2. **Data Cleaning:** Pembersihan anomali sensor (-900, NaN, RH > 100%) dan interpolasi linear.\n3. **Feature Engineering:** Fitur siklik musiman (sin/cos DOY), fitur lag (1–14 hari), dan rolling window.\n4. **Pelatihan & Evaluasi:** Pembagian kronologis 80% latih / 20% uji (MAE, RMSE, Akurasi).\n5. **Prediksi & Integrasi:** Prediksi 7 hari ke depan yang disalurkan ke RainPlan Bandung.")
    with t2:
        try:
            with open("model_ml.py", "r", encoding="utf-8") as f:
                kode_ml = f.read()
            st.download_button("⬇️ Unduh File ML (model_ml.py)", data=kode_ml, file_name="model_ml_b07.py")
            st.code(kode_ml, language="python")
        except Exception:
            st.warning("File `model_ml.py` belum ditemukan di GitHub.")
    with t3:
        try:
            with open("app_gui.py", "r", encoding="utf-8") as f:
                kode_gui = f.read()
            st.download_button("⬇️ Unduh File GUI (app_gui.py)", data=kode_gui, file_name="app_gui_b07.py")
            st.code(kode_gui, language="python")
        except Exception:
            st.info("⏳ Menunggu unggahan file `app_gui.py` ke GitHub.")
    st.link_button("🌐 Buka Aplikasi RainPlan Bandung", "https://deplexo.com", type="primary")

elif menu == "GUI & Simulasi":
    st.header("02 · GUI & Simulasi RainPlan Bandung")
    st.link_button("🌐 Coba Langsung Aplikasi RainPlan Bandung", "https://deplexo.com", type="primary")
    mode = st.radio("Sumber Data Dashboard:", ["🌐 Data Asli Open-Meteo", "🛰️ Data Asli NASA POWER", "🎛️ Simulasi Manual (Slider)"], horizontal=True)
    if mode in ["🌐 Data Asli Open-Meteo", "🛰️ Data Asli NASA POWER"]:
        nama_csv = "data_openmeteo.csv" if "Open-Meteo" in mode else "data_nasa.csv"
        try:
            dfs = baca_csv_pintar(nama_csv)
            ks = [c for c in dfs.columns if any(k in c.lower() for k in ["temp", "t2m"])][0]
            kl = [c for c in dfs.columns if any(k in c.lower() for k in ["humid", "rh2m"])][0]
            kh = [c for c in dfs.columns if any(k in c.lower() for k in ["precip", "rain", "prectot"])][0]
            kp = [c for c in dfs.columns if any(k in c.lower() for k in ["press", "ps"])]
            suhu_c = round(float(pd.to_numeric(dfs[ks], errors="coerce").mean()), 1)
            kelembapan = round(float(pd.to_numeric(dfs[kl], errors="coerce").mean()), 1)
            hv = pd.to_numeric(dfs[kh], errors="coerce")
            hujan_mm = round(float(hv[hv > 0].mean()), 1)
            vp = float(pd.to_numeric(dfs[kp[0]], errors="coerce").mean()) if kp else 1013.2
            tekanan = round(vp * 10 if vp < 200 else vp, 1)
            lbl = f"Rata-rata historis ({nama_csv})"
        except Exception:
            suhu_c, kelembapan, hujan_mm, tekanan, lbl = 23.8, 84.0, 14.2, 1013.2, "Data referensi"
    else:
        c1, c2, c3, c4 = st.columns(4)
        suhu_c = c1.slider("🌡️ Suhu (°C)", 15.0, 38.0, 22.0, 0.5)
        kelembapan = c2.slider("💧 Kelembapan (%)", 30.0, 100.0, 96.0, 1.0)
        hujan_mm = c3.slider("🌧️ Hujan (mm)", 0.0, 150.0, 18.5, 0.5)
        tekanan = c4.slider("🧭 Tekanan (hPa)", 990.0, 1030.0, 1014.0, 0.5)
        lbl = "Simulasi Manual"
    titik_embun = round(suhu_c - ((100 - kelembapan) / 5.0), 1)
    kat = classify_rainfall(hujan_mm)
    pbar = min(int((hujan_mm / 120.0) * 100), 100)
    st.markdown(f'<div style="background:#131c31;border:1px solid #23304d;border-radius:16px;padding:20px;margin:12px 0;"><div style="display:flex;justify-content:space-between;"><span style="color:#94a3b8;font-size:13px;">Status Presipitasi BMKG</span><span style="color:#7dd3fc;font-size:12px;">{lbl}</span></div><div style="display:flex;justify-content:space-between;margin:8px 0;"><span style="font-size:24px;font-weight:800;">{kat}</span><span style="color:#38bdf8;font-size:26px;font-weight:800;">{hujan_mm:.1f} mm/hari</span></div><div style="background:linear-gradient(90deg,#38bdf8,#4ade80,#facc15,#ef4444);height:8px;border-radius:10px;position:relative;"><div style="width:14px;height:14px;background:white;border:3px solid #0f172a;border-radius:50%;position:absolute;top:-3px;left:calc({pbar}% - 7px);"></div></div></div>', unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("🌡️ Suhu Udara", f"{suhu_c:.1f} °C")
    m2.metric("💧 Kelembapan", f"{kelembapan:.0f} %")
    m3.metric("🌫️ Titik Embun", f"{titik_embun} °C")
    m4.metric("🧭 Tekanan Udara", f"{tekanan:.0f} hPa")
    g1, g2 = st.columns(2)
    with g1:
        st.markdown("**🎨 Mockup Antarmuka**")
        for ext in ["png", "jpg", "jpeg"]:
            try:
                st.image(f"mockup_gui.{ext}", use_container_width=True)
                break
            except Exception: pass
        else: st.info("⏳ Menunggu `mockup_gui.png` / `.jpg` di GitHub.")
    with g2:
        st.markdown("**🖥️ Screenshot Hasil Aplikasi**")
        for ext in ["png", "jpg", "jpeg"]:
            try:
                st.image(f"hasil_gui.{ext}", use_container_width=True)
                break
            except Exception: pass
        else: st.info("⏳ Menunggu `hasil_gui.png` / `.jpg` di GitHub.")
elif menu == "Data & Analisis":
    st.header("03 · Data & Analisis")
    sumber = st.radio("Sumber Dataset:", ["🌐 Open-Meteo Dataset", "🛰️ NASA POWER Dataset", "📂 Unggah CSV Lain"], horizontal=True)
    if sumber == "🌐 Open-Meteo Dataset":
        try: df = baca_csv_pintar("data_openmeteo.csv")
        except Exception: df = data_dummy.copy()
    elif sumber == "🛰️ NASA POWER Dataset":
        try: df = baca_csv_pintar("data_nasa.csv")
        except Exception: df = data_dummy.copy()
    else:
        up = st.file_uploader("Unggah CSV", type=["csv"])
        df = pd.read_csv(up) if up else data_dummy.copy()
    st.dataframe(df, use_container_width=True, hide_index=True)
    num_cols = df.select_dtypes(include="number").columns.tolist()
    if num_cols:
        col = st.selectbox("Pilih parameter analisis:", num_cols)
        vals = pd.to_numeric(df[col], errors="coerce").dropna()
        x1, x2, x3, x4 = st.columns(4)
        x1.metric("Mean", f"{vals.mean():.2f}")
        x2.metric("Median", f"{vals.median():.2f}")
        x3.metric("Maksimum", f"{vals.max():.2f}")
        x4.metric("Jumlah Data", f"{len(vals)}")
        st.line_chart(vals.reset_index(drop=True), use_container_width=True)

elif menu == "Flowchart & Sistem":
    st.header("04 · Flowchart & Sistem")
    def show_flow(nama, judul):
        for ext in ["jpg", "jpeg", "png"]:
            try:
                st.image(f"{nama}.{ext}", caption=judul, use_container_width=True)
                return
            except Exception: pass
        try:
            with open(f"{nama}.pdf", "rb") as f:
                b = f.read()
            st.download_button(f"⬇️ Unduh {judul} (.PDF)", data=b, file_name=f"{nama}.pdf")
        except Exception:
            st.info(f"⏳ Menunggu file `{nama}.jpg` / `.png` / `.pdf` di GitHub.")
    f1, f2 = st.tabs(["🌲 1. Flowchart Machine Learning", "🖥️ 2. Flowchart Aplikasi RainPlan"])
    with f1: show_flow("flowchart_ml", "Flowchart Model Machine Learning — Kelompok B07")
    with f2: show_flow("flowchart_gui", "Flowchart Aplikasi RainPlan Bandung — Kelompok B07")

elif menu == "Laporan & Dokumentasi":
    st.header("05 · Laporan & Dokumentasi")
    with st.expander("📖 1. Latar Belakang & Konsep Fisika", expanded=True):
        st.write("Curah hujan merupakan variabel utama siklus hidrologi dan termodinamika atmosfer. Kota Bandung (-6.9175°S, 107.6191°E) memiliki topografi cekungan dengan variabilitas hujan tinggi. Proyek **RainPlan Bandung** mengolah data observasi satelit dan stasiun cuaca menggunakan fisika komputasi serta *Machine Learning* untuk mendukung perencanaan aktivitas harian masyarakat.")
    with st.expander("🎯 2. Tujuan Proyek", expanded=True):
        st.markdown("1. Mengintegrasikan dataset harian Bandung dari **Open-Meteo API** dan **NASA POWER** sejak 2020.\n2. Mengklasifikasikan intensitas hujan harian berdasarkan standar **BMKG** (ambang >= 1.0 mm).\n3. Memprediksi curah hujan 7 hari ke depan dengan *ensemble* **Random Forest** dan **HistGradientBoosting**.\n4. Menyajikan hasil prediksi dalam aplikasi interaktif **RainPlan Bandung**.")
    with st.expander("⚙️ 3. Metodologi & Evaluasi", expanded=True):
        st.markdown("- **Preprocessing & Feature Engineering:** Pembersihan anomali sensor, konversi tekanan kPa ke hPa, fitur siklik musiman (sin/cos DOY), lag 1–14 hari, dan rolling statistics.\n- **Evaluasi Model:** Pembagian kronologis 80% data latih dan 20% data uji menggunakan metrik **MAE**, **RMSE**, dan **Akurasi Hujan**.")
    with st.expander("📚 4. Referensi"):
        st.markdown("1. BMKG — Standar Klasifikasi Intensitas Curah Hujan Harian.\n2. Open-Meteo Historical Weather API (`open-meteo.com`).\n3. NASA Langley Research Center POWER Project (`power.larc.nasa.gov`).\n4. Breiman, L. (2001). *Random Forests*, Machine Learning.")
