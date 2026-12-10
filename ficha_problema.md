# Ficha de Problema — Etapa 1

- **Equipo:** Catrina IA — Grupo 338
- **Integrantes y roles:**
  1. **Ariana** — Desarrollo de Aplicación Streamlit, Visión Artificial (S3) y Pruebas de Calidad
  2. **Daneli** — Líder de Datos, Catalogación Cultural y Procesamiento de Lenguaje Natural (S1/S2)
- **Proyecto elegido:** Catrina IA
- **Problema (la frase completa):**
  > "Nuestro sistema ayuda a **los visitantes, turistas y estudiantes que visitan Capula** a **identificar artesanías tradicionales y conocer su elaboración, materiales y significado cultural**, a partir de **fotografías de las piezas, preguntas en lenguaje natural (texto o voz) y un catálogo digital documentado**, entregando **una ficha interactiva con la identificación de la pieza y una explicación personalizada**, porque hoy esa tarea se hace **únicamente preguntando de forma presencial cuando los talleres están abiertos o leyendo etiquetas breves sin contexto ni interacción**."
- **¿Dónde lo observamos?:** En los talleres artesanales, tiendas y plazas de la comunidad de Capula, Michoacán (localidad del CECyTEM Plantel 33).
- **Usuario real:** Visitantes de la Feria de la Catrina, turistas culturales y público general interesado en adquirir o conocer las artesanías de Capula.
- **Sí o sí (MVP):**
  1. Entrada de consulta en texto o voz (S2) que clasifica la intención de la pregunta y muestra información del catálogo (S1).
  2. Carga de fotografía de una artesanía (S3) que identifica la pieza comparando sus características visuales con imágenes de referencia.
  3. Interfaz web funcional en Streamlit (`app.py`) ejecutándose desde repositorio limpio.
- **Si sobra tiempo:**
  1. Agregar audio-guías pregrabadas o síntesis de voz para las respuestas.
  2. Ampliar el catálogo a 12+ estilos de catrinas y piezas de alfarería punteada con fotografías de talleres locales.
- **Función S1 (Machine Learning):** Clasifica consultas de los usuarios en categorías de intención (`elaboracion_materiales`, `historia_significado`, `uso_cuidado`) mediante vectorización TF-IDF y un modelo Multinomial Naive Bayes entrenado con 96 ejemplos etiquetados, cruzando el resultado con el catálogo estructurado `piezas.csv`.
- **Función S2 (Lenguaje Natural):** Transcribe preguntas habladas a texto con reconocimiento de voz y procesa consultas escritas en lenguaje cotidiano (normalización a minúsculas, tokenización TF-IDF y detección de palabras clave/sinónimos de artesanías).
- **Función S3 (Visión Artificial):** Analiza fotografías subidas por el usuario extrayendo su histograma de color RGB normalizado y calculando la similitud coseno contra las imágenes de referencia almacenadas en `datos/piezas_ejemplo/`.
