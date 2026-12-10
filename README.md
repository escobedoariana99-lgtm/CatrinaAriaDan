# Catrina IA: Las artesanías de Capula cobran vida

**Proyecto Integrador · Módulo II: Soluciona problemas con herramientas de inteligencia artificial**  
**CECyTEM Plantel 33 Capula · Grupo 338 · Tercer Semestre**  
**Docente:** Ing. Aldo Nicolás García Benítez  

---

## El problema
> "Nuestro sistema ayuda a **los visitantes, turistas y estudiantes que visitan Capula** a **identificar artesanías tradicionales y conocer su elaboración, materiales y significado cultural**, a partir de **fotografías de las piezas, preguntas en lenguaje natural (texto o voz) y un catálogo digital documentado**, entregando **una ficha interactiva con la identificación de la pieza y una explicación personalizada**, porque hoy esa tarea se hace **únicamente preguntando de forma presencial cuando los talleres están abiertos o leyendo etiquetas breves sin contexto ni interacción**."

- **Finalidad:** Contribuir a la difusión de las tradiciones, el patrimonio artesanal y la identidad cultural de Capula, Michoacán mediante inteligencia artificial.
- **Usuarios:** Visitantes de talleres artesanales, turistas de la Feria Nacional de la Catrina y público general.
- **Producto esperado:** Asistente web interactivo en Streamlit que integra reconocimiento visual de artesanías, análisis de catálogo y respuestas en lenguaje natural.

---

## Los datos

Todos los datos residen en la carpeta `datos/` y fueron limpiados y estandarizados (minúsculas, sin valores nulos ni duplicados):

| Archivo / Carpeta | Columna / Estructura | Qué significa | Ejemplo | Origen |
| :--- | :--- | :--- | :--- | :--- |
| `datos/consultas.csv` | `consulta`, `categoria` | 96 preguntas de visitantes (32 por clase) para entrenar el clasificador de intenciones. | `"como se elabora esta catrina de barro"`, `elaboracion_materiales` | Registros realistas creados por el equipo basados en consultas reales en talleres. |
| `datos/piezas.csv` | `pieza`, `nombre_mostrar`, `descripcion`, `materiales_tecnica`, `significado_cultural`, `cuidado_uso` | Catálogo estructurado de 6 artesanías emblemáticas de Capula. | `olla_punteada`, `"Olla Punteada de Capula"`, ... | Observación propia y documentación cultural de Capula. |
| `datos/pruebas.csv` | `id`, `tipo`, `prueba`, `categoria_esperada`, `pieza_esperada` | 10 casos de prueba (Normal, Límite, Error y Sorpresa). | `1`, `Normal`, `"Como se elabora..."`, `elaboracion_materiales`, `catrina_tradicional` | Diseñados por el equipo para validación funcional. |
| `datos/piezas_ejemplo/` | 6 carpetas (`catrina_tradicional`, `catrina_garbancera`, `olla_punteada`, `cazuela_barro`, `plato_punteado`, `jarro_capula`) | 3 imágenes de referencia (`.png`) por cada artesanía (18 en total) para comparación visual. | `olla_punteada/olla_punteada_1.png` | Muestras de referencia cromática del prototipo MVP. |

---

## Los tres submódulos

1. **Submódulo 1 — Machine Learning (`S1`):** Entrena un modelo supervisado (`TfidfVectorizer` + `MultinomialNB`) con `datos/consultas.csv` para clasificar la intención de cada pregunta en tres categorías (`elaboracion_materiales`, `historia_significado`, `uso_cuidado`) y cruza la predicción con el catálogo `datos/piezas.csv`.
2. **Submódulo 2 — Procesamiento de Lenguaje Natural (`S2`):** Permite capturar consultas por voz (`st.audio_input` / `.wav` con `SpeechRecognition`) o texto escrito, normaliza la entrada, tokeniza el texto y detecta menciones o sinónimos de las piezas artesanales (`PIEZAS`).
3. **Submódulo 3 — Visión Artificial (`S3`):** Procesa fotografías subidas por el usuario (`Pillow` + `NumPy`), calcula su histograma de color RGB normalizado y obtiene la similitud coseno contra las imágenes de referencia en `datos/piezas_ejemplo/` para identificar la artesanía.

- **Métricas de desempeño reproducibles:** `scripts/validar_entrega.py` usa una partición estratificada 75/25 y `random_state=42`; alcanza **66.7% (16/24)** en las consultas reservadas. Los **10 de 10** casos funcionales de `datos/pruebas.csv` pasaron con Streamlit AppTest. Las **18 de 18** imágenes de referencia coinciden con la categoría de su propia carpeta en una prueba de humo local; esto valida la ruta con las referencias conocidas, no la generalización a fotografías nuevas.

Reproduce la partición, la comprobación de imágenes y la matriz de interfaz con:

```bash
python scripts/validar_entrega.py
```

El script comprueba los 10 casos con Streamlit AppTest y las 18 imágenes de referencia con la función visual del proyecto.

---

## Cómo se instala

Clona el repositorio, entra a la carpeta del proyecto e instala las dependencias oficiales:

```bash
git clone https://github.com/escobedoariana99-lgtm/CatrinaAriaDan.git
cd CatrinaAriaDan
pip install -r requirements.txt
```

---

## Cómo se ejecuta

Ejecuta la aplicación web en Streamlit desde la raíz del repositorio:

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`.

---

## Enlace de la app

- **URL publicada en Streamlit Community Cloud:** https://catrinaariadan-bjnwsgpxj3flqyrhc9jeca.streamlit.app/
- **Repositorio público en GitHub:** https://github.com/escobedoariana99-lgtm/CatrinaAriaDan (rama `main`, archivo `app.py`).
- **Plan B (evidencia offline):** La carpeta `datos/piezas_ejemplo/` y los archivos CSV permiten ejecutar la demostración completa de forma local sin depender de servicios externos.

---

## Pruebas

Resultados obtenidos al ejecutar la matriz `datos/pruebas.csv` (Etapa 5):

| # | Tipo | Caso (entrada) | Resultado esperado | Resultado obtenido | ¿Pasó? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Normal | `"Como se elabora esta catrina de barro y que materiales usan"` | Cat: `elaboracion_materiales` · Pieza: `catrina_tradicional` | Cat: `elaboracion_materiales` · Pieza: `catrina_tradicional` | ✅ Sí |
| 2 | Normal | `"Cual es la historia y significado cultural de la catrina garbancera"` | Cat: `historia_significado` · Pieza: `catrina_garbancera` | Cat: `historia_significado` · Pieza: `catrina_garbancera` | ✅ Sí |
| 3 | Normal | `"Como debo curar y lavar mi olla punteada antes de cocinar"` | Cat: `uso_cuidado` · Pieza: `olla_punteada` | Cat: `uso_cuidado` · Pieza: `olla_punteada` | ✅ Sí |
| 4 | Límite | `"punteado plato"` (dos palabras clave sin contexto) | Cat: `elaboracion_materiales` · Pieza: `plato_punteado` | Cat: `elaboracion_materiales` · Pieza: `plato_punteado` | ✅ Sí |
| 5 | Límite | `"jarro"` (una sola palabra) | Cat: `uso_cuidado` · Pieza: `jarro_capula` | Cat: `uso_cuidado` · Pieza: `jarro_capula` | ✅ Sí |
| 6 | Error | `""` (entrada vacía) | Aviso controlado (`st.error`) sin caída del sistema | Mensaje: *"Por favor escribe una pregunta válida"* | ✅ Sí |
| 7 | Error | `"1234567890 ???"` (caracteres sin sentido / sin pieza) | Clasificación por defecto + aviso de pieza no identificada | Aviso: *"No se mencionó una pieza específica..."* | ✅ Sí |
| 8 | Sorpresa | `"Quiero llevar una cazuela de recuerdo en avion como la cuido"` | Cat: `uso_cuidado` · Pieza: `cazuela_barro` | Cat: `uso_cuidado` · Pieza: `cazuela_barro` | ✅ Sí |
| 9 | Normal | `"Que materiales se usan para decorar el plato punteado de Capula"` | Cat: `elaboracion_materiales` · Pieza: `plato_punteado` | Cat: `elaboracion_materiales` · Pieza: `plato_punteado` | ✅ Sí |
| 10 | Normal | `"Como cuidar un jarro de Capula para servir atole"` | Cat: `uso_cuidado` · Pieza: `jarro_capula` | Cat: `uso_cuidado` · Pieza: `jarro_capula` | ✅ Sí |

---

## Limitaciones

1. **Visión artificial basada en color:** El módulo S3 compara histogramas RGB mediante similitud coseno; por ello, es sensible a cambios bruscos de iluminación o fondos muy cargados en fotografías reales.
2. **Transcripción de voz:** El reconocimiento de audio depende de conexión a internet (API gratuita de Google) y archivos claros en formato `.wav`.
3. **Siguiente paso (con dos semanas más):** Recopilar al menos 30 fotografías reales por artesanía en talleres de Capula con fondo neutro y entrenar un modelo de extracción de características visuales más robusto (como MobileNet o embeddings de imagen).

---

## Equipo

| Integrante | Rol y aportaciones principales |
| :--- | :--- |
| **1. Ariana** | Arquitectura e interfaz web en Streamlit (`app.py`), implementación del módulo de Visión Artificial (S3) y galería de referencia (`datos/piezas_ejemplo/`), diseño y ejecución de la tabla de pruebas (`datos/pruebas.csv`) y configuración para despliegue en GitHub / Streamlit Cloud. |
| **2. Daneli** | Documentación cultural de Capula, construcción y limpieza de `datos/consultas.csv` y `datos/piezas.csv`, entrenamiento y validación del modelo de Lenguaje Natural y Machine Learning (S1/S2), redacción de bitácora y documentación. |
