# Diseño: biblioteca de consulta — Certificación Desarrollador de Agentes de IA (ITBA)

**Fecha:** 2026-12-14

## Intención y por qué

Reunir en un repositorio privado de GitHub (`tigrecapaz-prog`) los documentos en Markdown
del curso (convertidos desde PDF + los que ya eran `.md`), para usarlos como base de
consulta personal desde otros proyectos y otras máquinas (incluida la del trabajo), sin
depender de rutas locales como hacía el TFI. El lector principal es Claude: tiene que poder
ubicar el documento relevante leyendo un índice, sin recorrer 17 MB. El repo va a seguir
creciendo con material nuevo y ajustes.

- **Objetivos:** respaldo en GitHub; estructura por clase; índice por tema; una línea de
  descripción por documento; fácil de sumar material nuevo.
- **No objetivos:** difundir el material; reescribir o resumir de nuevo los documentos;
  incluir PDFs, imágenes ni código de laboratorios.
- **Anti-objetivos:** repo público (hay material propio del ITBA y obras con copyright);
  índices tan largos que consultarlos cueste más que abrir el documento.

## Enfoques considerados

1. **Por clase + índice por tema** — *elegido por el usuario.* Respeta los resúmenes por
   clase y deja claro dónde va lo nuevo; el índice temático da la búsqueda transversal.
2. Por tema — búsqueda más directa, pero los resúmenes abarcan varios temas y cada
   documento nuevo exige decidir su tema.
3. Estructura actual limpiada — barata, pero no mejora la consulta.

## Diseño

Repo local en `c:\Users\ricar\curso-ia-developer\biblioteca-agentes-ia` (copia; la carpeta
`material-complementario` no se toca). Remoto: `tigrecapaz-prog/biblioteca-agentes-ia`, **privado**.

```
README.md              índice por clase + índice por tema + cómo agregar material
CLAUDE.md              cómo consultar el repo (leer índice → abrir sólo lo necesario)
programa/              syllabus, instrucciones de entrega del TFI, pautas TFI
clase-01/ … clase-15/  README.md (resumen enlazado + tabla de documentos con descripción)
                       resumen.md (el resumen de la clase, si existe)
                       documentos .md de la clase
herramientas/          pdf2md.py y ocr_directo.py (scripts de conversión usados)
docs/superpowers/specs este diseño
.gitignore             *.pdf, imágenes, temporales
```

- **Nombres:** se normalizan a minúsculas-con-guiones, sin corchetes ni espacios (links
  limpios), conservando el título reconocible. El prefijo de categoría (`[Documentación
  Oficial]`, etc.) pasa a una columna "Tipo" en la tabla de la clase.
- **Resúmenes compartidos** (clases 5–6 y 7–8): el archivo vive en la primera clase; el
  README de la segunda lo enlaza.
- **Duplicados:** queda una sola copia (Syllabus y TFI en `programa/`; Weaviate y OWASP
  Top 10 sin la copia `(1)`; documentación de LangChain/LlamaIndex en `clase-05`,
  enlazada también desde `clase-07`).
- **Descartado:** `clase 1/README.md` (página HTML de GitHub guardada, ya cubierta por
  `head_view_distilbert.md`).
- **Clases sin material:** 13 (su laboratorio es código en `mi-primer-proyecto`) y 16;
  figuran en el índice como "sin material".
- **Descripciones:** una línea por documento, escrita a partir de su título/abstract y del
  resumen de la clase.
- **Temas del índice:** fundamentos de LLMs/Transformers, prompting y razonamiento,
  seguridad y guardrails, Python/APIs/entorno, modelos locales, embeddings y vector stores,
  RAG básico, RAG avanzado y evaluación, agentes y tools, memoria y contexto,
  orquestación/HITL/estados, multiagente, despliegue y APIs.
- **Uso desde otras máquinas:** README explica clonar y agregar al `CLAUDE.md` global la
  ruta del clon. En esta máquina se agrega esa línea a `~/.claude/CLAUDE.md`. En la del
  trabajo, sugerencia: token *fine-grained* de sólo lectura limitado a este repo.
- **Git:** commit inicial en `main` y push al remoto privado.

## A criterio del implementador

Slugs exactos de archivos, redacción de descripciones, asignación de cada documento a
temas (un documento puede estar en varios), formato de las tablas.
