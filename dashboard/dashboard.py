from pathlib import Path
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Air Quality Analysis", page_icon="🌫️", layout="wide")

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "main_data.csv"

@st.cache_data(show_spinner="Memuat data kualitas udara...")
def load_data(path: str) -> pd.DataFrame:
    data = pd.read_csv(path, parse_dates=["datetime"])
    data["month_start"] = pd.to_datetime(data["datetime"]).dt.to_period("M").dt.to_timestamp()
    data["hour"] = pd.to_datetime(data["datetime"]).dt.hour
    return data

st.title("🌫️ Air Quality Monitoring Dashboard")
st.caption("Eksplorasi konsentrasi polutan pada 12 stasiun pemantauan Beijing | Maret 2013–Februari 2017")

if not DATA_PATH.exists():
    st.error(f"Data tidak ditemukan: {DATA_PATH}. Pastikan file main_data.csv berada satu folder dengan dashboard.py.")
    st.stop()

df = load_data(str(DATA_PATH))
required = {"datetime", "station", "PM2.5", "PM10", "CO", "NO2", "SO2", "O3"}
missing = required - set(df.columns)
if missing:
    st.error(f"Kolom wajib tidak tersedia: {', '.join(sorted(missing))}")
    st.stop()

# Sidebar filters
st.sidebar.header("Filter Analisis")
stations = sorted(df["station"].dropna().unique().tolist())
selected_stations = st.sidebar.multiselect("Stasiun", stations, default=stations)
start_date = df["datetime"].min().date()
end_date = df["datetime"].max().date()
date_range = st.sidebar.date_input("Rentang tanggal", value=(start_date, end_date), min_value=start_date, max_value=end_date)
if isinstance(date_range, tuple) and len(date_range) == 2:
    date_start, date_end = date_range
else:
    date_start, date_end = start_date, end_date

pollutant_options = ["PM2.5", "PM10", "CO", "NO2", "SO2", "O3"]
selected_pollutant = st.sidebar.selectbox("Polutan utama", pollutant_options, index=0)

filtered = df[
    df["station"].isin(selected_stations)
    & df["datetime"].dt.date.between(date_start, date_end)
].copy()

if filtered.empty:
    st.warning("Tidak ada data untuk kombinasi filter tersebut. Silakan ubah filter stasiun atau tanggal.")
    st.stop()

valid_main = filtered[selected_pollutant].dropna()
mean_value = valid_main.mean() if not valid_main.empty else np.nan
median_value = valid_main.median() if not valid_main.empty else np.nan
max_value = valid_main.max() if not valid_main.empty else np.nan
valid_pct = filtered[selected_pollutant].notna().mean() * 100

c1, c2, c3, c4 = st.columns(4)
c1.metric(f"Rata-rata {selected_pollutant}", "—" if pd.isna(mean_value) else f"{mean_value:,.2f}")
c2.metric(f"Median {selected_pollutant}", "—" if pd.isna(median_value) else f"{median_value:,.2f}")
c3.metric(f"Maksimum {selected_pollutant}", "—" if pd.isna(max_value) else f"{max_value:,.2f}")
c4.metric("Kelengkapan pengukuran", f"{valid_pct:.1f}%")
st.caption(f"Menampilkan {len(filtered):,} baris | {filtered['station'].nunique()} stasiun | {date_start} sampai {date_end}. Nilai konsentrasi memakai satuan sesuai dataset sumber.")

st.divider()
left, right = st.columns((1.6, 1))
with left:
    st.subheader(f"Tren bulanan {selected_pollutant}")
    monthly = filtered.groupby("month_start", as_index=False)[selected_pollutant].mean()
    fig = px.line(monthly, x="month_start", y=selected_pollutant, markers=True,
                  labels={"month_start": "Bulan", selected_pollutant: f"Rata-rata {selected_pollutant}"})
    fig.update_layout(height=390, margin=dict(l=10, r=10, t=25, b=10))
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader(f"Perbandingan stasiun — {selected_pollutant}")
    by_station = filtered.groupby("station", as_index=False)[selected_pollutant].mean().sort_values(selected_pollutant)
    fig_station = px.bar(by_station, x=selected_pollutant, y="station", orientation="h",
                         labels={selected_pollutant: "Rata-rata", "station": "Stasiun"})
    fig_station.update_layout(height=390, margin=dict(l=10, r=10, t=25, b=10))
    st.plotly_chart(fig_station, use_container_width=True)

st.divider()
left, right = st.columns(2)
with left:
    st.subheader(f"Pola per jam — {selected_pollutant}")
    hourly = filtered.groupby("hour", as_index=False)[selected_pollutant].mean()
    fig_hour = px.line(hourly, x="hour", y=selected_pollutant, markers=True,
                       labels={"hour": "Jam", selected_pollutant: "Rata-rata"})
    fig_hour.update_xaxes(dtick=1)
    fig_hour.update_layout(height=360, margin=dict(l=10, r=10, t=25, b=10))
    st.plotly_chart(fig_hour, use_container_width=True)
with right:
    st.subheader("Korelasi antarparameter")
    corr_cols = [c for c in pollutant_options + ["TEMP", "PRES", "DEWP", "RAIN", "WSPM"] if c in filtered.columns]
    corr = filtered[corr_cols].corr(numeric_only=True)
    fig_corr = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r", zmin=-1, zmax=1,
                         labels=dict(color="Pearson r"), aspect="auto")
    fig_corr.update_layout(height=360, margin=dict(l=10, r=10, t=25, b=10))
    st.plotly_chart(fig_corr, use_container_width=True)

st.divider()
st.subheader("Distribusi konsentrasi")
valid_dist = filtered[selected_pollutant].dropna()
if not valid_dist.empty:
    fig_hist = px.histogram(filtered.dropna(subset=[selected_pollutant]), x=selected_pollutant, nbins=50,
                            labels={selected_pollutant: f"{selected_pollutant}"})
    fig_hist.update_layout(height=330, margin=dict(l=10, r=10, t=25, b=10))
    st.plotly_chart(fig_hist, use_container_width=True)
else:
    st.info("Tidak ada pengukuran valid untuk polutan terpilih pada filter ini.")

with st.expander("Lihat ringkasan data"):
    summary = filtered.groupby("station")[selected_pollutant].agg(
        Rata_rata="mean", Median="median", Jumlah_pengukuran="count"
    ).reset_index()
    st.dataframe(summary, use_container_width=True, hide_index=True)
    st.dataframe(filtered.head(100), use_container_width=True, hide_index=True)

csv_bytes = filtered.to_csv(index=False).encode("utf-8")
st.download_button("Unduh data sesuai filter (CSV)", data=csv_bytes,
                   file_name="air_quality_filtered.csv", mime="text/csv")
st.caption("Catatan: grafik dan ringkasan bersifat deskriptif. Korelasi tidak menunjukkan hubungan sebab-akibat. Kelengkapan pengukuran ditampilkan karena terdapat missing value pada dataset.")
