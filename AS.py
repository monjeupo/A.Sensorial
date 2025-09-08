# app.py
import streamlit as st

# -------- CONFIGURACIÓN DE LA APP --------
st.set_page_config(page_title="Reflexión Sensorial", page_icon="👃", layout="centered")

st.title("👃👅👀 Análisis Sensorial y los Sentidos")
st.write("Escribe tu reflexión sobre la relación de los sentidos básicos con el Análisis Sensorial:")

# -------- INPUT DEL ALUMNO --------
texto = st.text_area("✍️ Tu reflexión", height=200)

# -------- LISTAS DE PALABRAS CLAVE --------
sentidos = ["gusto", "olfato", "vista", "oído", "tacto"]
sensorial = ["análisis sensorial", "percepción", "umbral", "evaluación", 
             "aceptación", "preferencia", "consumidor", "alimento"]

# -------- ANÁLISIS AUTOMÁTICO --------
if st.button("🔍 Evaluar texto"):
    if len(texto.strip()) == 0:
        st.warning("Por favor, escribe un texto antes de evaluar.")
    else:
        texto_lower = texto.lower()
        
        encontrados_sentidos = [s for s in sentidos if s in texto_lower]
        encontrados_sensorial = [c for c in sensorial if c in texto_lower]

        # Evaluación básica
        if encontrados_sentidos and encontrados_sensorial:
            st.success("✅ Apto: Relacionas los sentidos con el análisis sensorial.")
            st.write(f"- Mencionas los sentidos: {', '.join(encontrados_sentidos)}")
            st.write(f"- Conceptos de análisis sensorial: {', '.join(encontrados_sensorial)}")

        elif encontrados_sentidos and not encontrados_sensorial:
            st.warning("⚠️ Parcial: Hablas de los sentidos pero no los vinculas claramente con el análisis sensorial.")

        elif not encontrados_sentidos and encontrados_sensorial:
            st.warning("⚠️ Parcial: Hablas de análisis sensorial pero no mencionas los sentidos básicos.")

        else:
            st.error("❌ Inapropiado: No se encuentra relación con los sentidos ni con el análisis sensorial.")
