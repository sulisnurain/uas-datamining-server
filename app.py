import streamlit as st

from server import ServerData
from clustering import ServerCluster
from visualisasi import Visualisasi

st.set_page_config(
    page_title="Dashboard Server",
    layout="centered"
)

st.title("📊 Dashboard Analisis Server XAMPP")

server = ServerData("dataset_server.csv")
data = server.load_data()

cluster = ServerCluster(data)
hasil = cluster.proses_kmeans()

# KPI
st.subheader("Key Performance Indicator")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average CPU",
        round(hasil["CPU (%)"].mean(), 2)
    )

with col2:
    st.metric(
        "Average RAM",
        round(hasil["RAM (%)"].mean(), 2)
    )

with col3:
    st.metric(
        "Total Request",
        int(hasil["Request"].sum())
    )

viz = Visualisasi()

st.divider()

# Grafik CPU
st.subheader("📈 Grafik CPU")

fig_cpu = viz.grafik_cpu(hasil)
st.pyplot(fig_cpu, use_container_width=False)

st.divider()

# Grafik RAM
st.subheader("📈 Grafik RAM")

fig_ram = viz.grafik_ram(hasil)
st.pyplot(fig_ram, use_container_width=False)

st.divider()

# Scatter Plot Cluster
st.subheader("🎯 Hasil Clustering K-Means")

fig_cluster = viz.scatter(hasil)
st.pyplot(fig_cluster, use_container_width=False)

st.divider()

# Dataset
with st.expander("📋 Lihat Dataset"):
    st.dataframe(
        hasil,
        use_container_width=True
    )