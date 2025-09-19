# Google API Key Generator (Streamlit)

Aplikasi Streamlit untuk membuat Google Cloud API Key lewat OAuth.

## 🚀 Cara Pakai

1. Upload repo ini ke GitHub.
2. Deploy di [Streamlit Cloud](https://share.streamlit.io/).
3. Tambahkan **Secrets** di Streamlit Cloud (`Settings > Secrets`):
   ```toml
   CLIENT_ID = "xxx.apps.googleusercontent.com"
   CLIENT_SECRET = "xxx"
   REDIRECT_URI = "https://your-app-name.streamlit.app"
   ```
4. Jalankan app. Masukkan Project ID → klik **Buat API Key**.
