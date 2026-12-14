"""Genera README.md, temas.md y clase-NN/README.md a partir de catalogo.json.

Uso: python herramientas/generar_indices.py   (desde la raíz del repo)
"""
import json, re, sys
from pathlib import Path

CLASES = {
    "01": "Fundamentos de IA generativa y tokenomics",
    "02": "Prompt engineering avanzado y seguridad",
    "03": "Python aplicado a LLMs y APIs",
    "04": "Modelos locales (Ollama) y ecosistema open source",
    "05": "Ingeniería de embeddings y chunking",
    "06": "Retrieval lab: medir, diagnosticar y mejorar",
    "07": "RAG I: arquitectura y construcción",
    "08": "RAG II: técnicas avanzadas",
    "09": "Agentes y herramientas (tools)",
    "10": "Memoria, contexto y skills",
    "11": "Supervisión humana, estados y resiliencia",
    "12": "Sistemas multiagente",
    "13": "Laboratorio integrador (sin material en este repo)",
    "14": "Arquitectura, APIs y despliegue",
    "15": "Calidad, observabilidad y gobierno",
    "16": "Cierre (sin material en este repo)",
}
TEMAS = {
    "fundamentos-llm": "Fundamentos de LLMs y Transformers",
    "prompting-razonamiento": "Prompting y razonamiento",
    "seguridad-guardrails": "Seguridad y guardrails",
    "python-apis-entorno": "Python, SDKs y entorno de desarrollo",
    "modelos-locales": "Modelos locales y open source",
    "embeddings-vectorstores": "Embeddings y vector stores",
    "rag-basico": "RAG: arquitectura y construcción",
    "rag-avanzado-evaluacion": "RAG avanzado, re-ranking y evaluación",
    "agentes-tools": "Agentes y tools",
    "memoria-contexto": "Memoria y manejo de contexto",
    "orquestacion-hitl": "Orquestación, estados y human-in-the-loop",
    "multiagente": "Sistemas multiagente",
    "despliegue-apis": "Despliegue, APIs y operación",
}
ORDEN_TIPO = {"Resumen": 0, "Guía de clase": 1}
REPO = "tigrecapaz-prog/biblioteca-agentes-ia"


def _titulo(e):
    if e["tipo"] == "Resumen":
        nums = re.findall(r"\d+", e["archivo"].split("/")[-1])
        return "Resumen de la clase" if len(nums) < 2 else f"Resumen de las clases {int(nums[0])} y {int(nums[1])}"
    if e["tipo"] == "Guía de clase" and e["archivo"].split("/")[-1].startswith("guia-clase"):
        return f"Guía de la clase {e['clase']}"
    return e["titulo"].replace("_", " ")


def _celda(texto):
    return texto.replace("|", "\\|")


def _readme_clase(clase, entradas):
    carpeta = f"clase-{clase}"
    lineas = [f"# Clase {int(clase)} — {CLASES[clase]}", "", "[← Índice general](../README.md)", ""]
    if not entradas:
        return "\n".join(lineas + ["Sin material en este repositorio.", ""])
    resumenes = [e for e in entradas if e["tipo"] == "Resumen"]
    for e in resumenes:
        lineas.append(f"**Empezá por:** [{_titulo(e)}]({_link(e, carpeta)}) — {e['descripcion']}")
        lineas.append("")
    lineas += ["| Documento | Tipo | Descripción |", "|---|---|---|"]
    for e in sorted(entradas, key=lambda e: (ORDEN_TIPO.get(e["tipo"], 2), e["archivo"])):
        lineas.append(f"| [{_celda(_titulo(e))}]({_link(e, carpeta)}) | {e['tipo']} | {_celda(e['descripcion'])} |")
    return "\n".join(lineas + [""])


def _link(e, desde):
    carpeta, nombre = e["archivo"].split("/")
    return nombre if carpeta == desde else f"../{e['archivo']}"


def _temas(cat):
    lineas = ["# Índice por tema", "", "[← Índice general](README.md)", ""]
    for clave, nombre in TEMAS.items():
        lineas += [f'<a id="{clave}"></a>', f"## {nombre}", ""]
        for e in sorted((e for e in cat if clave in e["temas"]), key=lambda e: (e["clase"], ORDEN_TIPO.get(e["tipo"], 2), e["archivo"])):
            lineas.append(f"- [{_titulo(e)}]({e['archivo']}) — clase {e['clase']} · {e['tipo']}")
        lineas.append("")
    return "\n".join(lineas)


def _readme_raiz(cat):
    cuenta = {c: sum(1 for e in cat if e["clase"] == c) for c in CLASES}
    lineas = [
        "# Biblioteca — Certificación Desarrollador de Agentes de IA (ITBA 2026)", "",
        "Base documental personal en Markdown: papers, documentación, guías y resúmenes de cada clase.",
        "Se usa como referencia y contexto para otros proyectos. **Repositorio privado: no difundir.**", "",
        "- Para asistentes de IA: ver [CLAUDE.md](CLAUDE.md).",
        "- [Índice por tema](temas.md) · [Programa y TFI](#programa)", "",
        "## Índice por clase", "",
        "| Clase | Tema | Documentos |", "|---|---|---|",
    ]
    for c, nombre in CLASES.items():
        carpeta = f"clase-{c}"
        celda = f"[Clase {int(c)}]({carpeta}/README.md)" if cuenta[c] or any(c in e["tambien_en"] for e in cat) else f"Clase {int(c)}"
        lineas.append(f"| {celda} | {nombre} | {cuenta[c]} |")
    lineas += ["", "## Índice por tema", ""]
    for clave, nombre in TEMAS.items():
        n = sum(1 for e in cat if clave in e["temas"])
        lineas.append(f"- [{nombre}](temas.md#{clave}) ({n})")
    lineas += ["", '<a id="programa"></a>', "## Programa y TFI", ""]
    for e in (e for e in cat if e["clase"] == "programa"):
        lineas.append(f"- [{e['titulo'].replace('_', ' ')}]({e['archivo']}) — {e['descripcion']}")
    lineas += ["", "## Usarlo desde otra máquina", "",
               f"1. Clonar: `gh repo clone {REPO}` (o `git clone https://github.com/{REPO}.git`).",
               "2. Agregar al `CLAUDE.md` global (`~/.claude/CLAUDE.md`) una línea como:",
               "   `Biblioteca de referencia sobre agentes de IA en <ruta del clon>; empezar por su README.md.`",
               "3. Actualizar con `git pull`.", "",
               "En una máquina corporativa conviene autenticarse con un token *fine-grained* de **sólo lectura**",
               "limitado a este repositorio (GitHub → Settings → Developer settings → Fine-grained tokens), en",
               "lugar de iniciar sesión con la cuenta completa. Revisá antes la política de tu empresa.", "",
               "## Sumar material nuevo", "",
               "1. Convertir PDFs: `python herramientas/pdf2md.py <carpeta>` (crea el `.md` junto a cada PDF;",
               "   para PDFs escaneados o páginas web impresas: `python herramientas/ocr_directo.py <archivo.pdf>`).",
               "2. Copiar el `.md` a `clase-NN/` con nombre en minúsculas-con-guiones (o a una carpeta nueva).",
               "3. Agregar su entrada a `catalogo.json` (archivo, clase, tipo, titulo, descripcion, temas).",
               "4. Regenerar índices: `python herramientas/generar_indices.py` y verificar: `python -m pytest -q`.",
               ""]
    return "\n".join(lineas)


def generar(raiz: Path) -> dict:
    cat = json.loads((Path(raiz) / "catalogo.json").read_text(encoding="utf-8"))
    salida = {"README.md": _readme_raiz(cat), "temas.md": _temas(cat)}
    for c in CLASES:
        entradas = [e for e in cat if e["clase"] == c or c in e["tambien_en"]]
        if entradas or (Path(raiz) / f"clase-{c}").is_dir():
            salida[f"clase-{c}/README.md"] = _readme_clase(c, entradas)
    return salida


def escribir(raiz: Path):
    for ruta, texto in generar(raiz).items():
        (Path(raiz) / ruta).write_text(texto, encoding="utf-8", newline="\n")
    print("índices regenerados")


if __name__ == "__main__":
    escribir(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
