# Dashboard Gempa USGS (Window UTC)

Final Project mata kuliah Infrastructure and Platforms Data Science: platform data gempa USGS dengan time window UTC.

## Link

- GitHub: https://github.com/Latifah12-ui/earthquake-streamlit-dashboard
- Streamlit: [isi URL setelah deploy]

## Arsitektur

USGS Earthquake API → PySpark (Google Colab) → Supabase PostgreSQL → Streamlit Community Cloud

Koneksi ke Supabase memakai Session Pooler (IPv4).

## Window data (UTC)

- Mulai: [isi, contoh 2026-12-01T00:00:00Z]
- Selesai: [isi, contoh 2026-12-12T23:59:59Z]

## File

| File | Keterangan |
|---|---|
| `IPSD_160_170.ipynb` | ETL PySpark ke Supabase |
| `schema.sql` | DDL PostgreSQL (cocokkan dengan database sebelum dikumpulkan) |
| `app.py` | Dashboard Streamlit |
| `requirements.txt` | Dependensi dashboard |

## Menjalankan

### 1. ETL di Google Colab

1. Buka `IPSD_160_170.ipynb` di Google Colab.
2. Simpan `DB_URL` (Session Pooler) di Colab Secrets dan aktifkan akses untuk notebook.
3. Jalankan semua sel.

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
| [isi] | [isi] | [isi] |
| [isi] | [isi] | [isi] |
