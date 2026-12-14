"""Copia los .md de material-complementario a la estructura de la biblioteca y escribe catalogo.json.

Uso: python herramientas/armar_biblioteca.py <origen> <destino>
Sólo para la carga inicial; el material nuevo se agrega a mano (ver README).
"""
import json, re, shutil, sys, unicodedata
from pathlib import Path

CARPETAS = {
    "clase 1": "01", "clase 2": "02", "clase 3": "03", "clase 4": "04", "clase 5": "05",
    "clase 6": "06", "Clase 7": "07", "Clase 8": "08", "clase9": "09", "Clase10": "10",
    "clase11/clase11": "11", "clase 12": "12", "clase 14": "14",
}
R = "resumen de clases .md/"
# origen -> (destino, clase, tipo, tambien_en)
ESPECIALES = {
    R + "clase 1.md": ("clase-01/resumen.md", "01", "Resumen", []),
    R + "clase 2 resumen-documentos.md": ("clase-02/resumen.md", "02", "Resumen", []),
    R + "clase 3 resumen_documentos.md": ("clase-03/resumen.md", "03", "Resumen", []),
    R + "clase 4 resumen-documentos.md": ("clase-04/resumen.md", "04", "Resumen", []),
    R + "clases 5 y 6 resumen-infraestructura-vectorial.md": ("clase-05/resumen-clases-05-06.md", "05", "Resumen", ["06"]),
    R + "clases 7 y 8 resumen_conceptos_rag.md": ("clase-07/resumen-clases-07-08.md", "07", "Resumen", ["08"]),
    R + "clase 9 resumen-agentes-ia.md": ("clase-09/resumen.md", "09", "Resumen", []),
    R + "clase 10 resumen_documentos_agentes.md": ("clase-10/resumen.md", "10", "Resumen", []),
    R + "clase 11 supervision_ia.md": ("clase-11/resumen.md", "11", "Resumen", []),
    R + "clase 12 - resumen_marco_multiagente.md": ("clase-12/resumen.md", "12", "Resumen", []),
    R + "clase 14  resumen-arquitectura-y-protocolos-web.md": ("clase-14/resumen.md", "14", "Resumen", []),
    R + "clase15.md": ("clase-15/guia-clase-15.md", "15", "Guía de clase", []),
    R + "programa - Syllabus 2026 - Desarrollador de Agentes de IA.md": ("programa/syllabus-2026.md", "programa", "Programa", []),
    R + "TFI_AI_Agent_Developer_ITBA_Instrucciones_Entrega.md": ("programa/tfi-instrucciones-entrega.md", "programa", "Programa", []),
    R + "programa_pautas_tfi.md": ("programa/tfi-pautas.md", "programa", "Programa", []),
    "clase 1/Clase_01_Fundamentos_IA_Generativa_y_Tokenomics.md": ("clase-01/guia-clase-01.md", "01", "Guía de clase", []),
    "clase 5/clase05.md": ("clase-05/guia-clase-05.md", "05", "Guía de clase", []),
    "clase 6/clase06.md": ("clase-06/guia-clase-06.md", "06", "Guía de clase", []),
    "clase 5/[Herramientas y Librerías] LangChain.md": ("clase-05/herramientas-y-librerias-langchain.md", "05", "Herramientas y Librerías", ["07"]),
    "clase 5/[Herramientas y Librerías] LlamaIndex (RAG).md": ("clase-05/herramientas-y-librerias-llamaindex-rag.md", "05", "Herramientas y Librerías", ["07"]),
}
DESCARTES = {
    "clase 1/README.md": "página HTML de GitHub guardada; cubierta por head_view_distilbert.md",
    "clase 2/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1 (1).md": "copia duplicada",
    "clase 6/[Herramientas Production] Weaviate - Enterprise VectorDB (1).md": "copia duplicada",
    "Clase 7/90_LangChain_documentacion_extensa.md": "idéntico a clase-05 LangChain",
    "Clase 7/91_LlamaCloud_LlamaIndex_documentacion_extensa.md": "idéntico a clase-05 LlamaIndex",
    "programa - Syllabus 2026 - Desarrollador de Agentes de IA.md": "duplicado del de resúmenes",
    "TFI_AI_Agent_Developer_ITBA_Instrucciones_Entrega.md": "duplicado del de resúmenes",
}


def slug(nombre: str) -> str:
    stem = nombre[:-3] if nombre.lower().endswith(".md") else nombre
    s = unicodedata.normalize("NFKD", stem).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s + ".md"


def destinos_unicos(pares):
    vistos = {}
    for origen, destino in pares:
        if destino in vistos:
            raise ValueError(f"Colisión: {origen} y {vistos[destino]} -> {destino}")
        vistos[destino] = origen
    return vistos


def titulo_y_tipo(nombre: str):
    stem = nombre[:-3]
    m = re.match(r"\[([^\]]+)\]\s*(.*)", stem)
    return (m.group(2), m.group(1)) if m else (stem, "")


def planificar(origen: Path):
    entradas = []
    todos = sorted(p.relative_to(origen).as_posix() for p in origen.rglob("*.md") if p.is_file())
    for rel in todos:
        if rel in DESCARTES:
            continue
        nombre = rel.rsplit("/", 1)[-1]
        titulo, tipo = titulo_y_tipo(nombre)
        if rel in ESPECIALES:
            destino, clase, tipo, tambien = ESPECIALES[rel]
        else:
            carpeta = rel.rsplit("/", 1)[0] if "/" in rel else ""
            if carpeta not in CARPETAS:
                raise ValueError(f"Sin destino definido: {rel}")
            clase, tambien = CARPETAS[carpeta], []
            destino = f"clase-{clase}/{slug(nombre)}"
        entradas.append({"archivo": destino, "clase": clase, "tipo": tipo, "titulo": titulo,
                         "origen": rel, "descripcion": "", "temas": [], "tambien_en": tambien})
    destinos_unicos([(e["origen"], e["archivo"]) for e in entradas])
    cubiertos = {e["origen"] for e in entradas} | set(DESCARTES)
    faltan = set(todos) - cubiertos
    if faltan:
        raise ValueError(f"Sin cubrir: {sorted(faltan)}")
    return entradas


def main(origen: str, destino: str):
    origen, destino = Path(origen), Path(destino)
    entradas = planificar(origen)
    for e in entradas:
        d = destino / e["archivo"]
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(origen / e["origen"], d)
    (destino / "catalogo.json").write_text(json.dumps(entradas, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(entradas)} documentos copiados, {len(DESCARTES)} descartados")


if __name__ == "__main__":
    main(*sys.argv[1:3])
