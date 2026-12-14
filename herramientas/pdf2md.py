"""Convierte a Markdown todos los PDF de una carpeta (recursivo); deja el .md junto a cada PDF.

Uso: python herramientas/pdf2md.py <carpeta> [--forzar]
Requiere: pip install pymupdf4llm
No pisa .md existentes salvo con --forzar. Avisa los PDFs con poco texto (probablemente
escaneados o páginas web impresas): para esos usar herramientas/ocr_directo.py.
"""
import sys
from pathlib import Path
import pymupdf, pymupdf4llm

# La detección de tachado da falsos positivos en páginas web impresas (palabras cortadas con ~~).
pymupdf.mupdf.FZ_STEXT_STRIKEOUT = 0


def convertir(carpeta: Path, forzar: bool = False):
    poco_texto = []
    for pdf in sorted(carpeta.rglob("*.pdf")):
        md_path = pdf.with_suffix(".md")
        if md_path.exists() and not forzar:
            print("ya existe, omito:", md_path)
            continue
        md = pymupdf4llm.to_markdown(str(pdf), show_progress=False)
        with pymupdf.open(str(pdf)) as d:
            paginas = d.page_count
        md_path.write_text(f"<!-- Convertido desde: {pdf.name} ({paginas} páginas) -->\n\n" + md, encoding="utf-8")
        print("OK", pdf)
        if len(md.strip()) < 40 * paginas:
            poco_texto.append(pdf)
    for pdf in poco_texto:
        print("POCO TEXTO (usar ocr_directo.py):", pdf)


if __name__ == "__main__":
    convertir(Path(sys.argv[1]), "--forzar" in sys.argv)
