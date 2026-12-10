# Guía breve de revisión — Catrina IA

1. Instala las dependencias: `pip install -r requirements.txt`.
2. Inicia la aplicación: `streamlit run app.py`.
3. Comprueba la entrada de texto con una consulta como «¿Cuál es la historia y el significado de la catrina garbancera?».
4. Comprueba la imagen subiendo una referencia de `datos/piezas_ejemplo/`.
5. Prueba voz desde el micrófono o con un WAV claro; la transcripción necesita conexión a internet. Si falla, usa texto.
6. Ejecuta las comprobaciones reproducibles: `python scripts/validar_entrega.py`.
7. Revisa los diez casos de interfaz en `datos/pruebas.csv` (resultados en README.md).
8. Repite el guion de cinco minutos dos veces con el equipo. Anota fecha, quién expuso y cualquier ajuste en la bitácora; este paso requiere que participen las integrantes.

## Publicación

- Aplicación: https://catrinaariadan-bjnwsgpxj3flqyrhc9jeca.streamlit.app/
- Repositorio público: https://github.com/escobedoariana99-lgtm/CatrinaAriaDan (rama `main`, archivo `app.py`).

## Privacidad

No guardes contraseñas, tokens ni claves de servicio en el repositorio. La configuración sensible va en `.streamlit/secrets.toml`, que está excluido por `.gitignore`.
