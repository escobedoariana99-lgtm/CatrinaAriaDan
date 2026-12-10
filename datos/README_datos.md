# Documentación de la Carpeta `datos/` — Catrina IA

| Archivo / Carpeta | Descripción | Columnas / Contenido | Origen de los datos |
| :--- | :--- | :--- | :--- |
| `consultas.csv` | Preguntas frecuentes de visitantes etiquetadas por intención para entrenar el modelo S1/S2 (96 registros). | `consulta` (texto en minúsculas sin signos), `categoria` (`elaboracion_materiales`, `historia_significado`, `uso_cuidado`). | Registros realistas redactados por el equipo a partir de preguntas habituales en talleres de Capula. |
| `piezas.csv` | Catálogo digital de 6 artesanías emblemáticas de Capula, Michoacán. | `pieza`, `nombre_mostrar`, `descripcion`, `materiales_tecnica`, `significado_cultural`, `cuidado_uso`. | Investigación documental y observación directa en talleres artesanales de la comunidad de Capula. |
| `pruebas.csv` | Matriz de 10 casos de evaluación (Normal, Límite, Error, Sorpresa) para validar el sistema. | `id`, `tipo`, `prueba`, `categoria_esperada`, `pieza_esperada`. | Diseñados por el equipo (Ariana y Daneli) siguiendo la Etapa 5 de la guía. |
| `piezas_ejemplo/` | 6 subcarpetas (una por cada pieza del catálogo) con 3 imágenes de referencia cada una (18 imágenes `.png`). | Carpetas: `catrina_tradicional`, `catrina_garbancera`, `olla_punteada`, `cazuela_barro`, `plato_punteado`, `jarro_capula`. | Imágenes de referencia cromática generadas para el prototipo MVP; listas para sustituirse o ampliarse con fotografías reales. |
