import streamlit as st
import requests
from datetime import datetime

# URL backend Flask
API_URL = "http://localhost:8000"  # Remplace par l'URL publique Azure quand tu déploies

st.set_page_config(page_title="blip bloup", page_icon="🤖", layout="centered")
st.title("blip bloup 🤖")

if "pings" not in st.session_state:
    st.session_state.pings = []

# Fonction pour récupérer l'historique depuis le backend
def refresh_history():
    try:
        url = f"{API_URL}/history?limit=100"
        st.write("Test URL :", url)  # Debug
        resp = requests.get(url)
        st.write("Status code:", resp.status_code)  # Debug
        if resp.status_code == 200:
            st.session_state.pings = resp.json()
        else:
            st.warning("Impossible de récupérer l'historique (status != 200)")
    except Exception as e:
        st.error(f"Erreur de connexion au backend : {e}")

# Bouton Ping
if st.button("Ping"):
    try:
        resp = requests.post(f"{API_URL}/ping")
        if resp.status_code == 200:
            st.success("Ping envoyé !")
            refresh_history()
        else:
            st.error(f"Erreur lors de l'envoi du ping (status {resp.status_code})")
    except Exception as e:
        st.error(f"Erreur lors de l'envoi du ping : {e}")

# Affichage de l'historique
st.subheader("Historique des pings")
refresh_history()
for p in reversed(st.session_state.pings):
    st.write(f"⏱ {p['timestamp']} — IP: {p['ip']}")
