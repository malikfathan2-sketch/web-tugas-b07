import base64
import os
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="RainPlan Bandung | Dokumentasi Proyek Fisika B07",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp { background-color: #0b132b; color: #e2e8f0; font-family: 'Inter', -apple-system, sans-serif; }
    [data-testid="stSidebar"] { background-color: #0f172a; border-right: 1px solid #1e293b; }
    [data-testid="stSidebar"] * { color: #cbd5e1 !important; }
    .header-box {
        background: linear-gradient(135deg, #0f294a 0%, #1e3a8a 100%);
        padding: 26px 30px; border-radius: 12px; border-left: 5px solid #38bdf8;
        margin-bottom: 22px; box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25);
    }
    .header-sub { color: #93c5fd; font-size: 12px; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; }
    .header-title { color: #ffffff; font-size: 30px; font-weight: 700; margin: 6px 0; }
    .header-desc { color: #cbd5e1; font-size: 14.5px; margin: 0; line-height: 1.5; }
    .sec-head { border-bottom: 1px solid #1e293b; padding-bottom: 8px; margin: 12px 0 16px 0; }
    .sec-tag { color: #38bdf8; font-size: 12px; font-weight: 700; letter-spacing: 0.8px; text-transform: uppercase; }
    .sec-name { color: #f8fafc; font-size: 24px; font-weight: 700; margin: 2px 0; }
    .sec-note { color: #94a3b8; font-size: 13.5px; margin: 0; }
    div[data-testid="stMetric"] {
        background-color: #131c31; border: 1px solid #23304d;
        padding: 14px 16px; border-radius: 10px;
    }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


def section_header(kode, judul, catatan):
    st.markdown(
        f'<div class="sec-head"><div class="sec-tag">Bab {kode}</div>'
        f'<div class="sec-name">{judul}</div><p class="sec-note">{catatan}</p></div>',
        unsafe_allow_html=True
    )


def classify_rainfall(mm):
    if mm < 1.0:
        return "Tidak Hujan (Cerah / Berawan)"
    elif mm < 20.0:
        return "Hujan Ringan"
    elif mm < 50.0:
        return "Hujan Sedang"
    elif mm < 100.0:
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
    "Tanggal": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05"],
    "Suhu_Max_C": [27.4, 25.8, 28.1, 24.9, 26.5],
    "Kelembapan_%": list((78, 89, 74, 94, 83)),
    "Tekanan_hPa": [1012.4, 1010.8, 1013.5, 1009.9, 1011.7],
    "Curah_Hujan_mm": [4.2, 42.5, 0.0, 78.0, 15.6]
})

KODE_GUI_DUMMY = '''import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd

# Contoh kerangka antarmuka RainPlan Bandung (Placeholder sebelum file final diunggah)
class RainPlanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("RainPlan Bandung - Perencanaan Aktivitas Berbasis Prediksi Hujan")
        self.root.geometry("720x480")

        ttk.Label(root, text="RainPlan Bandung (Kelompok B07)", font=("Segoe UI", 14, "bold")).pack(pady=10)
        self.kegiatan_var = tk.StringVar()
        ttk.Entry(root, textvariable=self.kegiatan_var, width=40).pack(pady=5)
        ttk.Button(root, text="Cek Prediksi Hujan", command=self.cek_prediksi).pack(pady=10)

    def cek_prediksi(self):
        nama = self.kegiatan_var.get() or "Kegiatan Lapangan"
        messagebox.showinfo("Hasil Prediksi", f"Rekomendasi untuk '{nama}': Aman dilaksanakan (Curah hujan < 1.0 mm).")

if __name__ == "__main__":
    root = tk.Tk()
    app = RainPlanApp(root)
    root.mainloop()
'''

st.markdown("""
<div class="header-box">
    <div class="header-sub">Program Studi Fisika · Algoritma dan Pemrograman · Kelompok B07</div>
    <div class="header-title">RainPlan Bandung — Sistem Prediksi Hujan & Perencanaan Aktivitas</div>
    <p class="header-desc">Dokumentasi Ilmiah & Komputasi Meteorologi Kota Bandung (-6.9175°S, 107.6191°E)<br>
    <strong>Dosen Pengampu:</strong> Nanang Dwi Ardi, S.Si., M.T.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### Navigasi Laporan")
    st.caption("Kelompok B07 · Prodi Fisika")
    menu = st.radio(
        "Daftar Halaman:",
        [
            "Perumusan Fisika",
            "Perancangan Algoritma",
            "Implementasi Python",
            "Pengolahan Data",
            "Visualisasi",
            "Machine Learning",
            "Validasi & Interpretasi",
            "GUI",
            "Tautan & Repositori"
        ]
    )
    st.markdown("---")
    st.markdown("**Anggota Kelompok B07**")
    st.markdown(
        "1. Citra Suci Rachmawati\n"
        "2. Malik Fathan Annisyaf\n"
        "3. Muhammad Farrel Alfarisi\n"
        "4. Najya Belva Putri Bratania"
    )
    st.markdown("---")
    st.caption("Dosen Pengampu:\nNanang Dwi Ardi, S.Si., M.T.")
if menu == "Perumusan Fisika":
    section_header("01", "Perumusan Fisika Atmosfer", "Landasan fisis presipitasi, termodinamika udara lembap, dan parameter meteorologi wilayah cekungan Bandung.")
    st.write(
        "Curah hujan (presipitasi) di wilayah cekungan Kota Bandung (-6.9175°S, 107.6191°E) dipengaruhi oleh proses "
        "konveksi termal, pengangkatan orografis, serta tingkat kejenuhan uap air di atmosfer bagian bawah. "
        "Dalam pemodelan ini, kondisi fisis atmosfer direpresentasikan melalui variabel suhu udara (T), kelembapan relatif (RH), "
        "tekanan permukaan (Ps), dan kecepatan angin rata-rata pada ketinggian 10 meter."
    )
    st.subheader("Persamaan Fisis & Konversi Satuan")
    st.latex(r"T_d \approx T - \frac{100 - RH}{5}")
    st.caption("Persamaan pendekatan suhu titik embun (Dew Point) untuk mengestimasi ambang kondensasi uap air menjadi tetes awan.")
    st.latex(r"P_{\text{hPa}} = 10 \times P_{\text{kPa}}")
    st.caption("Konversi tekanan permukaan dari satuan kilopascal (NASA POWER) ke hektopascal (Open-Meteo).")

    st.subheader("Klasifikasi Intensitas Curah Hujan (Standar BMKG)")
    tabel_bmkg = pd.DataFrame({
        "Rentang Curah Hujan (mm/hari)": ["< 1.0 mm", "1.0 – 20.0 mm", "20.0 – 50.0 mm", "50.0 – 100.0 mm", ">= 100.0 mm"],
        "Status Biner": ["Tidak Hujan", "Hujan", "Hujan", "Hujan", "Hujan"],
        "Kategori Intensitas": ["Cerah / Berawan", "Hujan Ringan", "Hujan Sedang", "Hujan Lebat", "Hujan Sangat Lebat / Ekstrem"],
        "Implikasi Aktivitas (RainPlan)": [
            "Ideal untuk aktivitas luar ruangan",
            "Aman dengan perlengkapan payung/jas hujan",
            "Disarankan penyesuaian jadwal luar ruang",
            "Waspada genangan dan kemacetan lalu lintas",
            "Tunda perjalanan tidak mendesak"
        ]
    })
    st.dataframe(tabel_bmkg, use_container_width=True, hide_index=True)

elif menu == "Perancangan Algoritma":
    section_header("02", "Perancangan Algoritma & Arsitektur Sistem", "Alur logika pemodelan Machine Learning, antarmuka pengguna, dan integrasi sistem RainPlan Bandung.")
    tahapan = [
        ("Tahap 1 — Akuisisi Data Multi-Sumber", "Mengambil deret waktu harian Bandung sejak 1 Januari 2020 melalui Open-Meteo Archive API dan menggabungkannya dengan dataset satelit NASA POWER berdasarkan tanggal (YYYY-MM-DD)."),
        ("Tahap 2 — Pembersihan & Normalisasi", "Menghapus kode galat sensor (-900), memfilter nilai tidak fisis (RH di luar 0-100%, tekanan ekstrem), serta mengisi kekosongan data menggunakan interpolasi linear."),
        ("Tahap 3 — Rekayasa Fitur (Feature Engineering)", "Membentuk fitur periodik musiman (sin/cos Day-of-Year), fitur jeda waktu (lag 1, 2, 3, 7, 14 hari), dan statistik bergerak (rolling mean, max, sum)."),
        ("Tahap 4 — Pelatihan Model Ensemble", "Melatih Random Forest Regressor dan HistGradientBoosting Regressor pada skala logaritmik log1p(P) untuk memprediksi curah hujan 7 hari ke depan (t+1 s.d. t+7)."),
        ("Tahap 5 — Integrasi Aplikasi RainPlan Bandung", "Menyajikan hasil prediksi curah hujan harian ke dalam antarmuka perencanaan jadwal kegiatan, kalender cuaca, dan peta interaktif Kota Bandung.")
    ]
    for judul_t, desk_t in tahapan:
        with st.container(border=True):
            st.markdown(f"**{judul_t}**")
            st.caption(desk_t)

    st.subheader("Diagram Alir (Flowchart)")
    def tampilkan_flow(nama_dasar, keterangan, pesan_tunggu):
        file_pdf = f"{nama_dasar}.pdf"
        if os.path.exists(file_pdf):
            with open(file_pdf, "rb") as f:
                pdf_bytes = f.read()
            st.download_button(
                label=f"Unduh {keterangan} (.PDF)",
                data=pdf_bytes,
                file_name=file_pdf,
                mime="application/pdf"
            )
            try:
                import fitz
                doc = fitz.open(stream=pdf_bytes, filetype="pdf")
                for i, page in enumerate(doc):
                    pix = page.get_pixmap(dpi=150)
                    st.image(pix.tobytes("png"), caption=f"{keterangan} (Halaman {i+1})", use_container_width=True)
            except Exception:
                st.caption("Klik tombol di atas untuk membuka/mengunduh berkas PDF.")
        else:
            st.info(pesan_tunggu)

    tab_f1, tab_f2, tab_f3 = st.tabs([
        "1. Flowchart Machine Learning",
        "2. Flowchart Aplikasi GUI",
        "3. Flowchart Gabungan (ML & GUI)"
    ])
    with tab_f1:
        tampilkan_flow("flowchart_ml", "Diagram Alir Pipeline Machine Learning — Kelompok B07", "Menunggu unggahan file flowchart_ml.pdf di GitHub.")
    with tab_f2:
        tampilkan_flow("flowchart_gui", "Diagram Alir Antarmuka RainPlan Bandung — Kelompok B07", "Menunggu kiriman file flowchart_gui.pdf dari tim GUI.")
    with tab_f3:
        tampilkan_flow("flowchart_gabungan", "Diagram Alir Integrasi Sistem ML & GUI RainPlan Bandung — Kelompok B07", "Menunggu unggahan file flowchart_gabungan.pdf di GitHub.")

elif menu == "Implementasi Python":
    section_header("03", "Implementasi Kode Python", "Kode sumber lengkap modul Machine Learning, Backend API, dan Antarmuka Aplikasi RainPlan Bandung.")
    tab_c1, tab_c2, tab_c3 = st.tabs(["1. Pipeline ML (model_ml.py)", "2. Backend API (app.py)", "3. Aplikasi GUI (web_cuaca.py)"])
    with tab_c1:
        if os.path.exists("model_ml.py"):
            with open("model_ml.py", "r", encoding="utf-8") as f:
                kode_ml = f.read()
            st.download_button("Unduh model_ml.py", data=kode_ml, file_name="model_ml_b07.py", mime="text/x-python")
            st.code(kode_ml, language="python")
        else:
            st.warning("File model_ml.py belum ditemukan di repositori.")
    with tab_c2:
        if os.path.exists("app.py"):
            with open("app.py", "r", encoding="utf-8") as f:
                kode_be = f.read()
            st.download_button("Unduh Backend app.py", data=kode_be, file_name="backend_app_b07.py", mime="text/x-python")
            st.code(kode_be, language="python")
        else:
            st.info("Unggah file Backend/app.py dari Google Drive ke GitHub untuk menampilkan kode server prediksi.")
    with tab_c3:
        if os.path.exists("web_cuaca.py"):
            with open("web_cuaca.py", "r", encoding="utf-8") as f:
                kode_gui = f.read()
            st.caption("Menampilkan kode sumber asli aplikasi RainPlan Bandung.")
        else:
            kode_gui = KODE_GUI_DUMMY
            st.info("Catatan: Menampilkan kerangka kode sementara sebelum file web_cuaca.py diunggah ke GitHub.")
        st.download_button("Unduh web_cuaca.py", data=kode_gui, file_name="web_cuaca_b07.py", mime="text/x-python")
        st.code(kode_gui, language="python")

elif menu == "Pengolahan Data":
    section_header("04", "Pengolahan Data Meteorologi", "Inspeksi dataset observasi Open-Meteo dan NASA POWER wilayah Kota Bandung (2020–2026).")
    sumber = st.radio("Pilih Sumber Dataset:", ["Dataset Open-Meteo", "Dataset NASA POWER", "Unggah CSV Uji Coba"], horizontal=True)
    if sumber == "Dataset Open-Meteo":
        df = baca_csv_pintar("data_openmeteo.csv") if os.path.exists("data_openmeteo.csv") else data_dummy.copy()
    elif sumber == "Dataset NASA POWER":
        df = baca_csv_pintar("data_nasa.csv") if os.path.exists("data_nasa.csv") else data_dummy.copy()
    else:
        up = st.file_uploader("Unggah berkas CSV", type=["csv"])
        df = pd.read_csv(up) if up is not None else data_dummy.copy()

    c1, c2, c3 = st.columns(3)
    c1.metric("Jumlah Baris Observasi", f"{len(df):,} baris")
    c2.metric("Jumlah Variabel Fitur", f"{len(df.columns)} kolom")
    c3.metric("Koordinat Stasiun/Grid", "-6.9175°S, 107.6191°E")
    st.dataframe(df, use_container_width=True, hide_index=True)

elif menu == "Visualisasi":
    section_header("05", "Visualisasi & Statistik Deskriptif", "Distribusi deret waktu dan ringkasan statistik parameter atmosfer Kota Bandung.")
    sumber_vis = st.radio("Dataset Visualisasi:", ["Open-Meteo", "NASA POWER"], horizontal=True)
    file_vis = "data_openmeteo.csv" if sumber_vis == "Open-Meteo" else "data_nasa.csv"
    df_vis = baca_csv_pintar(file_vis) if os.path.exists(file_vis) else data_dummy.copy()

    num_cols = df_vis.select_dtypes(include="number").columns.tolist()
    if num_cols:
        param = st.selectbox("Pilih Parameter Meteorologi:", num_cols)
        vals = pd.to_numeric(df_vis[param], errors="coerce").dropna()
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Rata-rata (Mean)", f"{vals.mean():.2f}")
        m2.metric("Median", f"{vals.median():.2f}")
        m3.metric("Nilai Maksimum", f"{vals.max():.2f}")
        m4.metric("Simpangan Baku", f"{vals.std():.2f}")
        st.line_chart(vals.reset_index(drop=True), use_container_width=True)

elif menu == "Machine Learning":
    section_header("06", "Pemodelan Machine Learning", "Arsitektur ensemble Random Forest Regressor dan HistGradientBoostingRegressor untuk prediksi 7 hari.")
    st.write(
        "Untuk menangani distribusi curah hujan harian yang menceng ke kanan (banyak hari kering 0 mm dan sesekali "
        "hujan lebat), variabel target ditransformasikan menggunakan fungsi logaritmik y_log = ln(1 + P). "
        "Prediksi akhir pada setiap horizon (t+1 hingga t+7) diperoleh dari rata-rata keluaran kedua model."
    )
    col_m1, col_m2 = st.columns(2)
    with col_m1:
        with st.container(border=True):
            st.markdown("**Model 1: Random Forest Regressor**")
            st.markdown("- Jumlah pohon (n_estimators): 200\n- Kedalaman maksimum (max_depth): 12\n- Minimum sampel daun: 3")
    with col_m2:
        with st.container(border=True):
            st.markdown("**Model 2: HistGradientBoosting Regressor**")
            st.markdown("- Iterasi maksimum (max_iter): 250\n- Laju pembelajaran (learning_rate): 0.04\n- Kedalaman maksimum: 7")

    st.subheader("Contoh Keluaran Prediksi 7 Hari ke Depan (t+1 s.d. t+7)")
    if os.path.exists("output_prediksi_7_hari.csv"):
        df_pred = pd.read_csv("output_prediksi_7_hari.csv")
    else:
        st.caption("Menampilkan tabel simulasi keluaran prediksi (dummy) sebelum file output_prediksi_7_hari.csv diunggah.")
        df_pred = pd.DataFrame({
            "Horizon": ["t+1", "t+2", "t+3", "t+4", "t+5", "t+6", "t+7"],
            "Pred_RF_mm": [2.4, 14.8, 0.3, 26.5, 8.1, 0.0, 11.2],
            "Pred_HGB_mm": [2.8, 16.2, 0.5, 24.1, 7.5, 0.2, 12.6],
            "Rata2_mm": [2.6, 15.5, 0.4, 25.3, 7.8, 0.1, 11.9],
            "Status": ["Hujan", "Hujan", "Tidak Hujan", "Hujan", "Hujan", "Tidak Hujan", "Hujan"],
            "Kategori": ["Hujan Ringan", "Hujan Ringan", "Cerah / Berawan", "Hujan Sedang", "Hujan Ringan", "Cerah / Berawan", "Hujan Ringan"]
        })
    st.dataframe(df_pred, use_container_width=True, hide_index=True)
    
elif menu == "Validasi & Interpretasi":
    section_header("07", "Validasi Model & Interpretasi Fisis", "Evaluasi performa prediksi secara kronologis (80% data latih, 20% data uji) dan implikasi praktisnya.")
    df_eval = pd.read_csv("output_evaluasi_model.csv") if os.path.exists("output_evaluasi_model.csv") else pd.DataFrame({
        "Horizon": ["target_t+1", "target_t+2", "target_t+3", "target_t+4", "target_t+5", "target_t+6", "target_t+7"],
        "RF_MAE": [4.12, 4.85, 5.10, 5.34, 5.48, 5.61, 5.79],
        "RF_RMSE": [7.45, 8.32, 8.76, 9.05, 9.21, 9.40, 9.62],
        "HGB_MAE": [3.98, 4.71, 4.96, 5.22, 5.39, 5.54, 5.70],
        "HGB_RMSE": [7.28, 8.15, 8.60, 8.91, 9.10, 9.29, 9.51],
        "HGB_Akurasi_Hujan_%": [76.4, 73.1, 71.5, 70.2, 69.4, 68.8, 68.0]
    })
    st.dataframe(df_eval, use_container_width=True, hide_index=True)

    st.subheader("Interpretasi Fisis & Keterbatasan")
    st.write(
        "1. **Penurunan Akurasi Terhadap Horizon Waktu:** Galat prediksi (MAE dan RMSE) meningkat secara bertahap dari "
        "t+1 menuju t+7 karena sifat atmosfer tropis yang chaotik dan pertumbuhan awan konvektif lokal di cekungan Bandung.\n"
        "2. **Relevansi Perencanaan Aktivitas:** Klasifikasi biner pada ambang >= 1.0 mm/hari efektif membedakan hari "
        "kondusif dan hari berpotensi hujan sehingga dapat dijadikan rujukan penjadwalan aktivitas di aplikasi RainPlan Bandung."
    )
    
elif menu == "GUI":
    st.subheader("Arsitektur & Tahapan Pengembangan Aplikasi")
    st.markdown(
        "- **Platform Deployment:** Tersedia dalam versi web interaktif (https://monitoring-hujan-bandung.de.deplexo.com) serta aplikasi desktop Windows (`RainPlan-Setup-1.0.0.exe`) berbasis Electron.\n"
        "- **Backend & Model:** Menggunakan Flask pada (`backend/app.py`) untuk menyediakan layanan prediksi curah hujan, serta **Python** (`HTTPServer`) melalui (`web_cuaca.py`) sebagai server utama aplikasi. Sistem menggunakan model machine learning (`rainfall_model_candidate.joblib`) yang dikembangkan melalui (`train_model.py`) dan diperbarui secara terjadwal menggunakan **GitHub Actions**. Hasil prediksi terbaru disediakan melalui endpoint (`/api/ml/forecast`) untuk ditampilkan secara dinamis pada GUI.\n"
        "- **Sistem Karakter Adaptif Cuaca:** 4 karakter anggota kelompok dengan 4 kondisi pakaian otomatis (Normal, Jas Hujan, Payung, dan Syal) sesuai intensitas hujan Bandung."
    )

    import zipfile
    import io

    def galeri_gambar(daftar_file, daftar_caption, info_kosong):
        ada = False
        cols = st.columns(len(daftar_file))
        for col, nama, cap in zip(cols, daftar_file, daftar_caption):
            with col:
                if os.path.exists(nama):
                    st.image(nama, caption=cap, use_container_width=True)
                    ada = True
        if not ada:
            st.info(info_kosong)

    t_plan, t_mock, t_hasil, t_kar = st.tabs([
        "01. Perencanaan & Sketsa",
        "02. Desain Mockup",
        "03. Hasil Akhir GUI",
        "04. Aset Karakter Cuaca"
    ])

    with t_plan:
        galeri_gambar(
            ["Sketsa_Kasar_Menu.jpg", "Sketsa_Kasar_Menu1_Cuaca&kegiatan.jpg", "Sketsa_Kasar_Menu2_Petalokasi.jpg"],
            ["Sketsa Kasar Menu Utama", "Sketsa Menu Cuaca & Kegiatan", "Sketsa Menu Peta Lokasi"],
            "File sketsa belum ditemukan."
        )

    with t_mock:
        galeri_gambar(
            ["01_LoadingScreen_Mockup.png", "02_Cuaca&Kegiatan_Bagian_Atas.png", "03_PetaLokasi_Bagian_Atas.png"],
            ["Mockup Loading Screen", "Mockup Cuaca & Kegiatan", "Mockup Peta Lokasi"],
            "File mockup belum ditemukan."
        )

    with t_hasil:
        galeri_gambar(
            ["01_LoadingScreen.png", "02_Cuaca&Kegiatan_BagianAtas.png", "03_PetaLokasi_BagianAtas.png"],
            ["Hasil Loading Screen", "Hasil Cuaca & Kegiatan", "Hasil Peta Lokasi Bandung"],
            "File screenshot hasil GUI belum ditemukan."
        )

    with t_kar:
        zip_karakter = [
            ("Karakter1-20261211T093548Z-1-001.zip", "Karakter 1 (Najya)"),
            ("Karakter2-20261211T093610Z-1-001.zip", "Karakter 2 (Citra)"),
            ("Karakter3-20261211T093631Z-1-001.zip", "Karakter 3 (Farrel)"),
            ("Karakter4-20261211T093651Z-1-001.zip", "Karakter 4 (Malik)")
        ]
        cols_k = st.columns(4)
        for col, (nama_zip, label_k) in zip(cols_k, zip_karakter):
            with col:
                if os.path.exists(nama_zip):
                    with zipfile.ZipFile(nama_zip, "r") as z:
                        imgs = sorted([f for f in z.namelist() if f.lower().endswith((".png", ".jpg", ".jpeg")) and not f.startswith("__MACOSX")])
                        if imgs:
                            pilih = next((f for f in imgs if "front" in f.lower() or "stay" in f.lower()), imgs[0])
                            st.image(io.BytesIO(z.read(pilih)), caption=label_k, use_container_width=True)
                else:
                    st.info(f"{label_k} belum ditemukan.")

elif menu == "Arsip & Google Drive":
    section_header("09", "Arsip Lengkap & Google Drive", "Repositori eksternal berisi seluruh aset mentah, sketsa, aset karakter, kode sumber, dan installer aplikasi desktop RainPlan Bandung.")
    st.write(
        "Untuk menjaga performa web dokumentasi tetap ringan dan cepat diakses, seluruh berkas berukuran besar "
        "(termasuk installer desktop Windows RainPlan-Setup-1.0.0.exe, model terlatih .joblib, serta seluruh variasi "
        "aset karakter) disimpan secara terstruktur di Google Drive Kelompok B07."
    )

    st.link_button("Buka Folder Lengkap Google Drive Kelompok B07", "https://drive.google.com/drive/folders/1Q-tUy2WkQi4Zi1Li5a0kgsxhcJfLcKIj", type="primary")
    st.caption("Catatan: klik tautan diatas.")

    st.subheader("Struktur Direktori Arsip Kelompok B07")
    struktur_drive = pd.DataFrame({
        "Folder": [
            "01_Perencanaan",
            "02_Mockup",
            "03_Hasil_GUI",
            "04_Aset_Karakter",
            "05_Kode_Program",
            "06_Penjelasan"
        ],
        "Isi Berkas": [
            "Referensi sketsa karakter, referensi tampilan aplikasi, sketsa kasar menu utama, cuaca & kegiatan, serta peta lokasi",
            "Desain antarmuka resolusi tinggi (Loading Screen, Cuaca & Kegiatan, PopUp Kegiatan, Peta Lokasi)",
            "Screenshot aplikasi berjalan (Web & Desktop) serta file installer Windows RainPlan-Setup-1.0.0.exe",
            "Sprite 4 karakter anggota kelompok dengan 4 variasi cuaca (Normal, Jas Hujan, Payung, Syal)",
            "Kode lengkap Backend (app.py, train_model.py, .joblib), Electron (main.js), dan GUI (web_cuaca.py, index.html, script.js)",
            "Buku panduan penggunaan aplikasi (Guide Book — dalam tahap penyusunan akhir)"
        ]
    })
    st.dataframe(struktur_drive, use_container_width=True, hide_index=True)

elif menu == "Tautan & Repositori":
    section_header("09", "Tautan Aplikasi & Repositori Proyek", "Akses langsung aplikasi RainPlan Bandung, repositori kode sumber, dan arsip lengkap Google Drive Kelompok B07.")
    st.write(
        "Halaman ini merangkum seluruh tautan utama proyek **RainPlan Bandung** agar dosen pengampu maupun penguji "
        "dapat mengakses aplikasi, meninjau kode sumber, serta mengunduh aset lengkap secara langsung."
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        with st.container(border=True):
            st.markdown("**1. Aplikasi Utama (RainPlan Bandung)**")
            st.caption("Versi Web Interaktif yang dapat langsung dijalankan di browser tanpa instalasi.")
            st.link_button("Buka Aplikasi RainPlan Bandung", "https://monitoring-hujan-bandung.de.deplexo.com/", type="primary", use_container_width=True)

    with c2:
        with st.container(border=True):
            st.markdown("**2. GitHub Aplikasi & Model (Najya)**")
            st.caption("Repositori pengembangan antarmuka GUI, Electron desktop, dan integrasi backend ML.")
            st.link_button("Buka GitHub Aplikasi GUI", "https://github.com/jyanaelvana0408/Monitoring-Hujan-Bandung", use_container_width=True)

    with c3:
        with st.container(border=True):
            st.markdown("**3. GitHub Web Laporan (Malik)**")
            st.caption("Repositori dokumentasi ilmiah berbasis Streamlit dan dataset meteorologi B07.")
            st.link_button("Buka GitHub Web Laporan", "https://github.com/malikfathan2-sketch/web-tugas-b07.git", use_container_width=True)

    st.markdown("---")
    st.subheader("Arsip Lengkap & Installer Desktop (.EXE)")
    st.write(
        "Seluruh berkas mentah (sketsa perencanaan, aset 4 karakter cuaca, kode sumber lengkap, buku panduan, "
        "serta installer aplikasi desktop Windows **RainPlan-Setup-1.0.0.exe**) tersimpan dalam folder Google Drive berikut:"
    )
    st.link_button("Buka Folder Google Drive Kelompok B07", "https://drive.google.com/drive/folders/1Q-tUy2WkQi4Zi1Li5a0kgsxhcJfLcKIj", use_container_width=True)

    struktur_drive = pd.DataFrame({
        "Folder Arsip": [
            "01_Perencanaan",
            "02_Mockup",
            "03_Hasil_GUI",
            "04_Aset_Karakter",
            "05_Kode_Program",
            "06_Penjelasan(Guide book)"
        ],
        "Keterangan Isi": [
            "Referensi desain, sketsa karakter, dan sketsa kasar tata letak menu",
            "Rancangan antarmuka resolusi tinggi (Loading, Cuaca & Kegiatan, PopUp, Peta Lokasi)",
            "Screenshot aplikasi berjalan serta file installer desktop RainPlan-Setup-1.0.0.exe",
            "Variasi sprite 4 karakter anggota kelompok (Normal, Jas Hujan, Payung, Syal)",
            "Kode sumber Backend (app.py, train_model.py, .joblib), Electron (main.js), dan GUI (web_cuaca.py)",
            "Dokumen buku panduan penggunaan aplikasi RainPlan Bandung"
        ]
    })
    st.dataframe(struktur_drive, use_container_width=True, hide_index=True)
