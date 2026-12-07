import streamlit as st

st.title("🎙️ Calculadora de Tiempo para Guiones")
st.write("Pega tu texto para saber cuánto durará al aire.")

guion = st.text_area("Escribe o pega tu guion aquí:", height=200)
velocidad = st.slider("Palabras por minuto (Ritmo de lectura):", 100, 200, 150)

if guion:
    palabras = len(guion.split())
    minutos_totales = palabras / velocidad
    minutos = int(minutos_totales)
    segundos = int((minutos_totales - minutos) * 60)
    
    st.success(f"Total de palabras: {palabras}")
    st.info(f"⏱️ Tiempo estimado al aire: {minutos} min y {segundos} seg.")
