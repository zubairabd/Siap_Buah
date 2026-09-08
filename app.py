import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.linear_model import LinearRegression
import os

# 1. KONFIGURASI HALAMAN UTAMA
st.set_page_config(
    page_title="SIAP-BUAH Multi-Tahun BPS",
    page_icon="🍎",
    layout="wide"
)

st.title("SIAP-BUAH: Sistem Informasi & Analisis Prediktif Produksi Buah")
st.subheader("Dashboard Interaktif Berbasis Data Riil Multi-Tahun BPS Indonesia")
st.markdown("---")

# Koordinat Provinsi Indonesia untuk Visualisasi Peta
KOORDINAT_PROVINSI = {
    'Aceh': [4.1755, 96.7901], 'Sumatera Utara': [2.1154, 99.5451],
    'Sumatera Barat': [-0.7399, 100.8086], 'Riau': [0.2933, 101.7068],
    'Jambi': [-1.6186, 103.6131], 'Sumatera Selatan': [-3.3194, 104.9145],
    'Bengkulu': [-3.7928, 102.2608], 'Lampung': [-4.5586, 105.4000],
    'Kepulauan Bangka Belitung': [-2.7410, 106.4406], 'Kepulauan Riau': [3.9162, 108.2429],
    'DKI Jakarta': [-6.2088, 106.8456], 'Jawa Barat': [-7.0909, 107.6689],
    'Jawa Tengah': [-7.1510, 110.1403], 'DI Yogyakarta': [-7.8753, 110.4263],
    'Jawa Timur': [-7.5360, 112.2384], 'Banten': [-6.4058, 106.0600],
    'Bali': [-8.4095, 115.1889], 'Nusa Tenggara Barat': [-8.6529, 117.3616],
    'Nusa Tenggara Timur': [-8.6573, 121.0794], 'Kalimantan Barat': [-0.2788, 111.4753],
    'Kalimantan Tengah': [-1.6814, 113.3824], 'Kalimantan Selatan': [-3.0926, 115.2838],
    'Kalimantan Timur': [0.5387, 116.4194], 'Kalimantan Utara': [2.7259, 116.2910],
    'Sulawesi Utara': [0.6247, 123.9750], 'Sulawesi Tengah': [-1.4300, 121.4457],
    'Sulawesi Selatan': [-3.6687, 119.9741], 'Sulawesi Tenggara': [-4.1449, 122.1746],
    'Gorontalo': [0.6999, 122.4467], 'Sulawesi Barat': [-2.8441, 119.2321],
    'Maluku': [-3.2385, 130.1453], 'Maluku Utara': [1.5700, 127.8000],
    'Papua Barat': [-1.3361, 133.1747], 'Papua': [-4.2699, 138.0803]
}

# 2. FUNGSI PENGOLAH FORMAT CSV BPS
def parse_bps_file(nama_file, tahun):
    if isinstance(nama_file, str) and not os.path.exists(nama_file):
        return pd.DataFrame()
        
    try:
        if hasattr(nama_file, 'seek'):
            nama_file.seek(0)
            
        df = pd.read_csv(nama_file)
        if df.empty:
            return pd.DataFrame()
            
        df.rename(columns={df.columns[0]: 'Provinsi'}, inplace=True)
        df = df.dropna(subset=['Provinsi'])
        
        df_long = df.melt(id_vars=['Provinsi'], var_name='Jenis_Buah', value_name='Produksi_Kuintal')
        df_long['Jenis_Buah'] = df_long['Jenis_Buah'].apply(
            lambda x: str(x).replace('Produksi ', '').split(' (')[0].strip()
        )
        df_long['Tahun'] = tahun
        
        df_long['Latitude'] = df_long['Provinsi'].map(lambda x: KOORDINAT_PROVINSI.get(str(x).strip(), [np.nan, np.nan])[0])
        df_long['Longitude'] = df_long['Provinsi'].map(lambda x: KOORDINAT_PROVINSI.get(str(x).strip(), [np.nan, np.nan])[1])
        
        df_long['Produksi_Kuintal'] = df_long['Produksi_Kuintal'].astype(str).str.replace('.', '', regex=False).str.replace(',', '.', regex=False)
        df_long['Produksi_Kuintal'] = df_long['Produksi_Kuintal'].str.replace('-', '0', regex=False)
        df_long['Produksi_Kuintal'] = pd.to_numeric(df_long['Produksi_Kuintal'], errors='coerce').fillna(0)
        
        return df_long.dropna(subset=['Latitude', 'Longitude'])
    except Exception as e:
        st.error(f"Gagal memproses data tahun {tahun}: {e}")
        return pd.DataFrame()

# 3. SCANNING & KONSOLIDASI OTOMATIS SEMUA FILE CSV DI FOLDER
def compile_database_dari_folder():
    list_df = []
    for file in os.listdir('.'):
        if file.startswith('bps_') and file.endswith('.csv'):
            try:
                tahun = int(file.split('_')[1].split('.')[0])
                df_tahun = parse_bps_file(file, tahun)
                if not df_tahun.empty:
                    list_df.append(df_tahun)
            except ValueError:
                continue
                
    if list_df:
        return pd.concat(list_df, ignore_index=True)
    else:
        return pd.DataFrame()

df_database = compile_database_dari_folder()

# 4. SIDEBAR MULTI-UPLOAD & PENYIMPANAN OTOMATIS
st.sidebar.header("Pembaruan Mandiri")
uploaded_files = st.sidebar.file_uploader(
    "Unggah File CSV BPS Baru (Bisa Banyak):", 
    type=["csv"], 
    accept_multiple_files=True
)
tahun_input = st.sidebar.number_input("Tahun untuk Data yang Diunggah:", min_value=2020, max_value=2035, value=2026)

if uploaded_files:
    tombol_simpan = st.sidebar.button("💾 Simpan Permanen Data Baru")
    if tombol_simpan:
        ada_perubahan = False
        for file_terunggah in uploaded_files:
            nama_file_baru = f"bps_{tahun_input}.csv"
            with open(nama_file_baru, "wb") as f:
                f.write(file_terunggah.getbuffer())
            
            st.sidebar.success(f"💾 File '{nama_file_baru}' berhasil disimpan permanen!")
            ada_perubahan = True
            
        if ada_perubahan:
            st.cache_data.clear()
            df_database = compile_database_dari_folder()
            st.rerun()

# 5. VALIDASI & TAMPILAN DASHBOARD UTAMA
if df_database.empty:
    st.warning("⚠️ **Basis Data Masih Kosong!**")
    st.info("""
    Aplikasi belum menemukan file data lokal (`bps_2023.csv`, dll) di folder proyek Anda.
    
    **Langkah Aktivasi Instan:**
    1. Unggah satu atau beberapa file CSV BPS Anda di menu sebelah kiri.
    2. Tentukan tahun datanya.
    3. Klik tombol **Simpan Permanen Data Baru**.
    """)
else:
    st.markdown("### Filter Tampilan Grafis")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        selected_buah = st.selectbox("Pilih Jenis Tanaman Buah:", sorted(df_database['Jenis_Buah'].unique()))
    with col_f2:
        selected_tahun = st.selectbox("Pilih Tahun Visualisasi Peta:", sorted(df_database['Tahun'].unique(), reverse=True))

    df_map = df_database[(df_database['Jenis_Buah'] == selected_buah) & (df_database['Tahun'] == selected_tahun)]

    col_map, col_table = st.columns([2, 1])
    
    with col_map:
        st.write(f"#### Sebaran Spasial Produksi {selected_buah} - Tahun {selected_tahun}")
        
        # Pembersihan khusus untuk rendering peta
        df_map_clean = df_map.dropna(subset=['Latitude', 'Longitude', 'Produksi_Kuintal']).copy()
        
        if not df_map_clean.empty:
            # Mengatasi kompatibilitas Plotly v5 dan v6
            try:
                # Plotly versi baru
                fig_map = px.scatter_map(
                    df_map_clean, lat="Latitude", lon="Longitude",
                    size="Produksi_Kuintal", color="Produksi_Kuintal",
                    color_continuous_scale=px.colors.sequential.YlOrRd,
                    hover_name="Provinsi",
                    hover_data={"Produksi_Kuintal": ":,.2f", "Latitude": False, "Longitude": False},
                    zoom=3.5, center={"lat": -2.5, "lon": 118.0},
                    height=420
                )
            except AttributeError:
                # Fallback ke Plotly versi lama
                fig_map = px.scatter_mapbox(
                    df_map_clean, lat="Latitude", lon="Longitude",
                    size="Produksi_Kuintal", color="Produksi_Kuintal",
                    color_continuous_scale=px.colors.sequential.YlOrRd,
                    hover_name="Provinsi",
                    hover_data={"Produksi_Kuintal": ":,.2f", "Latitude": False, "Longitude": False},
                    zoom=3.5, center={"lat": -2.5, "lon": 118.0},
                    mapbox_style="carto-positron", height=420
                )
            
            fig_map.update_layout(margin={"r":0,"t":10,"l":0,"b":0})
            st.plotly_chart(fig_map, use_container_width=True)
        else:
            st.warning("Tidak ada data spasial yang valid untuk kombinasi buah dan tahun ini.")

    with col_table:
        st.write("#### Kontribusi Provinsi (Kuintal)")
        if not df_map.empty:
            st.dataframe(
                df_map.sort_values(by="Produksi_Kuintal", ascending=False)[['Provinsi', 'Produksi_Kuintal']],
                use_container_width=True, hide_index=True, height=360
            )
        else:
            st.write("Data tidak tersedia.")

    st.markdown("---")
    
    # 6. ENGINE MACHINE LEARNING: ESTIMASI PROYEKSI MASA DEPAN
    st.write("### 🔮 Proyeksi & Analisis Historis Tren")
    selected_prov = st.selectbox("Pilih Provinsi untuk Estimasi Prediksi:", sorted(df_database['Provinsi'].unique()))
    
    df_pred = df_database[(df_database['Jenis_Buah'] == selected_buah) & (df_database['Provinsi'] == selected_prov)].sort_values(by="Tahun")

    if len(df_pred) >= 2:
        # --- A. BAGIAN PREDIKSI ---
        X = df_pred['Tahun'].values.reshape(-1, 1)
        y = df_pred['Produksi_Kuintal'].values
        
        model = LinearRegression()
        model.fit(X, y)
        
        tahun_target = st.slider("Prediksi untuk Tahun Target:", min_value=2026, max_value=2035, value=2026)
        pred_res = model.predict([[tahun_target]])[0]
        score_r2 = model.score(X, y)
        
        pc1, pc2 = st.columns(2)
        with pc1:
            st.info(f"#### Hasil Estimasi Produksi Tahun {tahun_target}:")
            st.subheader(f"🔮 {max(0.0, pred_res):,.2f} Kuintal".replace(",", "X").replace(".", ",").replace("X", "."))
            st.write(f"Model mendeteksi arah tren sebesar **{model.coef_[0]:+,.2f} Kuintal** per tahun.")
        with pc2:
            st.info("#### Parameter Keandalan Prediksi:")
            st.subheader(f"🎯 R² Score: {score_r2:.4f}")
        
        # --- B. BAGIAN GRAFIK HISTORIS ---
        st.write(f"#### Grafik Tren Historis Produksi di {selected_prov}")
        fig_line = px.line(
            df_pred, x="Tahun", y="Produksi_Kuintal",
            markers=True,
            title=f"Tren Produksi {selected_buah} di {selected_prov}",
            line_shape="spline",
            color_discrete_sequence=["#FF4B4B"]
        )
        fig_line.update_layout(xaxis=dict(tickmode='linear'))
        st.plotly_chart(fig_line, use_container_width=True)

    else:
        st.info("💡 Modul prediksi otomatis (Machine Learning) akan terbuka jika data minimal 2 tahun yang berbeda sudah masuk ke dalam sistem.")
