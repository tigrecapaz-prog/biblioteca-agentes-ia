"""OCR de PDFs sin capa de texto (escaneados o páginas web impresas) a Markdown simple.

Uso: python herramientas/ocr_directo.py <archivo.pdf> [<archivo2.pdf> ...]
Requiere: pip install pymupdf rapidocr onnxruntime
Renderiza cada página a 200 dpi, la pasa por RapidOCR y une las líneas en párrafos según la
distancia vertical. Deja el .md junto al PDF (lo pisa), con un marcador por página.
"""
import logging, re, sys
from pathlib import Path
import pymupdf
from rapidocr import RapidOCR

VIÑETA = re.compile(r"^[\u2022\u25cf\u25aa\u00b7\ufffd\u3002]\s*")


def parrafos(boxes, txts):
    items = sorted(((min(p[1] for p in b), max(p[1] for p in b), min(p[0] for p in b), t)
                    for b, t in zip(boxes, txts)), key=lambda x: (round(x[0] / 8), x[2]))
    salida, actual, previo = [], "", None
    for arriba, abajo, izq, txt in items:
        txt = txt.strip()
        if not txt:
            continue
        alto = abajo - arriba
        es_vineta = bool(VIÑETA.match(txt))
        txt = VIÑETA.sub("- ", txt) if es_vineta else txt
        nuevo = previo is None or es_vineta or (arriba - previo[1]) > 0.7 * alto or abs(izq - previo[2]) > 3 * alto
        if nuevo:
            if actual:
                salida.append(actual)
            actual = txt
        elif actual.endswith("-") and not actual.endswith(" -"):
            actual = actual[:-1] + txt
        else:
            actual += " " + txt
        previo = (arriba, abajo, izq)
    if actual:
        salida.append(actual)
    return salida


def convertir(pdf: Path, motor: RapidOCR):
    doc = pymupdf.open(str(pdf))
    partes = [f"<!-- Convertido desde: {pdf.name} ({doc.page_count} páginas, vía OCR) -->\n"]
    for n, pagina in enumerate(doc, 1):
        r = motor(pagina.get_pixmap(dpi=200).tobytes("png"))
        if r.txts is None:
            continue
        partes.append(f"\n<!-- Página {n} -->\n\n" + "\n\n".join(parrafos(r.boxes, r.txts)) + "\n")
    pdf.with_suffix(".md").write_text("".join(partes), encoding="utf-8")
    print("OK", pdf)


if __name__ == "__main__":
    logging.disable(logging.CRITICAL)
    motor = RapidOCR()
    for archivo in sys.argv[1:]:
        convertir(Path(archivo), motor)
