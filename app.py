import os
import io
import re
import numpy as np
import pandas as pd
import streamlit as st
from PIL import Image
import speech_recognition as sr
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

st.set_page_config(page_title="Catrina IA - Capula", page_icon="💀", layout="wide")

# [REEMPLAZAR] Título y descripción del proyecto Catrina IA
st.title("💀 Catrina IA: Las artesanías de Capula cobran vida")
st.markdown(
    """
    **Asistente interactivo inteligente** para difundir el patrimonio artesanal, las técnicas de alfarería 
    y la identidad cultural de **Capula, Michoacán**.  
    *CECyTEM Plantel 33 Capula · Módulo II · Grupo 338 · Equipo: Daneli y Ariana*
    """
)

# [REEMPLAZAR] Acciones / respuestas guía por intención de consulta
ACCION = {
    "elaboracion_materiales": "Consultar ficha técnica de barro, pigmentos naturales, punteado y proceso de horneado.",
    "historia_significado": "Compartir el origen histórico, simbología cultural y herencia artesanal de Capula.",
    "uso_cuidado": "Indicar recomendaciones de curado, limpieza, conservación y uso seguro de la pieza."
}

# [REEMPLAZAR] Diccionario de piezas y sinónimos (coincide con datos/piezas.csv y datos/piezas_ejemplo/)
PIEZAS = {
    "catrina_tradicional": ["catrina", "catrina tradicional", "rebozo", "vestido", "escultura"],
    "catrina_garbancera": ["garbancera", "sombrero", "plumas", "posada", "elegante"],
    "olla_punteada": ["olla", "vasija", "punteada", "punteado", "cantaro"],
    "cazuela_barro": ["cazuela", "mole", "guiso", "cocina", "asas"],
    "plato_punteado": ["plato", "vajilla", "loza", "decorativo", "muro"],
    "jarro_capula": ["jarro", "taza", "cafe", "atole", "bebida"]
}

@st.cache_resource
def cargar_catalogo():
    return pd.read_csv("datos/piezas.csv")

@st.cache_resource
def entrenar_modelo_texto():
    datos = pd.read_csv("datos/consultas.csv")
    modelo = make_pipeline(TfidfVectorizer(), MultinomialNB())
    modelo.fit(datos["consulta"], datos["categoria"])
    return modelo, len(datos)

def detectar_pieza_en_texto(texto: str):
    texto_limpio = texto.lower()
    # Los nombres concretos deben ganar a descriptores compartidos como
    # "punteado" o "catrina" (p. ej. "punteado plato", "catrina garbancera").
    prioridades = [
        ("catrina_garbancera", "garbancera"),
        ("plato_punteado", "plato"),
        ("jarro_capula", "jarro"),
        ("cazuela_barro", "cazuela"),
        ("olla_punteada", "olla"),
        ("catrina_tradicional", "catrina tradicional"),
        ("catrina_tradicional", "catrina"),
    ]
    for clave, termino in prioridades:
        if re.search(rf"\b{re.escape(termino)}\b", texto_limpio):
            return clave
    # Para sinónimos secundarios, prefiere la coincidencia más larga.
    coincidencias = [
        (len(palabra), clave)
        for clave, sinonimos in PIEZAS.items()
        for palabra in sinonimos
        if re.search(rf"\b{re.escape(palabra)}\b", texto_limpio)
    ]
    return max(coincidencias)[1] if coincidencias else None

def extraer_histograma(imagen: Image.Image) -> np.ndarray:
    img_rgb = imagen.convert("RGB").resize((128, 128))
    hist = np.array(img_rgb.histogram(), dtype=np.float32)
    norma = np.linalg.norm(hist)
    return hist / norma if norma > 0 else hist

def clasificar_imagen_artesania(imagen_subida: Image.Image, carpeta_base="datos/piezas_ejemplo"):
    if not os.path.exists(carpeta_base):
        return None, 0.0
    hist_consulta = extraer_histograma(imagen_subida)
    mejor_pieza = None
    mejor_similitud = -1.0

    for pieza in PIEZAS.keys():
        ruta_pieza = os.path.join(carpeta_base, pieza)
        if not os.path.isdir(ruta_pieza):
            continue
        archivos = [f for f in os.listdir(ruta_pieza) if f.lower().endswith((".png", ".jpg", ".jpeg"))]
        for archivo in archivos:
            try:
                ref_img = Image.open(os.path.join(ruta_pieza, archivo))
                hist_ref = extraer_histograma(ref_img)
                similitud = float(np.dot(hist_consulta, hist_ref))
                if similitud > mejor_similitud:
                    mejor_similitud = similitud
                    mejor_pieza = pieza
            except Exception:
                continue
    return mejor_pieza, mejor_similitud

catalogo_df = cargar_catalogo()
modelo_texto, total_ejemplos = entrenar_modelo_texto()

st.sidebar.header("Información del Sistema")
st.sidebar.metric("Consultas entrenadas (S1+S2)", f"{total_ejemplos} ejemplos")
st.sidebar.metric("Piezas catalogadas (S3)", f"{len(catalogo_df)} artesanías")
st.sidebar.info("Si el audio falla o no tienes micrófono, escribe tu pregunta directamente en el Paso 2.")

st.divider()

# ==============================================================================
# PARTE 1: S2 Voz y Lenguaje Natural (Entrada por audio o texto)
# ==============================================================================
st.header("1. Pregunta por voz (Submódulo S2 - Voz y Texto)")
col_audio1, col_audio2 = st.columns(2)

texto_transcrito = ""
with col_audio1:
    audio_grabado = st.audio_input("Graba tu consulta sobre la artesanía")
with col_audio2:
    audio_archivo = st.file_uploader("O sube un archivo de audio (.wav)", type=["wav"])

audio_fuente = audio_grabado if audio_grabado is not None else audio_archivo

if audio_fuente is not None:
    try:
        reconocedor = sr.Recognizer()
        with sr.AudioFile(io.BytesIO(audio_fuente.read())) as source:
            audio_data = reconocedor.record(source)
            texto_transcrito = reconocedor.recognize_google(audio_data, language="es-MX")
            st.success(f"Audio transcrito: **{texto_transcrito}**")
    except Exception:
        st.warning("No se pudo transcribir el audio (verifica conexión a internet o formato .wav). Escribe tu consulta abajo.")

# ==============================================================================
# PARTE 2: S1 + S2 Machine Learning y Procesamiento de Lenguaje Natural
# ==============================================================================
st.header("2. Consulta al asistente artesanal (Submódulos S1 + S2)")
consulta_usuario = st.text_area(
    "Escribe o edita tu pregunta sobre alguna artesanía de Capula:",
    value=texto_transcrito,
    placeholder="Ejemplo: ¿Cómo se elabora esta catrina de barro y qué significado tiene?"
)

if st.button("Analizar consulta", type="primary"):
    if not consulta_usuario or not consulta_usuario.strip():
        st.error("⚠️ Por favor escribe una pregunta válida antes de analizar.")
    else:
        consulta_limpia = consulta_usuario.lower().strip()
        # No clasifiques cadenas de números o signos como si expresaran una
        # intención aprendida; usa la categoría por defecto de la matriz.
        categoria_pred = (
            modelo_texto.predict([consulta_limpia])[0]
            if re.search(r"[a-záéíóúñü]", consulta_limpia)
            else "uso_cuidado"
        )
        pieza_mencionada = detectar_pieza_en_texto(consulta_usuario)

        st.success(f"**Intención detectada (S1/S2):** `{categoria_pred}`")
        st.info(f"**Guía de respuesta:** {ACCION.get(categoria_pred, 'Consulta general del catálogo')}")

        if pieza_mencionada:
            fila = catalogo_df[catalogo_df["pieza"] == pieza_mencionada].iloc[0]
            st.subheader(f"Ficha documentada: {fila['nombre_mostrar']}")
            st.write(f"**Descripción:** {fila['descripcion']}")
            st.write(f"**Materiales y técnica:** {fila['materiales_tecnica']}")
            st.write(f"**Significado cultural:** {fila['significado_cultural']}")
            st.write(f"**Uso y cuidado:** {fila['cuidado_uso']}")
        else:
            st.warning("No se mencionó una pieza específica en la pregunta. Puedes consultar el catálogo completo abajo o subir una foto en el Paso 3.")

st.divider()

# ==============================================================================
# PARTE 3: S3 Visión Artificial (Reconocimiento visual de artesanías)
# ==============================================================================
st.header("3. Reconocimiento visual de artesanías (Submódulo S3 - Visión Artificial)")
foto_subida = st.file_uploader("Sube una fotografía de la artesanía (.png, .jpg, .jpeg)", type=["png", "jpg", "jpeg"])

if foto_subida is not None:
    try:
        imagen = Image.open(foto_subida)
        col_img, col_res = st.columns([1, 2])
        with col_img:
            st.image(imagen, caption="Imagen cargada por el visitante", width="stretch")
        with col_res:
            pieza_visual, similitud = clasificar_imagen_artesania(imagen)
            if pieza_visual is None:
                st.warning("No se encontraron imágenes de referencia en `datos/piezas_ejemplo/`.")
            else:
                fila_vis = catalogo_df[catalogo_df["pieza"] == pieza_visual].iloc[0]
                st.success(f"**Artesanía identificada:** {fila_vis['nombre_mostrar']} (`{pieza_visual}`)")
                st.metric("Similitud cromática (Coseno)", f"{similitud * 100:.1f}%")
                st.write(f"**Descripción:** {fila_vis['descripcion']}")
                st.write(f"**Técnica y materiales:** {fila_vis['materiales_tecnica']}")
                st.write(f"**Significado cultural:** {fila_vis['significado_cultural']}")
                st.write(f"**Cuidado recomendado:** {fila_vis['cuidado_uso']}")
    except Exception as e:
        st.error(f"No se pudo procesar la imagen subida. Verifica que sea un archivo gráfico válido. ({e})")

with st.expander("Ver catálogo completo de artesanías de Capula"):
    st.dataframe(catalogo_df, width="stretch")
