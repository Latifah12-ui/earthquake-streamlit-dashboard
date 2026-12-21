# Dashboard Gempa USGS (Window UTC)

Final Project mata kuliah Infrastructure and Platforms Data Science: platform data gempa USGS dengan time window UTC, quality gate PySpark, warehouse Supabase PostgreSQL, dan dashboard Streamlit.

## Link

- GitHub: https://github.com/Latifah12-ui/earthquake-streamlit-dashboard
- Streamlit: https://earthquake-app-dashboard-cb8dp8dpclfnchyntvapfk.streamlit.app/

## Arsitektur

USGS Earthquake API → PySpark (Google Colab) → Supabase PostgreSQL → Streamlit Community Cloud

Koneksi ke Supabase memakai Session Pooler (IPv4).

## Window data (UTC)

- Mulai: `2026-12-01T00:00:00Z` (inklusif)
- Selesai: `2026-12-22T00:00:00Z` (eksklusif), sehingga mencakup 1–21 Desember 2026
- Data terakhir saat run final: 21 Desember 2026 08:16 UTC

## Hasil run final

| Record mentah | Bersih | Ditolak |
|---|---|---|
| 6.970 | 6.670 | 300 |

## File

| File | Keterangan |
|---|---|
| `IPSD_160_170_final.ipynb` | ETL PySpark ke Supabase |
| `schema.sql` | DDL PostgreSQL |
| `app.py` | Dashboard Streamlit |
| `requirements.txt` | Dependensi dashboard |

## Tabel database

| Tabel | Isi |
|---|---|
| `fact_events` | Event gempa yang lolos quality gate |
| `rejected_events` | Record yang ditolak beserta alasannya |
| `pipeline_runs` | Audit setiap run |
| `sum_mag_category` | Ringkasan per kategori magnitudo |
| `sum_depth_category` | Ringkasan per kategori kedalaman |
| `sum_daily_hourly` | Ringkasan per tanggal dan jam UTC |
| `sum_country` | Ringkasan per negara/wilayah |

## Menjalankan

### 1. ETL di Google Colab

1. Buka `IPSD_160_170_final.ipynb` di Google Colab.
2. Simpan `DB_URL` (Session Pooler) di Colab Secrets dan aktifkan akses untuk notebook.
3. Atur `WINDOW_START` dan `WINDOW_END` bila perlu.
4. Jalankan semua sel.

Perhatian: dengan `REPLACE_FACT = True`, isi `fact_events` diganti sesuai window run terakhir (tabel lama dicadangkan lebih dulu). Gunakan `False` untuk mempertahankan data dari window sebelumnya.

### 2. Deploy dashboard

1. Deploy `app.py` dari repository ini di Streamlit Community Cloud.
2. Isi Secrets:

```toml
DB_URL = "postgresql://<user>:<password>@<host-session-pooler>:5432/postgres"
```

Jangan commit `DB_URL` atau password ke repository.

## Tim

| Nama | NIM | Tanggung jawab |
|---|---|---|
| Annida Mayang Eka Pratiwi | L200240160 | Role 1 dan 3: ingestion, dashboard, deployment; Role 4 (bersama) |
| Latifah Puji Lestari | L200240170 | Role 2: Spark dan warehouse; Role 4: koordinator arsitektur, QA, dan laporan |
