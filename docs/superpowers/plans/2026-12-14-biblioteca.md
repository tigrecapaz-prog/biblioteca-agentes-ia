# Biblioteca de consulta — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Armar el repo privado `tigrecapaz-prog/biblioteca-agentes-ia` con los `.md` del curso organizados por clase, índices por clase y por tema, y pushearlo.

**Architecture:** Un script copia y renombra los `.md` desde `material-complementario` a la estructura nueva y escribe `catalogo.json` (un registro por documento). Las descripciones y temas se completan en ese catálogo; un segundo script genera todos los README a partir de él, así sumar material nuevo es: copiar, agregar entrada al catálogo, regenerar.

**Tech Stack:** Python 3.14 (stdlib), pytest, git, gh.

**Spec:** `docs/superpowers/specs/2026-12-14-biblioteca-design.md`

## Global Constraints

- Origen `c:\Users\ricar\curso-ia-developer\material-complementario` es sólo lectura.
- Repo remoto **privado**: `tigrecapaz-prog/biblioteca-agentes-ia`.
- Sin PDFs ni imágenes en el repo (`.gitignore`: `*.pdf`, `*.png`, `*.jpg`, `__pycache__/`, `.pytest_cache/`).
- Nombres de archivo: minúsculas, guiones, sin acentos/espacios/corchetes/paréntesis.
- Textos en español rioplatense.

## Review Focus

- Nombres que colisionan tras normalizar (dos orígenes → mismo slug): el script debe fallar, no pisar.
- Links con caracteres especiales en README: todo link relativo debe resolver a un archivo existente.
- Documento del origen que no quedó ni copiado ni en la lista de descartes: debe detectarse.
- Resúmenes compartidos (5–6, 7–8) y docs compartidos (LangChain/LlamaIndex clase 5↔7): deben aparecer en ambas clases.
- Re-ejecutar el generador no debe cambiar nada si el catálogo no cambió (idempotente).

---

### Task 1: Copiado y catálogo base

**Files:**
- Create: `herramientas/armar_biblioteca.py`, `tests/test_armar.py`, `.gitignore`
- Create (generado): `clase-NN/*.md`, `programa/*.md`, `catalogo.json`

**Interfaces:**
- Produces: `slug(nombre: str) -> str`; `catalogo.json` = lista de `{"archivo": "clase-05/clase05.md", "clase": "05", "tipo": str, "titulo": str, "origen": str, "descripcion": "", "temas": [], "tambien_en": []}`; resúmenes con `"tipo": "Resumen"`.

- [ ] Test: `slug("[Documentación Oficial] ChromaDB Docs.md") == "documentacion-oficial-chromadb-docs.md"`; `slug("Attention is All You Need (Vaswani et al 2017).md") == "attention-is-all-you-need-vaswani-et-al-2017.md"`; test de colisión → `ValueError`.
- [ ] Implementar mapeo de carpetas (`clase 1`→`clase-01`, `Clase10`→`clase-10`, `clase11/clase11`→`clase-11`, …), resúmenes de `resumen de clases .md` → `clase-NN/resumen.md` (5–6 en `clase-05/resumen-clases-05-06.md`, 7–8 en `clase-07/resumen-clases-07-08.md`), `clase15.md`→`clase-15/`, syllabus/TFI/pautas → `programa/`. Descartes: `clase 1/README.md`, copias `(1)`, duplicados de LangChain/LlamaIndex en `Clase 7` (se registran con `tambien_en: ["07"]` en la copia de clase 5). Tipo = prefijo entre corchetes o "Paper"/"Guía de clase"/"Documentación".
- [ ] Verificación de cobertura: todo `.md` del origen está copiado o en descartes; si no, error.
- [ ] `pytest -q` verde; correr el script; commit.

### Task 2: Descripciones y temas

**Files:** Modify: `catalogo.json`

- [ ] Para cada entrada, completar `descripcion` (una línea, ≤ 25 palabras) leyendo título/abstract y el resumen de su clase, y `temas` con claves de: `fundamentos-llm`, `prompting-razonamiento`, `seguridad-guardrails`, `python-apis-entorno`, `modelos-locales`, `embeddings-vectorstores`, `rag-basico`, `rag-avanzado-evaluacion`, `agentes-tools`, `memoria-contexto`, `orquestacion-hitl`, `multiagente`, `despliegue-apis`.
- [ ] Test en `tests/test_catalogo.py`: ninguna descripción vacía; todo tema pertenece a la lista; todo `archivo` existe. Commit.

### Task 3: Generador de índices

**Files:** Create: `herramientas/generar_indices.py`, `tests/test_indices.py`; generados `README.md`, `clase-NN/README.md`.

**Interfaces:** Consumes `catalogo.json` (Task 1/2). Títulos de clase tomados de un dict `CLASES` en el script (del syllabus/guías); 13 y 16 = "sin material".

- [ ] Tests: todo link relativo en todos los README resuelve; cada entrada del catálogo aparece en el README de su clase y de cada clase en `tambien_en`; cada tema lista ≥1 doc; correr dos veces da salida idéntica.
- [ ] README raíz: propósito, cómo clonar y usar desde otras máquinas (línea para `CLAUDE.md` global; token fine-grained de sólo lectura), índice por clase, índice por tema, cómo sumar material (`herramientas/pdf2md.py` → catálogo → `generar_indices.py`).
- [ ] Commit.

### Task 4: Guía para Claude, scripts de conversión y publicación

**Files:** Create: `CLAUDE.md`, `herramientas/pdf2md.py`, `herramientas/ocr_directo.py`; Modify: `~/.claude/CLAUDE.md` (crear si no existe).

- [ ] `CLAUDE.md`: leer `README.md` → README de la clase → abrir sólo los documentos necesarios; preferir `resumen*.md` para panorama; citar ruta del documento.
- [ ] Copiar scripts de conversión (con el parche de tachado y el OCR directo) parametrizados por ruta.
- [ ] `git init -b main`, commit, `gh repo create tigrecapaz-prog/biblioteca-agentes-ia --private --source . --push`; verificar `gh repo view --json visibility` = `PRIVATE`.
- [ ] Agregar a `~/.claude/CLAUDE.md` la línea con la ruta local del clon y el repo remoto.
