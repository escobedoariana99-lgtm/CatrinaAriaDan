# Bitácora de Desarrollo por Sesión — Catrina IA

## Sesión 1 — Jueves 3 de diciembre de 2026
- **Avanzamos:** Selección del proyecto **Catrina IA**, redacción de la frase de problema (Etapa 1), definición de alcance MVP y asignación de roles. Creación del repositorio privado en GitHub en rama `main` con acceso al docente.
- **Roles hoy:** Programa: Ariana | Registra: Daneli | Prueba: Daneli y Ariana
- **Se atascó:** Recortar el alcance para no intentar reconocer decenas de piezas distintas en 6 días; se definió trabajar con 6 piezas representativas de Capula.
- **Commit(s) del día:** `Inicializa estructura del repositorio y ficha de problema Catrina IA`
- **Siguiente paso:** Reunir y limpiar datos de consultas y catálogo de piezas en `datos/`.

## Sesión 2 — Viernes 4 de diciembre de 2026
- **Avanzamos:** Construcción de `datos/consultas.csv` (96 preguntas etiquetadas, 32 por categoría), `datos/piezas.csv` (6 artesanías documentadas) y generación de las 18 imágenes base en `datos/piezas_ejemplo/`. Implementación inicial de los modelos S1, S2 y S3.
- **Roles hoy:** Programa: Daneli | Registra: Ariana | Prueba: Ariana
- **Se atascó:** Unificar los nombres de piezas sin acentos ni espacios entre `piezas.csv`, `app.py` y las carpetas de `piezas_ejemplo/`.
- **Commit(s) del día:** `Agrega catalogo de piezas, dataset de consultas y muestras visuales`
- **Siguiente paso:** Conectar los tres submódulos en `app.py` con interfaz Streamlit.

## Sesión 3 — Sábado 5 y Domingo 6 de diciembre de 2026
- **Avanzamos:** Desarrollo completo de `app.py` integrando audio/texto (S2), clasificación TF-IDF + Naive Bayes (S1) y similitud de histogramas RGB (S3). Prueba en carpeta recién clonada.
- **Roles hoy:** Programa: Ariana y Daneli | Registra: Daneli | Prueba: Ariana
- **Se atascó:** Manejo de errores cuando el usuario envía texto vacío o no tiene micrófono; se agregaron validaciones `st.warning` y `st.error` para evitar cierres inesperados.
- **Commit(s) del día:** `Conecta pipeline S1, S2 y S3 en app.py con Streamlit`
- **Siguiente paso:** Ejecutar la tabla de pruebas de 8 casos y documentar resultados.

## Sesión 4 — Lunes 7 y Martes 8 de diciembre de 2026
- **Avanzamos:** Ejecución de los 8 casos de prueba (`datos/pruebas.csv`), redacción completa de `README.md`, `INSTRUCCIONES.md` y `datos/README_datos.md`. Congelamiento del código y preparación de demo de 5 minutos.
- **Roles hoy:** Programa: Daneli | Registra: Ariana | Prueba: Daneli y Ariana
- **Se atascó:** Ajustar la explicación de limitaciones del clasificador visual por color para la presentación en vivo.
- **Commit(s) del día:** `Completa tabla de pruebas, README final y documentacion de datos`
- **Siguiente paso:** Presentación en Expo IA 338 (9 al 11 de diciembre de 2026).
