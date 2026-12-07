import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Rainfall Data Analyzer | Kelompok B07",
                   page_icon="🌧️", layout="wide")

st.markdown("""
<style>
.stApp{background:#f5f8fb;color:#172b42}
[data-testid="stSidebar"]{background:#14243b}
[data-testid="stSidebar"] *{color:#edf4fb!important}
.hero{background:linear-gradient(115deg,#14243b,#244d70);padding:28px 32px;
border-radius:14px;color:white;margin-bottom:22px;border-left:5px solid #78b6d8}
.hero h1{color:white!important;font-size:32px;margin:8px 0}
.hero p{color:#e0ebf4!important;margin:0}
.draft{display:inline-block;padding:4px 9px;border-radius:20px;
background:#fff2d8;color:#805b12;font-size:11px;font-weight:700}
div[data-testid="stMetric"]{background:white;border:1px solid #dce6ee;padding:13px;border-radius:10px}
footer{visibility:hidden}
</style>
""", unsafe_allow_html=True)

def heading(no, title, note):
    st.markdown(f"## {no} · {title}")
    st.caption(note)

def draft(msg):
    st.markdown('<span class="draft">DRAFT SEMENTARA</span>', unsafe_allow_html=True)
    st.info(msg)

def classify_rainfall(v):
    if pd.isna(v): return "Tidak diketahui"
    if v <= 0: return "Tidak hujan"
    if v <= 20: return "Hujan ringan"
    if v <= 50: return "Hujan sedang"
    if v <= 100: return "Hujan lebat"
    return "Hujan sangat lebat"

def read_csv_flexible(filename):
    p = Path(filename)
    if not p.exists(): return None
    lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()[:40]
    skip = 0
    for i, line in enumerate(lines):
        low = line.lower().strip()
        if "-end header-" in low:
            skip = i + 1
            break
        if low.startswith(("time,", "date,", "tanggal,", "year,")):
            skip = i
            break
    return pd.read_csv(p, skiprows=skip)

def code_panel(filename):
    p = Path(filename)
    if not p.exists():
        st.warning(f"File `{filename}` belum tersedia. Implementasi aktual belum dapat ditampilkan.")
        return
    content = p.read_text(encoding="utf-8", errors="replace")
    st.download_button(f"Unduh {filename}", content, file_name=filename,
                       mime="text/x-python", key=f"dl_{filename}")
    st.code(content, language="python")

st.markdown("""
<div class="hero">
<div style="font-size:11px;letter-spacing:1.3px;color:#b9d9ec;font-weight:700">
BIDANG KEBUMIAN · TEMA 07 · KELOMPOK B07</div>
<h1>🌧️ Rainfall Data Analyzer</h1>
<p>Dokumentasi proyek analisis data curah hujan dan rancangan sistem pemantauan.</p>
</div>
""", unsafe_allow_html=True)

pages = ["Perumusan Fisika", "Perancangan Algoritma", "Implementasi Python",
         "Pengolahan Data", "Visualisasi", "Machine Learning",
         "Validasi & Interpretasi", "GUI"]

with st.sidebar:
    st.markdown("## 🧭 Navigasi Proyek")
    page = st.radio("Pilih halaman", pages)
    st.markdown("---")
    st.markdown("**Kelompok B07**")
    st.caption("Algoritma dan Pemrograman · 2026")
    st.caption("Lokasi dan periode penelitian perlu dicocokkan dengan dataset final.")

if page == "Perumusan Fisika":
    heading("01", page, "Dasar fisis untuk memahami parameter atmosfer dan presipitasi.")
    st.write(
        "Curah hujan merupakan bagian dari proses presipitasi dalam siklus hidrologi. "
        "Variasinya berkaitan dengan kondisi atmosfer seperti suhu udara, kelembapan, "
        "tekanan udara, dan gerak massa udara. Beberapa variabel perlu diamati bersama "
        "karena kejadian hujan tidak dapat dijelaskan hanya oleh satu parameter."
    )
    cols = st.columns(4)
    for c, title, unit, desc in zip(cols,
        ["Suhu udara", "Kelembapan relatif", "Tekanan udara", "Curah hujan"],
        ["°C", "%", "hPa", "mm"],
        ["Kondisi termal udara", "Tingkat kejenuhan uap air",
         "Keadaan tekanan atmosfer", "Besaran presipitasi terukur"]):
        with c:
            with st.container(border=True):
                st.markdown(f"**{title}**")
                st.metric("Satuan", unit)
                st.caption(desc)
    st.latex(r"RH = \\frac{e}{e_s}\\times 100\\%")
    st.caption("RH: kelembapan relatif; e: tekanan uap aktual; eₛ: tekanan uap jenuh.")
    draft("Landasan konsep ini masih perlu disesuaikan dengan persamaan, asumsi, dan variabel yang benar-benar digunakan dalam laporan kelompok.")

elif page == "Perancangan Algoritma":
    heading("02", page, "Urutan logika dari masukan data hingga keluaran analisis.")
    stages = [
        ("Masukan data", "Dataset meteorologi atau parameter dari pengguna."),
        ("Pemeriksaan data", "Memeriksa kolom, format, nilai kosong, dan rentang."),
        ("Pra-pemrosesan", "Membersihkan serta menyiapkan data."),
        ("Pengolahan", "Menghitung statistik dan membentuk fitur."),
        ("Pemodelan", "Menjalankan model ML jika implementasinya tersedia."),
        ("Keluaran", "Menampilkan tabel, grafik, dan hasil model.")
    ]
    for i, (name, desc) in enumerate(stages, 1):
        with st.container(border=True):
            st.markdown(f"**{i}. {name}**")
            st.caption(desc)
    st.subheader("Flowchart GUI — backup konseptual")
    draft("Diagram ini dibuat sebagai rancangan sementara dari fungsi yang disebut pada website awal. Flowchart final harus mengikuti alur aplikasi teman kelompok.")
    dot = r"""
    digraph GUI {
      graph [rankdir=TB, bgcolor="transparent", nodesep=0.3, ranksep=0.4];
      node [shape=box, style="rounded,filled", fillcolor="#e8f1f8",
            color="#55758e", fontname="Arial", fontsize=10];
      edge [color="#55758e"];
      start [label="Mulai",shape=oval,fillcolor="#d5e9df"];
      open [label="Buka aplikasi GUI"];
      input [label="Pilih sumber data / input parameter"];
      check [label="Periksa format dan kelengkapan",shape=diamond,fillcolor="#fff2d8"];
      fix [label="Perbaiki input / pilih file valid"];
      prep [label="Pra-pemrosesan dan analisis"];
      ml [label="Proses Machine Learning (jika tersedia)"];
      out [label="Tampilkan tabel, grafik, statistik, hasil model",fillcolor="#d5e9df"];
      finish [label="Selesai",shape=oval,fillcolor="#d5e9df"];
      start->open->input->check;
      check->prep [label="Valid"];
      check->fix [label="Tidak valid"];
      fix->input;
      prep->ml->out->finish;
    }"""
    st.graphviz_chart(dot, use_container_width=True)
    st.caption("Cabang Machine Learning akan disesuaikan jika aplikasi final memakai alur berbeda.")

elif page == "Implementasi Python":
    heading("03", page, "Perangkat lunak, pustaka, dan susunan program.")
    for name, desc in [
        ("Python", "Bahasa pemrograman utama."),
        ("Pandas", "Membaca dan mengolah data tabular."),
        ("Streamlit", "Membangun website dokumentasi/dashboard."),
        ("Scikit-learn", "Pustaka Machine Learning yang disebut pada rancangan awal.")
    ]:
        with st.container(border=True):
            st.markdown(f"**{name}**")
            st.caption(desc)
    st.subheader("Source code website")
    code_panel("main.py")
    st.subheader("Source code Machine Learning")
    code_panel("model_ml.py")
    draft("File main(1).py yang diterima menjadi dasar restrukturisasi ini. File model_ml.py dan kode GUI desktop belum disertakan.")

elif page == "Pengolahan Data":
    heading("04", page, "Pemuatan, pemeriksaan, dan persiapan dataset.")
    uploaded = st.file_uploader("Unggah dataset CSV", type=["csv"])
    local = st.selectbox("Atau pilih file lokal", ["Tidak memilih", "data_openmeteo.csv", "data_nasa.csv"])
    df = None
    try:
        if uploaded is not None:
            df = pd.read_csv(uploaded)
        elif local != "Tidak memilih":
            df = read_csv_flexible(local)
            if df is None: st.warning(f"{local} belum ditemukan.")
    except Exception as e:
        st.error(f"File gagal dibaca: {e}")
    if df is not None:
        a, b = st.columns(2)
        a.metric("Jumlah baris", f"{len(df):,}")
        b.metric("Jumlah kolom", f"{len(df.columns):,}")
        st.dataframe(df.head(100), use_container_width=True)
        report = pd.DataFrame({
            "Kolom": df.columns,
            "Tipe": [str(x) for x in df.dtypes],
            "Nilai kosong": [int(x) for x in df.isna().sum()]
        })
        st.subheader("Pemeriksaan kualitas data")
        st.dataframe(report, use_container_width=True)
        st.download_button("Unduh CSV", df.to_csv(index=False).encode("utf-8"),
                           "dataset_pemeriksaan.csv", "text/csv")
    else:
        st.info("Unggah CSV untuk mengaktifkan pemeriksaan dataset.")
    st.subheader("Tahapan yang direncanakan")
    st.markdown("1. Memeriksa struktur kolom dan tanggal.\n2. Mengidentifikasi nilai kosong/anomali.\n3. Menyamakan format dan satuan.\n4. Menyiapkan variabel untuk analisis dan pemodelan.")
    draft("Website awal menyebut Open-Meteo dan NASA POWER, tetapi dataset aktual belum disertakan. Lokasi Dago dan periode 2024 perlu dikonfirmasi dari file data.")

elif page == "Visualisasi":
    heading("05", page, "Grafik untuk membantu membaca pola dan karakteristik curah hujan.")
    uploaded = st.file_uploader("Unggah CSV untuk divisualisasikan", type=["csv"], key="visual_data")
    if uploaded is not None:
        try:
            df = pd.read_csv(uploaded)
            st.dataframe(df.head(50), use_container_width=True)
            candidates = [c for c in df.columns if any(x in c.lower() for x in ["rain", "precip", "curah_hujan"])]
            numeric = df.select_dtypes(include="number").columns.tolist()
            col = candidates[0] if candidates else (st.selectbox("Pilih kolom numerik", numeric) if numeric else None)
            if col:
                vals = pd.to_numeric(df[col], errors="coerce").dropna()
                st.line_chart(vals.reset_index(drop=True))
                st.metric(f"Rata-rata {col}", f"{vals.mean():.2f}")
            else:
                st.warning("Tidak ada kolom numerik untuk dibuat grafik.")
        except Exception as e:
            st.error(f"CSV tidak dapat divisualisasikan: {e}")
    else:
        st.info("Grafik aktual akan muncul setelah dataset diunggah.")
        dummy = pd.DataFrame({"Curah hujan contoh (mm)": [4, 12, 0, 24, 8, 42, 16]},
                             index=["H1", "H2", "H3", "H4", "H5", "H6", "H7"])
        st.caption("Ilustrasi layout memakai angka dummy, bukan data penelitian.")
        st.line_chart(dummy)
    st.markdown("**Visualisasi yang direncanakan:** deret waktu, distribusi intensitas hujan, perbandingan parameter atmosfer, dan perbandingan prediksi dengan data aktual.")

elif page == "Machine Learning":
    heading("06", page, "Pendekatan pemodelan yang disebut pada website awal.")
    c1, c2 = st.columns(2)
    with c1:
        with st.container(border=True):
            st.markdown("**Random Forest Regressor**")
            st.caption("Ensemble pohon keputusan untuk memprediksi nilai numerik.")
    with c2:
        with st.container(border=True):
            st.markdown("**HistGradientBoosting Regressor**")
            st.caption("Metode boosting untuk memprediksi nilai numerik.")
    for n, title, desc in [
        ("01", "Persiapan data", "Menentukan variabel masukan dan target."),
        ("02", "Pembagian data", "Memisahkan data latih dan data uji secara kronologis."),
        ("03", "Pelatihan", "Melatih model dengan data latih."),
        ("04", "Prediksi", "Menghasilkan estimasi pada data uji atau periode mendatang."),
        ("05", "Evaluasi", "Mengukur kesalahan prediksi.")
    ]:
        with st.container(border=True):
            st.markdown(f"**{n} · {title}**")
            st.caption(desc)
    code_panel("model_ml.py")
    draft("Implementasi model belum diverifikasi karena model_ml.py belum diterima. Jangan mencantumkan skor performa atau prediksi seolah-olah hasil aktual sebelum pengujian tersedia.")

elif page == "Validasi & Interpretasi":
    heading("07", page, "Pemeriksaan kualitas data, proses, dan hasil model.")
    for title, desc in [
        ("Validasi data", "Memeriksa format tanggal, satuan, nilai kosong, dan rentang data."),
        ("Validasi proses", "Memastikan tahapan pra-pemrosesan konsisten."),
        ("Validasi model", "Membandingkan prediksi dengan nilai aktual pada data uji."),
        ("Validasi keluaran", "Memeriksa kesesuaian tabel, grafik, dan GUI.")
    ]:
        with st.container(border=True):
            st.markdown(f"**{title}**")
            st.caption(desc)
    st.subheader("Metrik regresi")
    st.latex(r"MAE = \frac{1}{n}\sum_{i=1}^{n}|y_i-\hat{y}_i|")
    st.latex(r"RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2}")
    st.warning("Nilai MAE/RMSE dan kesimpulan performa belum tersedia karena hasil pengujian model belum diterima.")
    st.write("Interpretasi akhir perlu menghubungkan pola curah hujan, parameter atmosfer, keluaran model, periode data, dan keterbatasan dataset.")

elif page == "GUI":
    heading("08", page, "Mockup awal aplikasi pemantauan curah hujan.")
    draft("Ini prototipe tampilan dengan data dummy untuk backup desain. Bukan screenshot atau implementasi final aplikasi teman kelompok.")
    st.markdown("### Rainfall Monitoring · Dago")
    st.caption("PROTOTIPE ANTARMUKA — DATA DUMMY")
    cols = st.columns(4)
    for c, label, value in zip(cols,
        ["Curah hujan", "Suhu udara", "Kelembapan", "Kategori"],
        ["12.4 mm", "24.5 °C", "80%", "Ringan"]):
        c.metric(label, value, "Contoh")
    left, right = st.columns([1.5, 1])
    with left:
        with st.container(border=True):
            st.markdown("**Tren curah hujan (contoh)**")
            demo = pd.DataFrame({"Curah hujan (mm)": [4, 12, 0, 24, 8, 42, 16]},
                                index=["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"])
            st.line_chart(demo)
    with right:
        with st.container(border=True):
            st.markdown("**Input parameter demo**")
            temp = st.number_input("Suhu (°C)", value=24.5, step=0.5)
            humidity = st.slider("Kelembapan relatif (%)", 0, 100, 80)
            pressure = st.number_input("Tekanan (hPa)", value=1010.0, step=1.0)
            rain = st.number_input("Curah hujan (mm)", min_value=0.0, value=12.4, step=0.1)
            st.write("Kategori contoh:", classify_rainfall(rain))
    st.caption(f"Input demo: suhu {temp:.1f} °C · RH {humidity}% · tekanan {pressure:.1f} hPa.")
    st.subheader("Komponen GUI yang direncanakan")
    st.markdown("1. Pemilihan/pemuatan dataset.\n2. Ringkasan statistik meteorologi.\n3. Grafik historis curah hujan.\n4. Panel hasil prediksi/klasifikasi.\n5. Kategori dan interpretasi hasil.")
    st.info("Menunggu kode GUI desktop, flowchart final, dan screenshot aplikasi dari anggota kelompok.")

st.markdown("---")
st.caption("Rainfall Data Analyzer · Kelompok B07 | Dokumentasi pengembangan; bagian bertanda draft masih sementara.")
