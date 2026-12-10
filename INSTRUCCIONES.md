# Instrucciones de Adaptación y Despliegue — Catrina IA

Este repositorio adapta la estructura del cascarón del Módulo II (Grupo 338) al proyecto **Catrina IA**:

1. **Identidad (`app.py`):** Se actualizó el título, descripción y créditos del equipo (**Daneli** y **Ariana**).
2. **Intenciones (`ACCION` en `app.py`):** Se definieron tres categorías de consulta (`elaboracion_materiales`, `historia_significado`, `uso_cuidado`) alineadas con `datos/consultas.csv`.
3. **Dataset de texto (`datos/consultas.csv`):** Contiene 96 consultas reales/realistas (32 por cada categoría), superando el mínimo de 30 ejemplos por clase exigido en la Etapa 2.
4. **Sincronización de piezas en 3 lugares:**
   - `datos/piezas.csv` (columna `pieza`)
   - Diccionario `PIEZAS` en `app.py`
   - Subcarpetas dentro de `datos/piezas_ejemplo/` con 3 imágenes cada una: `catrina_tradicional`, `catrina_garbancera`, `olla_punteada`, `cazuela_barro`, `plato_punteado`, `jarro_capula`.
5. **Pruebas (`datos/pruebas.csv`):** Incluye 10 casos documentados (normales, límite, error y sorpresa).
6. **Publicación en Streamlit Community Cloud:** Conectar este repositorio en `share.streamlit.io` apuntando a la rama `main` y archivo `app.py`.
