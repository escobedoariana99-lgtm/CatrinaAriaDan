# Guía de ejecución y entrega — Catrina IA

## Requisitos del proyecto

- `app.py`, `requirements.txt`, `README.md` y `datos/` están en la raíz.
- `datos/consultas.csv` contiene 96 ejemplos: 32 por cada intención.
- `datos/piezas.csv` contiene 6 piezas sincronizadas con `PIEZAS` en `app.py` y las carpetas visuales.
- `datos/piezas_ejemplo/` contiene 3 imágenes PNG por pieza (18 en total).
- `datos/pruebas.csv` contiene 10 casos y sus resultados están en el README.
- `scripts/validar_entrega.py` permite reproducir la partición del modelo y comprobar las referencias visuales.

## Instalación y ejecución local

```bash
git clone https://github.com/escobedoariana99-lgtm/CatrinaAriaDan.git
cd CatrinaAriaDan
pip install -r requirements.txt
streamlit run app.py
```

Abre `http://localhost:8501`. Revisa una pregunta escrita, una imagen de referencia y (si hay conexión y audio claro) una consulta por voz. Ejecuta `python scripts/validar_entrega.py` para reproducir validaciones del conjunto.

## Publicación

- Aplicación de Streamlit Community Cloud: https://catrinaariadan-bjnwsgpxj3flqyrhc9jeca.streamlit.app/
- Repositorio público, rama `main`: https://github.com/escobedoariana99-lgtm/CatrinaAriaDan
- Archivo de inicio en Cloud: `app.py`.

## Demo y lista final del equipo

El README contiene el guion de 5 minutos y el plan B local. El equipo debe ensayar el guion dos veces, probar previamente la red y tener abierta una imagen PNG local. Anoten fechas y cualquier cambio en `bitacora.md` después de realizar los ensayos.

No suban contraseñas, tokens ni claves. `.streamlit/secrets.toml` está excluido por `.gitignore`.
