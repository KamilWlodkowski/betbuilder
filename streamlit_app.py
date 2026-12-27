import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Aplikacja testowa", page_icon="🧪")
st.title("🧪 Aplikacja testowa")

imie = st.text_input("Twoje imię")
if imie:
    st.success(f"Cześć, {imie}! Aplikacja działa.")

liczba_dni = st.slider("Liczba dni", min_value=7, max_value=90, value=30)

generator = np.random.default_rng(42)
dane = pd.DataFrame(
    {
        "Data": pd.date_range("2026-01-01", periods=liczba_dni),
        "Wartość": generator.integers(10, 100, size=liczba_dni),
    }
)

kol1, kol2, kol3 = st.columns(3)
kol1.metric("Suma", int(dane["Wartość"].sum()))
kol2.metric("Średnia", f"{dane['Wartość'].mean():.1f}")
kol3.metric("Maksimum", int(dane["Wartość"].max()))

st.subheader("Wykres")
st.line_chart(dane, x="Data", y="Wartość")

st.subheader("Tabela")
st.dataframe(dane, hide_index=True)

st.download_button(
    "Pobierz CSV",
    data=dane.to_csv(index=False, sep=";").encode("utf-8-sig"),
    file_name="dane_testowe.csv",
    mime="text/csv",
)
