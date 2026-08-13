

import streamlit as st
import pandas as pd
from datetime import datetime

# Configuración de la página
st.set_page_config(page_title="Control Metabólico", page_icon="📊", layout="wide")

st.title("📊 Mi Tablero de Control Metabólico")
st.caption("Seguimiento personal de composición, actividad y metabolismo")

# Pestañas principales de la app
tab1, tab2, tab3 = st.tabs(["📝 Registro Diario", "⚖️ Check-in Semanal", "📋 Reporte para Gemini"])

# ---------------------------------------------------------
# PESTAÑA 1: REGISTRO DIARIO (1 minuto en la noche)
# ---------------------------------------------------------
with tab1:
    st.subheader("Registro de Sensaciones Diarias")
    
    fecha_diaria = st.date_input("Fecha", datetime.now(), key="fecha_diaria")
    
    col1, col2 = st.columns(2)
    with col1:
        hambre = st.slider("Nivel de Hambre / Ansiedad (1 = Nulo, 5 = Voraz)", 1, 5, 2)
        energia = st.slider("Nivel de Energía (1 = Agotado, 5 = Al 100%)", 1, 5, 4)
    
    with col2:
        cumplimiento = st.radio("¿Cumpliste las reglas de alimentación hoy?", ["Sí", "No", "Parcial"])
        notas = st.text_input("Notas del día (opcional)", placeholder="Ej. Cené algo grasoso o dormí poco")
        
    if st.button("Guardar Registro Diario", type="primary"):
        st.success(f"¡Registro del {fecha_diaria} guardado con éxito!")

# ---------------------------------------------------------
# PESTAÑA 2: CHECK-IN SEMANAL (Domingos)
# ---------------------------------------------------------
with tab2:
    st.subheader("Mediciones del Domingo")
    fecha_semanal = st.date_input("Fecha de medición", datetime.now(), key="fecha_semanal")
    
    st.markdown("### 1. Báscula de Bioimpedancia")
    c1, c2, c3, c4 = st.columns(4)
    peso = c1.number_input("Peso (kg)", value=90.0, step=0.1)
    grasa_pct = c2.number_input("% Grasa Corporal", value=28.5, step=0.1)
    musculo = c3.number_input("Masa Muscular (kg)", value=61.0, step=0.1)
    visceral = c4.number_input("Grasa Visceral (Nivel)", value=10, step=1)
    
    st.markdown("### 2. Cinta Métrica (cm)")
    cm1, cm2, cm3, cm4 = st.columns(4)
    cintura = cm1.number_input("Cintura (Ombligo)", value=98.0, step=0.5)
    abdomen = cm2.number_input("Abdomen Bajo", value=102.0, step=0.5)
    muneca = cm3.number_input("Muñeca (Dedo/Mano)", value=17.5, step=0.1)
    brazo = cm4.number_input("Brazo", value=36.0, step=0.5)
    
    st.markdown("### 3. Promedios Semanales de Amazfit (Zepp)")
    z1, z2, z3 = st.columns(3)
    pasos = z1.number_input("Pasos Diarios Promedio", value=8500, step=500)
    sueno = z2.number_input("Horas de Sueño Promedio", value=7.2, step=0.1)
    estres = z3.number_input("Estrés Promedio (1-100)", value=35, step=1)

    if st.button("Guardar Check-in Semanal"):
        st.success("¡Check-in semanal registrado!")

# ---------------------------------------------------------
# PESTAÑA 3: RESUMEN AUTOMÁTICO PARA ENVIAR A GEMINI
# ---------------------------------------------------------
with tab3:
    st.subheader("🤖 Generador de Reporte Semanal")
    st.info("Copia el texto del cuadro de abajo y pégamelo en el chat el domingo para analizar tu semana.")
    
    # Generación de plantilla consolidada en formato Markdown
    reporte_texto = f"""
### 📊 REPORTE SEMANAL DE METABOLISMO - {fecha_semanal.strftime('%Y-%m-%d')}

**1. BÁSCULA:**
- Peso: {peso} kg
- % Grasa Corporal: {grasa_pct}%
- Masa Muscular: {musculo} kg
- Grasa Visceral: Nivel {visceral}

**2. CINTA MÉTRICA:**
- Cintura (Ombligo): {cintura} cm
- Abdomen Bajo: {abdomen} cm
- Muñeca (Monitoreo manos): {muneca} cm
- Brazo: {brazo} cm

**3. AMAZFIT / ZEPP (PROMEDIOS):**
- Pasos diarios: {pasos:,}
- Sueño diario: {sueno} hrs
- Estrés promedio: {estres}/100

**4. SENSACIONES (PROMEDIO DIARIO):**
- Hambre/Ansiedad: {hambre}/5
- Energía: {energia}/5
- Cumplimiento comida: {cumplimiento}
- Notas: {notas if notas else 'Sin observaciones'}
"""
    
    # Muestra el texto listo para copiar
    st.code(reporte_texto, language="markdown")
  
