import re
from pathlib import Path
import pandas as pd

raiz = Path("data/ds000108")

# Sesiones con imagen, leídas del listado de AWS
patron_img = re.compile(r"(sub-\d+)_task-Emotionregulation_run-(\d+)_bold\.nii\.gz")
imagenes = set()
for linea in Path("listado_s3.txt").read_text(encoding="utf-8-sig").splitlines():
    m = patron_img.search(linea)
    if m:
        imagenes.add((m.group(1), int(m.group(2))))

# Sesiones con tabla de eventos, leídas de tu carpeta
patron_ev = re.compile(r"(sub-\d+)_task-Emotionregulation_run-(\d+)_events\.tsv")
eventos = set()
for archivo in raiz.rglob("*events.tsv"):
    m = patron_ev.search(archivo.name)
    if m:
        eventos.add((m.group(1), int(m.group(2))))

print("Imágenes:", len(imagenes))
print("Eventos:", len(eventos))
print("Pares completos:", len(imagenes & eventos))
print()
print("Eventos sin imagen:", sorted(eventos - imagenes))
print("Imágenes sin eventos:", sorted(imagenes - eventos))

# Tabla de sesiones utilizables por persona
completos = sorted(imagenes & eventos)
tabla = (pd.DataFrame(completos, columns=["participante", "sesion"])
         .groupby("participante").size().rename("sesiones").reset_index())
print()
print(tabla["sesiones"].value_counts())
tabla.to_csv("sesiones_por_persona.csv", index=False)