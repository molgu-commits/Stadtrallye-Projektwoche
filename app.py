import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import datetime

# Seite konfigurieren
st.set_page_config(page_title="Luxemburg Rallye Logger")

# Verbindung zum Google Sheet herstellen
# Die URL trägst du später in die "Secrets" bei Streamlit ein oder direkt hier (für Tests)
url = "https://docs.google.com/spreadsheets/d/1ttKFvFw2OGpXyDeZ3Jf8DVsW-O1P9q5qR9TmrV3cit0/edit?pli=1&gid=0#gid=0"
conn = st.connection("gsheets", type=GSheetsConnection)

st.title("🇱🇺 Stadtrallye Check-in")

with st.form(key="rallye_form"):
    team = st.text_input("Team Name")
    s1 = st.selectbox("Richtung Gëlle Fra", ["Norden", "Osten", "Süden", "Westen"])
    s2_schritte = st.number_input("Schritte der Wache", min_value=0)
    s2_text = st.text_area("Meinung Monarchie")
    s5_spruch = st.text_input("Wahlspruch Deutsch")
    
    submit = st.form_submit_button("Ergebnisse absenden")

if submit:
    if team:
        # Neue Datenzeile erstellen
        new_data = pd.DataFrame([{
            "Zeitstempel": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Team": team,
            "Station1_Antwort": s1,
            "Station2_Schritte": s2_schritte,
            "Station2_Text": s2_text,
            "Station5_Wahlspruch": s5_spruch
        }])
        
        # Bestehende Daten laden, neue hinzufügen und speichern
        existing_data = conn.read(spreadsheet=url)
        updated_df = pd.concat([existing_data, new_data], ignore_index=True)
        conn.update(spreadsheet=url, data=updated_df)
        
        st.success("Erfolgreich gespeichert! Viel Spaß bei der nächsten Station.")
        st.balloons()
    else:
        st.error("Bitte Team-Namen eingeben!")