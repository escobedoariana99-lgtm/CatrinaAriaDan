"""Funciones aisladas de visión artificial para Catrina IA."""
import os

import numpy as np
from PIL import Image


def extraer_histograma(imagen: Image.Image) -> np.ndarray:
    """Devuelve el histograma RGB normalizado de la imagen."""
    img_rgb = imagen.convert("RGB").resize((128, 128))
    hist = np.asarray(img_rgb.histogram(), dtype=np.float32)
    norma = np.linalg.norm(hist)
    return hist / norma if norma > 0 else hist


def clasificar_imagen_artesania(
    imagen_subida: Image.Image,
    carpeta_base: str = "datos/piezas_ejemplo",
    piezas: list[str] | None = None,
) -> tuple[str | None, float]:
    """Compara una imagen contra las referencias y devuelve la más similar."""
    if not os.path.exists(carpeta_base):
        return None, 0.0
    hist_consulta = extraer_histograma(imagen_subida)
    candidatos = piezas or sorted(
        nombre for nombre in os.listdir(carpeta_base)
        if os.path.isdir(os.path.join(carpeta_base, nombre))
    )
    mejor_pieza = None
    mejor_similitud = -1.0
    for pieza in candidatos:
        ruta_pieza = os.path.join(carpeta_base, pieza)
        if not os.path.isdir(ruta_pieza):
            continue
        archivos = [
            f for f in os.listdir(ruta_pieza)
            if f.lower().endswith((".png", ".jpg", ".jpeg"))
        ]
        for archivo in archivos:
            try:
                with Image.open(os.path.join(ruta_pieza, archivo)) as referencia:
                    hist_ref = extraer_histograma(referencia)
                similitud = float(np.dot(hist_consulta, hist_ref))
                if similitud > mejor_similitud:
                    mejor_similitud = similitud
                    mejor_pieza = pieza
            except (OSError, ValueError):
                continue
    return mejor_pieza, mejor_similitud
