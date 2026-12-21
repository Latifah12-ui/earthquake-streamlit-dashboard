import pandas as pd
import plotly.express as px
import psycopg2
import streamlit as st

st.set_page_config(page_title="Dashboard gempa UTC", layout="wide")


@st.cache_data(ttl=300)
def query(sql):
    conn = psycopg2.connect(st.secrets["DB_URL"], connect_timeout=15)
    try:
        with conn, conn.cursor() as cur:
            cur.execute(sql)
            return pd.DataFrame(cur.fetchall(), columns=[d[0] for d in cur.description])
    finally:
        conn.close()


df = query("""SELECT event_id, event_time_utc, magnitude, depth_km, latitude, longitude, place,
    country_region, mag_category, depth_category, tsunami, alert, sig, event_type FROM fact_events""")
st.title("Aktivitas gempa (UTC)")
if df.empty:
    st.info("Tabel fact_events masih kosong. Jalankan notebook ETL dulu.")
    st.stop()

df["event_time_utc"] = pd.to_datetime(df["event_time_utc"], utc=True)
df["alert"] = df["alert"].fillna("tanpa alert")
total = len(df)

s = st.sidebar
first, last = df.event_time_utc.min().date(), df.event_time_utc.max().date()
dates = s.date_input("Rentang tanggal UTC", (first, last), first, last)
start, end = (dates[0], dates[-1]) if dates else (first, last)
mask = df.event_time_utc.dt.date.between(start, end)

countries = s.multiselect("Negara/wilayah", sorted(df.country_region.dropna().unique()))
if countries:
    mask &= df.country_region.isin(countries)

for col, label in [("magnitude", "Magnitudo"), ("depth_km", "Kedalaman (km)")]:
    lo, hi = float(df[col].min()), float(df[col].max())
    if lo < hi:
        a, b = s.slider(label, lo, hi, (lo, hi))
        mask &= df[col].between(a, b)

for col, label in [("mag_category", "Kategori magnitudo"), ("depth_category", "Kategori kedalaman"),
                   ("alert", "Level alert"), ("event_type", "Tipe event")]:
    picked = s.multiselect(label, sorted(df[col].dropna().unique()))
    if picked:
        mask &= df[col].isin(picked)
if s.checkbox("Hanya event berflag tsunami"):
    mask &= df.tsunami == 1

f = df[mask]
k = st.columns(4)
k[0].metric("Event terfilter", f"{len(f):,}")
k[0].caption(f"dari {total:,} event")
k[1].metric("Magnitudo maks.", "-" if f.empty else f"{f.magnitude.max():.1f}")
k[2].metric("Rata-rata kedalaman", "-" if f.empty else f"{f.depth_km.mean():.1f} km")
k[3].metric("Flag tsunami", int((f.tsunami == 1).sum()))

t1, t2, t3, t4 = st.tabs(["Ringkasan", "Peta", "Data", "Riwayat run"])
if f.empty:
    t1.info("Tidak ada event yang cocok. Longgarkan filter.")
else:
    with t1:
        daily = f.groupby(f.event_time_utc.dt.date).size().rename("jumlah").reset_index()
        st.plotly_chart(px.line(daily, x="event_time_utc", y="jumlah", title="Tren harian", markers=True))
        a, b = st.columns(2)
        a.plotly_chart(px.histogram(f, x="magnitude", title="Distribusi magnitudo"))
        b.plotly_chart(px.histogram(f, x="depth_km", title="Distribusi kedalaman"))
        top = f.country_region.value_counts().head(10).rename_axis("wilayah").reset_index(name="jumlah")
        st.plotly_chart(px.bar(top, x="jumlah", y="wilayah", orientation="h", title="10 wilayah teratas")
                        .update_yaxes(autorange="reversed"))
    with t2:
        st.plotly_chart(px.scatter_geo(f, lat="latitude", lon="longitude", color="depth_category",
                                       hover_name="place", hover_data=["magnitude", "depth_km"],
                                       projection="natural earth"))
with t3:
    word = st.text_input("Cari lokasi atau ID")
    shown = f
    if word:
        shown = f[f.place.str.contains(word, case=False, na=False, regex=False)
                  | f.event_id.str.contains(word, case=False, regex=False)]
    st.dataframe(shown.sort_values("event_time_utc", ascending=False), hide_index=True)
with t4:
    st.dataframe(query("""SELECT run_id, window_start_utc, window_end_utc, raw_count, clean_count,
        rejected_count, execution_duration_sec, status FROM pipeline_runs
        ORDER BY created_at DESC LIMIT 50"""), hide_index=True)
