import streamlit as st
import os
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors

st.set_page_config(page_title="Google API Key Generator", page_icon="🔑")

st.title("🔑 Google API Key Generator (via OAuth)")

# OAuth config dari Streamlit Secrets
CLIENT_ID = st.secrets.get("CLIENT_ID")
CLIENT_SECRET = st.secrets.get("CLIENT_SECRET")
REDIRECT_URI = st.secrets.get("REDIRECT_URI", "http://localhost:8501")

SCOPES = ["https://www.googleapis.com/auth/cloud-platform"]

st.info("Login dengan Google diperlukan untuk membuat API Key. "
        "Pastikan Anda sudah menambahkan CLIENT_ID dan CLIENT_SECRET "
        "di Secrets Streamlit Cloud.")

project_id = st.text_input("Masukkan Project ID:")
display_name = st.text_input("Display Name:", "generated-key")

if st.button("Buat API Key"):
    if not CLIENT_ID or not CLIENT_SECRET:
        st.error("CLIENT_ID dan CLIENT_SECRET belum diset di Secrets.")
    elif not project_id:
        st.error("Project ID wajib diisi.")
    else:
        try:
            # Inisialisasi service API Keys
            service = googleapiclient.discovery.build(
                "apikeys", "v2"
            )

            parent = f"projects/{project_id}/locations/global"
            body = {"displayName": display_name}

            op = service.projects().locations().keys().create(
                parent=parent, body=body
            ).execute()

            st.success("API Key berhasil dibuat (lihat JSON di bawah).")
            st.json(op)
        except Exception as e:
            st.error(f"Gagal membuat API key: {e}")
