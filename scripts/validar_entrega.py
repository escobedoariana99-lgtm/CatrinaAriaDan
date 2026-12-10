"""Validaciones reproducibles del conjunto Catrina IA."""
from pathlib import Path
import sys
import logging
import os

import pandas as pd
from PIL import Image
from streamlit.testing.v1 import AppTest
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datos"
os.chdir(ROOT)
logging.disable(logging.WARNING)

consultas = pd.read_csv(DATA / "consultas.csv")
piezas = pd.read_csv(DATA / "piezas.csv")
pruebas = pd.read_csv(DATA / "pruebas.csv")
assert len(consultas) == 96 and consultas["consulta"].notna().all()
assert consultas["categoria"].value_counts().to_dict() == {
    "elaboracion_materiales": 32,
    "historia_significado": 32,
    "uso_cuidado": 32,
}
assert len(piezas) == 6 and piezas["pieza"].is_unique
assert len(pruebas) == 10 and pruebas["id"].is_unique

train, test = train_test_split(
    consultas,
    test_size=0.25,
    random_state=42,
    stratify=consultas["categoria"],
)
model = make_pipeline(TfidfVectorizer(), MultinomialNB())
model.fit(train["consulta"], train["categoria"])
accuracy = model.score(test["consulta"], test["categoria"])

# Smoke test de las referencias: cada imagen debe coincidir con su carpeta.
sys.path.insert(0, str(ROOT))
from vision import clasificar_imagen_artesania

image_results = []
for piece_dir in sorted((DATA / "piezas_ejemplo").iterdir()):
    if not piece_dir.is_dir():
        continue
    images = sorted(p for p in piece_dir.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg"})
    assert len(images) >= 3, f"{piece_dir.name}: faltan imágenes de referencia"
    for path in images:
        with Image.open(path) as image:
            predicted, _ = clasificar_imagen_artesania(image.copy(), str(DATA / "piezas_ejemplo"))
        image_results.append((path, piece_dir.name, predicted))

errors = [(p.name, expected, got) for p, expected, got in image_results if expected != got]
catalog_names = piezas.set_index("pieza")["nombre_mostrar"].to_dict()
functional_errors = []
for row in pruebas.fillna("").to_dict("records"):
    app_test = AppTest.from_file(str(ROOT / "app.py")).run()
    app_test.text_area[0].input(str(row["prueba"]))
    app_test.button[0].click().run()
    output = " ".join(
        str(item.value)
        for section in (app_test.success, app_test.warning, app_test.error, app_test.subheader)
        for item in section
    )
    expected_category = str(row["categoria_esperada"])
    expected_piece = str(row["pieza_esperada"])
    passed = not app_test.exception
    if expected_category == "error_entrada_vacia":
        passed = passed and "pregunta válida" in output
    else:
        passed = passed and expected_category in output
    if expected_piece not in {"", "ninguna"}:
        passed = passed and catalog_names[expected_piece] in output
    if not passed:
        functional_errors.append(int(row["id"]))
print(f"Dataset: 96 consultas (32 por categoría), {len(piezas)} piezas, {len(pruebas)} casos.")
print(f"Exactitud de texto (75/25 estratificado, random_state=42): {accuracy:.1%} ({int(accuracy * len(test))}/{len(test)}).")
print(f"Referencias visuales coincidentes con su carpeta: {len(image_results) - len(errors)}/{len(image_results)}.")
print(f"Pruebas funcionales Streamlit AppTest: {len(pruebas) - len(functional_errors)}/{len(pruebas)}.")
if errors:
    for name, expected, got in errors:
        print(f"ERROR {name}: esperado {expected}, obtenido {got}")
if functional_errors:
    print(f"Fallaron los casos funcionales: {functional_errors}")
if errors or functional_errors:
    raise SystemExit(1)
