import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard Penjualan",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Dashboard Penjualan Sederhana")
st.caption("Contoh dashboard sederhana menggunakan Streamlit")

st.markdown("---")

data = {
    "Bulan": ["Januari", "Februari", "Maret", "April", "Mei"],
    "Penjualan": [120, 150, 100, 170, 160]
}

df = pd.DataFrame(data)

st.subheader("📋 Data Penjualan")
st.dataframe(df, use_container_width=True)

st.subheader("🔎 Filter Data")

col1, col2 = st.columns(2)

with col1:
    bulan_pilih = st.selectbox(
        "Pilih bulan:",
        df["Bulan"]
    )

with col2:
    max_penjualan = st.slider(
        "Penjualan maksimal:",
        min_value=100,
        max_value=200,
        value=200
    )

penjualan_bulan = df[df["Bulan"] == bulan_pilih]["Penjualan"].values[0]

st.success(f"Penjualan bulan **{bulan_pilih}**: **{penjualan_bulan}**")

filtered_df = df[df["Penjualan"] <= max_penjualan]

st.subheader("📈 Grafik Penjualan")
st.bar_chart(filtered_df.set_index("Bulan"))

st.markdown("---")
st.caption("Dibuat sebagai project portfolio Streamlit")
