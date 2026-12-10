from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/pdf/Entrega_Proyecto_Integrador_Catrina_IA.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
pdfmetrics.registerFont(TTFont('Arial', 'C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('ArialB', 'C:/Windows/Fonts/arialbd.ttf'))
mag, ink, muted, rose = HexColor('#7D244A'), HexColor('#26202B'), HexColor('#625B63'), HexColor('#F7EAF0')
st = getSampleStyleSheet()
st.add(ParagraphStyle(name='TitleX', fontName='ArialB', fontSize=30, leading=35, textColor=mag, alignment=TA_CENTER, spaceAfter=8))
st.add(ParagraphStyle(name='SubX', fontName='Arial', fontSize=12, leading=17, textColor=muted, alignment=TA_CENTER, spaceAfter=6))
st.add(ParagraphStyle(name='HeadX', fontName='ArialB', fontSize=17, leading=21, textColor=mag, spaceAfter=8))
st.add(ParagraphStyle(name='H2X', fontName='ArialB', fontSize=10.5, leading=14, textColor=ink, spaceBefore=5, spaceAfter=3))
st.add(ParagraphStyle(name='BodyX', fontName='Arial', fontSize=9, leading=13, textColor=ink, spaceAfter=4))
st.add(ParagraphStyle(name='SmallX', fontName='Arial', fontSize=7.7, leading=9.5, textColor=ink))
st.add(ParagraphStyle(name='TinyX', fontName='Arial', fontSize=6.8, leading=8, textColor=ink))
st.add(ParagraphStyle(name='CenterX', fontName='Arial', fontSize=9, leading=12, alignment=TA_CENTER, textColor=ink))
P=lambda text, style='BodyX': Paragraph(text, st[style])
GITHUB='https://github.com/escobedoariana99-lgtm/CatrinaAriaDan'
APP='https://catrinaariadan-bjnwsgpxj3flqyrhc9jeca.streamlit.app/'
def link(url): return f'<link href="{url}" color="#7D244A"><u>{url}</u></link>'
def grid(rows, widths, font='SmallX', header=True):
    t=Table([[P(str(v),font) for v in row] for row in rows], colWidths=widths, repeatRows=1 if header else 0)
    commands=[('GRID',(0,0),(-1,-1),.35,HexColor('#D9CCD2')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]
    if header: commands += [('BACKGROUND',(0,0),(-1,0),mag),('TEXTCOLOR',(0,0),(-1,0),colors.white),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,rose])]
    else: commands += [('ROWBACKGROUNDS',(0,0),(-1,-1),[colors.white,rose])]
    t.setStyle(TableStyle(commands)); return t
def page(canvas, doc):
    canvas.saveState(); w,h=A4
    if doc.page>1:
        canvas.setStrokeColor(HexColor('#EADDE3')); canvas.line(18*mm,h-15*mm,w-18*mm,h-15*mm)
        canvas.setFont('Arial',8); canvas.setFillColor(muted); canvas.drawString(18*mm,h-11*mm,'CATRINA IA  ·  PROYECTO INTEGRADOR  ·  GRUPO 338')
        canvas.line(18*mm,14*mm,w-18*mm,14*mm); canvas.drawString(18*mm,9*mm,'CECyTEM Plantel 33 Capula'); canvas.drawRightString(w-18*mm,9*mm,str(doc.page))
    canvas.restoreState()
doc=SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=21*mm, bottomMargin=20*mm, title='Entrega Proyecto Integrador - Catrina IA', author='Ariana y Daneli')
s=[]
# Cover
s += [Spacer(1,20*mm),P('ENTREGA FINAL','SubX'),P('Catrina IA','TitleX'),P('Las artesanías de Capula cobran vida','SubX'),Spacer(1,7*mm)]
t=Table([[P('<b>Proyecto Integrador</b><br/>Módulo II: Soluciona problemas con herramientas de inteligencia artificial','CenterX')]],colWidths=[160*mm],rowHeights=[24*mm]); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),rose),('BOX',(0,0),(-1,-1),.8,mag),('VALIGN',(0,0),(-1,-1),'MIDDLE')])); s += [t,Spacer(1,10*mm),P('CECyTEM Plantel 33 Capula · Grupo 338 · Tercer semestre','CenterX'),P('Docente: Ing. Aldo Nicolás García Benítez','CenterX'),Spacer(1,8*mm)]
t=Table([[P('<b>1. Ariana</b><br/>Aplicación Streamlit, visión artificial S3 y pruebas','CenterX'),P('<b>2. Daneli</b><br/>Datos, documentación cultural y módulos S1/S2','CenterX')]],colWidths=[79*mm,79*mm]); t.setStyle(TableStyle([('BOX',(0,0),(-1,-1),.6,HexColor('#B38B42')),('INNERGRID',(0,0),(-1,-1),.4,HexColor('#EADDE3')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),9)])); s += [t,Spacer(1,12*mm),P('<b>Aplicación publicada</b><br/>'+link(APP),'CenterX'),Spacer(1,4*mm),P('<b>Repositorio público</b><br/>'+link(GITHUB),'CenterX'),Spacer(1,8*mm),P('Diciembre de 2026','CenterX'),PageBreak()]
# Scope/data
s += [P('1. Problema, propósito y alcance','HeadX'),P('<b>Problema:</b> visitantes, turistas y estudiantes que recorren Capula tienen pocas oportunidades de conocer la elaboración, los materiales y el significado de las artesanías cuando los talleres están cerrados o las etiquetas ofrecen poco contexto.'),P('<b>Propósito:</b> difundir las tradiciones, el patrimonio artesanal y la identidad cultural de Capula, Michoacán mediante una herramienta interactiva de inteligencia artificial.'),P('<b>Usuarios y lugar:</b> visitantes de talleres, turistas de la Feria Nacional de la Catrina y público interesado en piezas locales. El problema se observa en talleres, tiendas y plazas de Capula.'),P('<b>MVP:</b> aplicación web Streamlit que responde preguntas por texto o voz, relaciona la intención con un catálogo cultural y permite subir una fotografía para sugerir una pieza.'),P('Datos del proyecto','H2X')]
s.append(grid([['Recurso','Contenido verificado'],['Consultas','96 ejemplos etiquetados; 32 por cada una de las 3 categorías.'],['Catálogo','6 artesanías documentadas en piezas.csv.'],['Referencias visuales','6 carpetas con 3 PNG por pieza; 18 imágenes en total.'],['Matriz funcional','10 casos: normales, límite, error y sorpresa.']], [47*mm,111*mm]))
s += [Spacer(1,4*mm),P('Estructura: app.py, requirements.txt, README.md y carpeta datos/ en la raíz. Instalación: pip install -r requirements.txt. Ejecución: streamlit run app.py.'),PageBreak()]
# Modules/testing
s += [P('2. Implementación y validación','HeadX'),P('<b>S1 · Aprendizaje automático.</b> TfidfVectorizer transforma texto y MultinomialNB clasifica intención en elaboración/materiales, historia/significado o uso/cuidado; luego se consulta el catálogo.'),P('<b>S2 · Lenguaje natural y voz.</b> Acepta texto o audio, normaliza la pregunta y detecta nombres y sinónimos. SpeechRecognition requiere conexión a internet y audio claro.'),P('<b>S3 · Visión artificial.</b> Pillow y NumPy calculan histogramas RGB normalizados y similitud coseno con las imágenes de referencia.'),P('<b>Desempeño de texto reproducible:</b> partición estratificada 75/25, random_state=42: 66.7% (16/24). scripts/validar_entrega.py reproduce esta partición, la prueba visual y la matriz AppTest.'),P('<b>Prueba visual de humo:</b> 18/18 imágenes de referencia se identificaron como la pieza de su propia carpeta. Comprueba el flujo con referencias conocidas; no mide generalización a fotos nuevas.'),P('Matriz funcional ejecutada con Streamlit AppTest','H2X')]
rows=[['#','Tipo / entrada breve','Resultado esperado y obtenido'],['1','Normal · catrina y materiales','elaboracion_materiales · catrina_tradicional'],['2','Normal · historia garbancera','historia_significado · catrina_garbancera'],['3','Normal · cuidado de olla','uso_cuidado · olla_punteada'],['4','Límite · “punteado plato”','elaboracion_materiales · plato_punteado'],['5','Límite · “jarro”','uso_cuidado · jarro_capula'],['6','Error · consulta vacía','aviso controlado; aplicación sigue activa'],['7','Error · números y signos','aviso de pieza no identificada'],['8','Sorpresa · transportar cazuela','uso_cuidado · cazuela_barro'],['9','Normal · materiales plato','elaboracion_materiales · plato_punteado'],['10','Normal · cuidado de jarro','uso_cuidado · jarro_capula']]
s.append(grid(rows,[9*mm,65*mm,84*mm],font='TinyX'))
s += [Spacer(1,3*mm),P('<b>Resultado:</b> 10/10 aprobados. Para entradas 6 y 7 se verifica manejo controlado; los otros casos coinciden con la intención y pieza esperadas.'),PageBreak()]
# Demo
s += [P('3. Ejecución, publicación y demostración','HeadX'),P('Streamlit Community Cloud: '+link(APP)),P('Repositorio público (rama main): '+link(GITHUB)),P('Archivo de inicio: app.py. Plan B: clonar el repo, instalar requirements.txt y mostrar la app localmente.'),P('Guion sugerido para 5 minutos','H2X')]
for a,b in [('0:00–0:40','Ariana presenta el problema, propósito y público de Capula.'),('0:40–1:40','Daneli muestra las seis piezas y los 96 ejemplos de consulta.'),('1:40–3:00','Demostración de texto y clasificación; probar voz si hay conexión.'),('3:00–4:10','Ariana sube una referencia visual y explica el histograma RGB.'),('4:10–5:00','Ambas resumen los resultados, limitaciones y trabajo futuro.')]: s.append(P(f'<b>{a}</b> — {b}'))
s += [P('<b>Limitaciones:</b> el método visual compara color, así que iluminación y fondos complejos pueden afectar fotos nuevas. La transcripción de voz necesita internet y WAV claro. Trabajo futuro: reunir al menos 30 fotos reales por artesanía y evaluar características visuales más robustas.'),P('<b>Ensayo requerido:</b> la guía pide practicar la exposición dos veces. El guion y el plan B están preparados; las integrantes deben realizar y registrar ambos ensayos. No se marca como realizado sin confirmación del equipo.'),P('Registro de ensayo del equipo','H2X')]
s.append(grid([['Ensayo','Fecha / hora','Participantes','Ajustes pendientes'],['1','________________','________________','________________'],['2','________________','________________','________________']],[20*mm,39*mm,45*mm,54*mm],header=True))
s += [Spacer(1,4*mm),P('No incluyan contraseñas, tokens ni claves en GitHub. `.streamlit/secrets.toml` está ignorado por Git.'),PageBreak()]
# Checklist and log
s += [P('4. Revisión final de requisitos y bitácora','HeadX')]
checks=[['Requisito','Estado / evidencia'],['Problema, propósito, usuario real y alcance MVP','Incluido en esta entrega.'],['96 consultas y 6 piezas','32 consultas por clase; catálogo de seis piezas.'],['Submódulos S1, S2 y S3','Descripción técnica incluida.'],['Aplicación publicada y repositorio accesible','Ligas verificadas en portada y arriba.'],['10 pruebas funcionales','10/10 pasan con Streamlit AppTest; en README.'],['Imágenes de referencia','18 PNG; prueba de humo 18/18.'],['Guion de demo y respaldo local','Incluidos; falta el ensayo real del equipo.'],['Dos ensayos de exposición','Pendiente de registrar por las integrantes.'],['Revisión de secretos','No se añadieron credenciales; archivo secrets ignorado.']]
s.append(grid(checks,[72*mm,86*mm]))
s += [P('Bitácora resumida','H2X')]
s.append(grid([['Sesión','Avance'],['3 dic 2026','Definición del problema, alcance y roles.'],['4 dic 2026','96 consultas, catálogo de 6 piezas, 18 referencias e inicio S1–S3.'],['5–6 dic 2026','Integración de módulos y validación de entradas erróneas.'],['7–8 dic 2026','Matriz ampliada a 10 casos, documentación y guion de demo.']],[30*mm,128*mm]))
s += [Spacer(1,5*mm),P('<b>Conclusión:</b> el proyecto y sus resultados técnicos están documentados y reproducibles. Antes de entregar, Ariana y Daneli deben llenar el registro de los dos ensayos de exposición.'),P('Integrantes: 1. Ariana  ·  2. Daneli','CenterX')]
doc.build(s,onFirstPage=page,onLaterPages=page)
print(OUT)
