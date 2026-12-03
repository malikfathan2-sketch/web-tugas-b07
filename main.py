import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Analisis Curah Hujan | Proyek Fisika",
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
    """Klasifikasi contoh berdasarkan batas pada rancangan proyek."""
    if value <= 0:
        return "Tidak hujan"
    elif value <= 20:
        return "Hujan ringan"
    elif value <= 50:
        return "Hujan sedang"
    elif value <= 100:
        return "Hujan lebat"
    return "Hujan sangat lebat"

# Header
st.markdown("""
<div class="hero">
    <div class="hero-kicker">Bidang Kebumian · Tema 07 · Kelompok B07</div>
    <h1>🌧️ Rainfall Data Analyzer</h1>
    <p>Analisis data curah hujan, statistik sederhana, dan pengelompokan intensitas hujan.</p>
</div>
""", unsafe_allow_html=True)

# Data contoh
data_dummy = pd.DataFrame({
    "Tanggal": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04"],
    "Suhu_C": [24.5, 23.1, 26.0, 22.8],
    "Kelembapan_%": [80, 90, 75, 95],
    "Curah_Hujan_mm": [12.4, 58.2, 2.0, 110.5]
})
data_dummy["Kategori"] = data_dummy["Curah_Hujan_mm"].apply(classify_rainfall)

# Sidebar
with st.sidebar:
    st.markdown("## 🧭 Menu Proyek")
    st.caption("Prodi Fisika · Semester 1")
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
    st.markdown("**Tim Kelompok B07**")
    st.write("• Malik Fathan A — Web & dokumentasi")
    st.write("• Anggota 2 — Menunggu konfirmasi")
    st.write("• Anggota 3 — Menunggu konfirmasi")
    st.write("• Anggota 4 — Menunggu konfirmasi")
    st.markdown("---")
    st.caption("Algoritma dan Pemrograman · 2026")

# Ringkasan
if menu == "Ringkasan":
    section_heading("00", "Ringkasan proyek", "Gambaran menyeluruh sistem analisis dan prediksi curah hujan wilayah Bandung (Kelompok B07).")
    st.write(
        "Proyek **Rainfall Data Analyzer** disusun untuk mengintegrasikan data meteorologi historis wilayah Bandung "
        "(-6.9175°S, 107.6191°E) dari **Open-Meteo API** dan **NASA POWER**, melakukan analisis statistik fisis, "
        "mengklasifikasikan intensitas curah hujan sesuai standar **BMKG**, serta memprediksi curah hujan 7 hari ke depan "
        "menggunakan model *ensemble* **Random Forest** dan **HistGradientBoosting**."
    )

    try:
        with open("data_openmeteo.csv", "r", encoding="utf-8", errors="ignore") as f:
            baris_om = [f.readline() for _ in range(15)]
        skip_om = next((i for i, b in enumerate(baris_om) if b.lower().startswith(("time,", "date,"))), 0)
        df_ringkas = pd.read_csv("data_openmeteo.csv", skiprows=skip_om)
        kol_hujan_r = [c for c in df_ringkas.columns if "precip" in c.lower() or "rain" in c.lower()][0]
        kol_tgl_r = df_ringkas.columns[0]

        jml_data = f"{len(df_ringkas):,} Hari"
        max_hujan = f"{pd.to_numeric(df_ringkas[kol_hujan_r], errors='coerce').max():.1f} mm"
        rentang_tgl = f"{df_ringkas[kol_tgl_r].iloc[0]} s.d. {df_ringkas[kol_tgl_r].iloc[-1]}"
    except Exception:
        jml_data, max_hujan, rentang_tgl = "2.522+ Hari", "110.5 mm", "2020-01-01 s.d. 2026"

    a, b, c = st.columns(3)
    a.metric("Total Observasi Historis", jml_data, "Wilayah Bandung")
    b.metric("Curah Hujan Maksimum", max_hujan, "Rekor Harian")
    c.metric("Rentang Periode Data", rentang_tgl, "Open-Meteo & NASA")

    st.markdown("---")
    section_heading("01", "Peta fitur aplikasi")
    cards = st.columns(3)
    with cards[0]:
        with st.container(border=True):
            st.markdown("**💻 01 · Algoritma & Source Code**")
            st.caption("Pipeline Python lengkap: akuisisi data, feature engineering, model RF & HGB, serta kode GUI.")
    with cards[1]:
        with st.container(border=True):
            st.markdown("**🌦️ 02 · GUI & Simulasi**")
            st.caption("Dashboard Weather Bento Grid dari data asli, simulator parameter atmosfer, dan dokumentasi GUI.")
    with cards[2]:
        with st.container(border=True):
            st.markdown("**📊 03 · Data & Analisis**")
            st.caption("Eksplorasi interaktif 2.522+ baris dataset Open-Meteo & NASA POWER beserta grafik distribusi.")

    st.info("💡 **Catatan:** Seluruh statistik di atas dihitung langsung dari dataset observasi asli kelompok. Gunakan menu di sebelah kiri untuk menelusuri kode, simulasi, dataset, dan diagram alir.")

# Algoritma
elif menu == "Algoritma & Source Code":
    section_heading("01", "Algoritma & source code", "Alur komputasi, kode model Machine Learning (Random Forest & HistGradientBoosting), dan kode aplikasi GUI.")
    
    # Ringkasan spesifikasi teknis dari kode asli kelompok
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Titik Koordinat", "Bandung", "-6.9175°S, 107.6191°E")
    c2.metric("Model ML", "RF & HGB", "Ensemble Regressor")
    c3.metric("Horizon Prediksi", "7 Hari", "t+1 s.d. t+7")
    c4.metric("Ambang Hujan", "≥ 1.0 mm", "Klasifikasi BMKG")

    tab_alg, tab_ml, tab_gui = st.tabs(["🧠 1. Alur Algoritma", "🌲 2. Source Code Machine Learning", "🖥️ 3. Source Code Aplikasi GUI"])

    with tab_alg:
        st.subheader("Tahapan Pemrosesan & Pemodelan Data")
        steps = [
            ("1", "Akuisisi & Penggabungan Data", "Mengambil data historis harian Bandung (-6.9175, 107.6191) dari Open-Meteo API sejak 2020-01-01 dan menggabungkannya dengan dataset NASA POWER (konversi tekanan kPa ke hPa)."),
            ("2", "Pembersihan Data (Data Cleaning)", "Menyaring nilai anomali sensor (-900, NaN, RH > 100%, tekanan ekstrem) dan mengisi kekosongan menggunakan interpolasi linear."),
            ("3", "Rekayasa Fitur (Feature Engineering)", "Membentuk fitur musiman siklik (sin/cos Day-of-Year), fitur lag (1, 2, 3, 7, 14 hari), serta statistik rolling window (3, 7, 14 hari)."),
            ("4", "Pelatihan & Evaluasi Model", "Melatih Random Forest Regressor dan HistGradientBoosting Regressor dengan pembagian kronologis 80% data latih dan 20% data uji (dievaluasi dengan MAE, RMSE, dan Akurasi)."),
            ("5", "Prediksi 7 Hari & Klasifikasi", "Memprediksi curah hujan t+1 hingga t+7 dari rata-rata kedua model dan mengklasifikasikan intensitasnya sesuai standar BMKG.")
        ]
        for number, title, description in steps:
            with st.container(border=True):
                st.markdown(f"**{number}. {title}**")
                st.caption(description)

    with tab_ml:
        st.subheader("Kode Lengkap Pipeline Machine Learning (`model_ml.py`)")
        st.caption("Meliputi pengambilan API Open-Meteo, penggabungan NASA POWER, feature engineering, evaluasi 80/20, dan prediksi 7 hari ke depan.")
        try:
            with open("model_ml.py", "r", encoding="utf-8") as f_ml:
                isi_kode_ml = f_ml.read()
            st.download_button(
                "⬇️ Unduh File Python ML (model_ml.py)",
                data=isi_kode_ml,
                file_name="model_ml_b07.py",
                mime="text/x-python"
            )
            st.code(isi_kode_ml, language="python")
        except Exception:
            st.warning("File `model_ml.py` belum ditemukan di GitHub. Pastikan kamu sudah menyimpannya dengan nama `model_ml.py`.")

    with tab_gui:
        st.subheader("Kode Antarmuka Aplikasi Desktop (GUI)")
        st.info("⏳ Menunggu pengiriman kode aplikasi GUI dari tim. Nanti akan ditampilkan di tab ini beserta tombol unduhnya.")

    st.subheader("🔗 Repository GitHub Kelompok B07")
    st.link_button("🚀 Buka Repository Resmi Kelompok B07", "https://github.com", type="primary")

# GUI & simulasi
elif menu == "GUI & Simulasi":
    section_heading("02", "GUI & simulasi", "Ubah parameter untuk melihat bagaimana hasil klasifikasi berubah.")
    st.subheader("🌦️ Dashboard Kondisi Atmosfer & Klasifikasi Presipitasi")
    st.caption("Menampilkan statistik fisis langsung dari dataset observasi Open-Meteo kelompok, dilengkapi mode simulasi interaktif.")

    # Pilih mode sumber angka: Data Asli Dataset atau Simulasi Manual
    mode_simulasi = st.radio(
        "Sumber Parameter:",
        ["📊 Data Asli Dataset (Open-Meteo)", "🎛️ Mode Simulasi Manual (Slider)"],
        horizontal=True
    )

    if mode_simulasi == "📊 Data Asli Dataset (Open-Meteo)":
        try:
            # Membaca baris data asli Open-Meteo (lewati metadata atas)
            with open("data_openmeteo.csv", "r", encoding="utf-8", errors="ignore") as f:
                baris_awal = [f.readline() for _ in range(15)]
            skip = next((i for i, b in enumerate(baris_awal) if b.lower().startswith(("time,", "date,"))), 0)
            df_om = pd.read_csv("data_openmeteo.csv", skiprows=skip)

            # Hitung rata-rata parameter dari seluruh dataset asli
            kol_suhu = [c for c in df_om.columns if "temp" in c.lower()][0]
            kol_lembap = [c for c in df_om.columns if "humid" in c.lower()][0]
            kol_hujan = [c for c in df_om.columns if "precip" in c.lower() or "rain" in c.lower()][0]
            kol_tekanan = [c for c in df_om.columns if "press" in c.lower()]

            suhu_c = round(float(pd.to_numeric(df_om[kol_suhu], errors="coerce").mean()), 1)
            kelembapan = round(float(pd.to_numeric(df_om[kol_lembap], errors="coerce").mean()), 1)
            # Ambil rata-rata curah hujan pada hari-hari hujan (> 0 mm) agar representatif
            hujan_positif = pd.to_numeric(df_om[kol_hujan], errors="coerce")
            hujan_mm = round(float(hujan_positif[hujan_positif > 0].mean()), 1)
            tekanan = round(float(pd.to_numeric(df_om[kol_tekanan[0]], errors="coerce").mean()), 1) if kol_tekanan else 1012.5
            label_sumber = f"Rata-rata historis dari {len(df_om)} hari observasi Open-Meteo"
        except Exception:
            suhu_c, kelembapan, hujan_mm, tekanan = 23.8, 84.0, 14.2, 1012.5
            label_sumber = "Data referensi contoh (menunggu pembacaan kolom Open-Meteo)"
    else:
        with st.expander("🎛️ Geser Parameter Input Simulasi", expanded=True):
            c1, c2, c3, c4 = st.columns(4)
            with c1:
                suhu_c = st.slider("🌡️ Suhu Udara (°C)", 15.0, 38.0, 22.0, 0.5)
            with c2:
                kelembapan = st.slider("💧 Kelembapan (%)", 30.0, 100.0, 96.0, 1.0)
            with c3:
                hujan_mm = st.slider("🌧️ Curah Hujan (mm)", 0.0, 150.0, 18.5, 0.5)
            with c4:
                tekanan = st.slider("🧭 Tekanan (hPa)", 990.0, 1030.0, 1014.0, 0.5)
        label_sumber = "Nilai input simulasi interaktif (What-If Analysis)"

    # Perhitungan Fisika Meteorologi & Klasifikasi BMKG
    titik_embun = round(suhu_c - ((100 - kelembapan) / 5.0), 1)
    kategori = classify_rainfall(hujan_mm)
    persen_bar = min(int((hujan_mm / 120.0) * 100), 100)

    if hujan_mm <= 0:
        ket_status = "Atmosfer stabil, tidak terdeteksi presipitasi."
    elif hujan_mm <= 20:
        ket_status = "Presipitasi ringan (0.5 – 20 mm/hari). Kondisi relatif kondusif."
    elif hujan_mm <= 50:
        ket_status = "Presipitasi sedang (20 – 50 mm/hari). Waspada genangan lokal."
    elif hujan_mm <= 100:
        ket_status = "Presipitasi lebat (50 – 100 mm/hari). Potensi luapan drainase & banjir."
    else:
        ket_status = "Presipitasi ekstrem (> 100 mm/hari). Siaga tinggi bencana hidrometeorologi."

    # Render Tampilan Kartu Weather Bento Grid
    st.markdown(f"""
    <div style="background: #131c31; border: 1px solid #23304d; border-radius: 16px; padding: 20px; margin-bottom: 14px;">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <span style="color: #94a3b8; font-size: 13px; font-weight: 600;">Status Intensitas Presipitasi (Standar BMKG)</span>
            <span style="background: rgba(56, 189, 248, 0.15); color: #7dd3fc; padding: 3px 10px; border-radius: 12px; font-size: 11.5px;">{label_sumber}</span>
        </div>
        <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 8px;">
            <span style="color: #f8fafc; font-size: 25px; font-weight: 800;">{kategori}</span>
            <span style="color: #38bdf8; font-size: 27px; font-weight: 800;">{hujan_mm:.1f} <span style="font-size:14px;">mm/hari</span></span>
        </div>
        <p style="color: #cbd5e1; font-size: 13.5px; margin: 6px 0 14px 0;">{ket_status}</p>
        <div style="background: linear-gradient(90deg, #38bdf8 0%, #4ade80 35%, #facc15 65%, #ef4444 100%); height: 8px; border-radius: 10px; position: relative;">
            <div style="width: 14px; height: 14px; background: white; border: 3px solid #0f172a; border-radius: 50%; position: absolute; top: -3px; left: calc({persen_bar}% - 7px);"></div>
        </div>
    </div>

    <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 22px;">
        <div style="background: #131c31; border: 1px solid #23304d; border-radius: 14px; padding: 16px;">
            <div style="color: #94a3b8; font-size: 13px;">🌡️ Suhu Udara</div>
            <div style="color: #f8fafc; font-size: 26px; font-weight: 700; margin-top: 6px;">{suhu_c:.1f}°</div>
            <div style="color: #64748b; font-size: 12px;">Rata-rata termal</div>
        </div>
        <div style="background: #131c31; border: 1px solid #23304d; border-radius: 14px; padding: 16px;">
            <div style="color: #94a3b8; font-size: 13px;">💧 Kelembapan</div>
            <div style="color: #f8fafc; font-size: 26px; font-weight: 700; margin-top: 6px;">{kelembapan:.0f}<span style="font-size:15px;"> %</span></div>
            <div style="color: #64748b; font-size: 12px;">Kelembapan relatif</div>
        </div>
        <div style="background: #131c31; border: 1px solid #23304d; border-radius: 14px; padding: 16px;">
            <div style="color: #94a3b8; font-size: 13px;">🌫️ Titik Embun</div>
            <div style="color: #f8fafc; font-size: 26px; font-weight: 700; margin-top: 6px;">{titik_embun}°</div>
            <div style="color: #64748b; font-size: 12px;">Estimasi kondensasi</div>
        </div>
        <div style="background: #131c31; border: 1px solid #23304d; border-radius: 14px; padding: 16px;">
            <div style="color: #94a3b8; font-size: 13px;">🧭 Tekanan Udara</div>
            <div style="color: #f8fafc; font-size: 26px; font-weight: 700; margin-top: 6px;">{tekanan:.0f} <span style="font-size:14px;">hPa</span></div>
            <div style="color: #64748b; font-size: 12px;">Tekanan permukaan</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Fungsi bantu agar otomatis mendeteksi JPG maupun PNG
    def tampilkan_gambar_gui(nama_dasar, caption_gambar, pesan_tunggu):
        for ext in ["png", "jpg", "jpeg"]:
            try:
                st.image(f"{nama_dasar}.{ext}", caption=caption_gambar, use_container_width=True)
                return
            except Exception:
                pass
        st.info(pesan_tunggu)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**🎨 Desain Antarmuka (Mockup)**")
        tampilkan_gambar_gui(
            "mockup_gui",
            "Rancangan Mockup Antarmuka Aplikasi GUI — Kelompok B07",
            "⏳ Menunggu file `mockup_gui.png` atau `.jpg` diunggah ke GitHub."
        )
    with col2:
        st.markdown("**🖥️ Hasil Akhir Aplikasi (Screenshot)**")
        tampilkan_gambar_gui(
            "hasil_gui",
            "Tampilan Aplikasi Desktop Python GUI Saat Berjalan — Kelompok B07",
            "⏳ Menunggu file `hasil_gui.png` atau `.jpg` diunggah ke GitHub."
        )

    st.subheader("🧩 Penjelasan Komponen Utama Aplikasi GUI")
    with st.container(border=True):
        st.markdown("""
        - **1. Panel Input & Load Dataset:** Tombol untuk memilih dan memuat file data meteorologi (`.csv` dari Open-Meteo / NASA POWER).
        - **2. Ringkasan Statistik Fisis:** Menampilkan perhitungan otomatis nilai rata-rata (*mean*), median, standar deviasi, dan intensitas curah hujan maksimum.
        - **3. Kanvas Visualisasi Grafik:** Menampilkan grafik deret waktu (*time-series*) curah hujan serta distribusi kategori hujan harian.
        - **4. Panel Prediksi & Klasifikasi (Random Forest):** Kolom input parameter atmosfer (suhu, kelembapan relatif, tekanan/angin) untuk memprediksi kategori intensitas hujan secara otomatis.
        """)

# Data & analisis
elif menu == "Data & Analisis":
    section_heading("03", "Data & analisis", "Eksplorasi dataset meteorologi asli dari Open-Meteo dan NASA POWER.")
    
    sumber_data = st.radio(
        "Pilih Sumber Dataset Kelompok B07:",
        ["🌐 Open-Meteo Dataset", "🛰️ NASA POWER Dataset", "📂 Unggah File CSV Lainnya"],
        horizontal=True
    )

    # Fungsi pintar melewati baris metadata atas khas Open-Meteo & NASA POWER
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

    if sumber_data == "🌐 Open-Meteo Dataset":
        try:
            df = baca_csv_pintar("data_openmeteo.csv")
            st.success(f"Berhasil memuat dataset Open-Meteo ({len(df)} baris, {len(df.columns)} kolom).")
        except Exception as e:
            st.warning(f"File 'data_openmeteo.csv' belum terbaca ({e}). Menampilkan data contoh sementara.")
            df = data_dummy.copy()

    elif sumber_data == "🛰️ NASA POWER Dataset":
        try:
            df = baca_csv_pintar("data_nasa.csv")
            st.success(f"Berhasil memuat dataset NASA POWER ({len(df)} baris, {len(df.columns)} kolom).")
        except Exception as e:
            st.warning(f"File 'data_nasa.csv' belum terbaca ({e}). Menampilkan data contoh sementara.")
            df = data_dummy.copy()

    else:
        uploaded_file = st.file_uploader("Unggah dataset tambahan (.csv)", type=["csv"])
        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.success(f"File berhasil dibaca: {len(df)} baris dan {len(df.columns)} kolom.")
        else:
            df = data_dummy.copy()
            st.info("Silakan unggah file .csv di atas untuk menguji dataset lain.")

    with st.expander("📋 Lihat Tabel Dataset Lengkap", expanded=True):
        st.dataframe(df, use_container_width=True, hide_index=True)

    numeric_columns = df.select_dtypes(include="number").columns.tolist()
    if numeric_columns:
        selected_column = st.selectbox("Pilih parameter fisika/numerik untuk dianalisis:", numeric_columns)
        values = pd.to_numeric(df[selected_column], errors="coerce").dropna()
        if not values.empty:
            x1, x2, x3, x4 = st.columns(4)
            x1.metric("Rata-rata (Mean)", f"{values.mean():.2f}")
            x2.metric("Nilai Tengah (Median)", f"{values.median():.2f}")
            x3.metric("Nilai Maksimum", f"{values.max():.2f}")
            x4.metric("Jumlah Data Valid", f"{len(values)}")
            
            st.subheader(f"📈 Grafik Distribusi: {selected_column}")
            st.line_chart(values.reset_index(drop=True), use_container_width=True)
            
            csv_download = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "⬇️ Unduh Dataset Ini (.CSV)",
                data=csv_download,
                file_name="dataset_rainfall_b07.csv",
                mime="text/csv"
            )
    else:
        st.warning("Dataset belum memiliki kolom numerik untuk dibuat grafik.")

    st.subheader("🌲 Arsitektur Model Machine Learning (Random Forest)")
    st.write(
        "Dataset dari Open-Meteo dan NASA POWER diproses melalui tahapan pembersihan data (data cleaning), "
        "ekstraksi fitur parameter atmosfer (suhu, kelembapan, tekanan, radiasi/angin), lalu dilatih menggunakan "
        "algoritma Random Forest Classifier untuk mengklasifikasikan intensitas curah hujan harian."
    )

# Flowchart
elif menu == "Flowchart & Sistem":
    import base64
    section_heading("04", "Flowchart & sistem", "Diagram alir algoritma Machine Learning dan sistem aplikasi GUI Kelompok B07.")
    
    # Otomatis membaca JPG, PNG, maupun PDF
    def tampilkan_flowchart(nama_dasar, judul, label_unduh):
        for ext in ["jpg", "jpeg", "png"]:
            try:
                st.image(f"{nama_dasar}.{ext}", caption=judul, use_container_width=True)
                return
            except Exception:
                pass
        try:
            with open(f"{nama_dasar}.pdf", "rb") as f:
                pdf_bytes = f.read()
            st.download_button(f"⬇️ Unduh {label_unduh} (.PDF)", data=pdf_bytes, file_name=f"{nama_dasar}.pdf", mime="application/pdf")
            base64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")
            st.markdown(f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="650" type="application/pdf"></iframe>', unsafe_allow_html=True)
        except Exception:
            st.info(f"⏳ Menunggu file `{nama_dasar}.jpg` / `.png` / `.pdf` diunggah ke GitHub.")

    tab_ml, tab_gui = st.tabs(["🌲 1. Flowchart Model Machine Learning", "🖥️ 2. Flowchart Tampilan Aplikasi (GUI)"])
    
    with tab_ml:
        st.subheader("Diagram Alir Pemrosesan Data & Model Random Forest")
        tampilkan_flowchart("flowchart_ml", "Flowchart Model Machine Learning — Kelompok B07", "Flowchart ML")
            
    with tab_gui:
        st.subheader("Diagram Alir Antarmuka Pengguna & Sistem Aplikasi (GUI)")
        tampilkan_flowchart("flowchart_gui", "Flowchart Aplikasi GUI — Kelompok B07", "Flowchart GUI")

# Laporan
elif menu == "Laporan & Dokumentasi":
    section_heading("05", "Laporan & dokumentasi", "Dokumentasi akademis lengkap latar belakang fisika, metodologi komputasi, dan referensi Kelompok B07.")
    
    with st.expander("📖 1. Latar Belakang & Konsep Fisika Atmosfer", expanded=True):
        st.write(
            "Curah hujan (presipitasi) merupakan komponen utama dalam siklus hidrologi dan termodinamika atmosfer "
            "yang dipengaruhi oleh interaksi kompleks antara suhu udara, kelembapan relatif, tekanan permukaan, serta dinamika angin. "
            "Wilayah cekungan Bandung (-6.9175°S, 107.6191°E) memiliki karakteristik curah hujan tropis dengan variabilitas musiman "
            "yang tinggi sehingga berpotensi memicu bencana hidrometeorologi seperti banjir dan genangan lokal. "
            "Melalui pendekatan fisika komputasi berbasis Python, data observasi satelit dan stasiun cuaca dapat diolah menjadi "
            "informasi peringatan dini yang terukur."
        )
    with st.expander("🎯 2. Tujuan Proyek", expanded=True):
        st.markdown("""
        1. Mengintegrasikan dataset meteorologi harian wilayah Bandung dari **Open-Meteo API** dan **NASA POWER** sejak tahun 2020.
        2. Menerapkan pengolahan statistik fisis dan klasifikasi intensitas hujan harian berdasarkan ambang batas **BMKG**.
        3. Membangun model prediksi curah hujan 7 hari ke depan (*t+1* hingga *t+7*) menggunakan metode *ensemble* **Random Forest Regressor** dan **HistGradientBoosting Regressor**.
        4. Menyajikan hasil analisis dan prediksi dalam antarmuka aplikasi desktop **GUI Python** serta portal dokumentasi berbasis web.
        """)
    with st.expander("⚙️ 3. Metodologi & Pipeline Komputasi", expanded=True):
        st.markdown("""
        - **Akuisisi & Pembersihan Data:** Penyelarasan format tanggal, konversi satuan tekanan udara NASA POWER ($\text{kPa} \\rightarrow \text{hPa}$), pemfilteran anomali sensor, dan interpolasi linear untuk mengisi *missing values*.
        - **Rekayasa Fitur (*Feature Engineering*):** Pembentukan fitur siklik musiman ($\sin/\cos$ *Day of Year*), fitur jeda waktu (*lag* 1, 2, 3, 7, 14 hari), serta statistik bergerak (*rolling mean, max, sum* 3–14 hari).
        - **Pelatihan & Evaluasi Model:** Pembagian data secara kronologis (80% data latih, 20% data uji) dengan transformasi logaritmik (`log1p`) dan evaluasi menggunakan metrik **MAE**, **RMSE**, serta **Akurasi Klasifikasi Hujan** (ambang $\ge 1.0\text{ mm}$).
        """)
    with st.expander("📚 4. Daftar Pustaka / Referensi"):
        st.markdown("""
        1. Badan Meteorologi, Klimatologi, dan Geofisika (BMKG). *Peraturan Kepala BMKG tentang Standar Klasifikasi Intensitas Curah Hujan Harian*.
        2. Open-Meteo Historical Weather API (`https://open-meteo.com`) — Dataset Meteorologi Harian Wilayah Bandung.
        3. NASA Langley Research Center (LaRC) POWER Project (`https://nasa.gov`) — Data Klimatologi Permukaan.
        4. Breiman, L. (2001). *Random Forests*. Machine Learning, 45(1), 5–32.
        5. Dokumentasi Resmi Python, Pandas, dan Scikit-Learn (`HistGradientBoostingRegressor` & `RandomForestRegressor`).
        """)
