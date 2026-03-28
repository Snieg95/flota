import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Flota Pojazdów", layout="wide")
st.title("🚗 Flota Pojazdów – Przeglądy i Ubezpieczenia")

# === ŁADOWANIE DANYCH ===
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("pojazdy.csv")
    except FileNotFoundError:
        df = pd.DataFrame(columns=["Nazwa", "Rejestracja", "Przegląd", "Ubezpieczenie"])
        df.to_csv("pojazdy.csv", index=False)
    return df

df = load_data()

# === DASHBOARD Z KAFELKAMI ===
cols = st.columns(4)  # 4 kafelki w rzędzie (możesz zmienić na 3)

for idx, row in df.iterrows():
    with cols[idx % 4]:
        try:
            przeglad = datetime.strptime(row["Przegląd"], "%Y-%m-%d").date()
            ubez = datetime.strptime(row["Ubezpieczenie"], "%Y-%m-%d").date()
            today = datetime.now().date()
            
            dni_do_przegladu = (przeglad - today).days
            dni_do_ubez = (ubez - today).days
            
            status_p = "🟢" if dni_do_przegladu > 30 else "🟡" if dni_do_przegladu > 0 else "🔴"
            status_u = "🟢" if dni_do_ubez > 30 else "🟡" if dni_do_ubez > 0 else "🔴"
            
            st.markdown(f"""
            <div style="border: 2px solid #ddd; padding: 15px; border-radius: 15px; background: white; text-align: center;">
                <h3>{row['Nazwa']}</h3>
                <h4>{row['Rejestracja']}</h4>
                <p><b>Przegląd:</b> {row['Przegląd']} {status_p}</p>
                <p><b>Ubezpieczenie:</b> {row['Ubezpieczenie']} {status_u}</p>
            </div>
            """, unsafe_allow_html=True)
        except:
            st.error("Błąd daty")

# === EDYCJA DANYCH (najwygodniejsza część) ===
st.divider()
st.subheader("✏️ Edycja floty")

edited_df = st.data_editor(
    df,
    num_rows="dynamic",
    use_container_width=True,
    column_config={
        "Przegląd": st.column_config.DateColumn(format="YYYY-MM-DD"),
        "Ubezpieczenie": st.column_config.DateColumn(format="YYYY-MM-DD"),
    }
)

if st.button("💾 Zapisz zmiany"):
    edited_df.to_csv("pojazdy.csv", index=False)
    st.success("Zapisano!")
    st.rerun()
