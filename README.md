# Biblioteca — Certificación Desarrollador de Agentes de IA (ITBA 2026)

Base documental personal en Markdown: papers, documentación, guías y resúmenes de cada clase.
Se usa como referencia y contexto para otros proyectos. **Repositorio privado: no difundir.**

- Para asistentes de IA: ver [CLAUDE.md](CLAUDE.md).
- [Índice por tema](temas.md) · [Programa y TFI](#programa)

## Índice por clase

| Clase | Tema | Documentos |
|---|---|---|
| [Clase 1](clase-01/README.md) | Fundamentos de IA generativa y tokenomics | 15 |
| [Clase 2](clase-02/README.md) | Prompt engineering avanzado y seguridad | 14 |
| [Clase 3](clase-03/README.md) | Python aplicado a LLMs y APIs | 10 |
| [Clase 4](clase-04/README.md) | Modelos locales (Ollama) y ecosistema open source | 13 |
| [Clase 5](clase-05/README.md) | Ingeniería de embeddings y chunking | 13 |
| [Clase 6](clase-06/README.md) | Retrieval lab: medir, diagnosticar y mejorar | 13 |
| [Clase 7](clase-07/README.md) | RAG I: arquitectura y construcción | 6 |
| [Clase 8](clase-08/README.md) | RAG II: técnicas avanzadas | 9 |
| [Clase 9](clase-09/README.md) | Agentes y herramientas (tools) | 7 |
| [Clase 10](clase-10/README.md) | Memoria, contexto y skills | 7 |
| [Clase 11](clase-11/README.md) | Supervisión humana, estados y resiliencia | 10 |
| [Clase 12](clase-12/README.md) | Sistemas multiagente | 8 |
| Clase 13 | Laboratorio integrador (sin material en este repo) | 0 |
| [Clase 14](clase-14/README.md) | Arquitectura, APIs y despliegue | 13 |
| [Clase 15](clase-15/README.md) | Calidad, observabilidad y gobierno | 1 |
| Clase 16 | Cierre (sin material en este repo) | 0 |

## Índice por tema

- [Fundamentos de LLMs y Transformers](temas.md#fundamentos-llm) (16)
- [Prompting y razonamiento](temas.md#prompting-razonamiento) (9)
- [Seguridad y guardrails](temas.md#seguridad-guardrails) (19)
- [Python, SDKs y entorno de desarrollo](temas.md#python-apis-entorno) (20)
- [Modelos locales y open source](temas.md#modelos-locales) (9)
- [Embeddings y vector stores](temas.md#embeddings-vectorstores) (28)
- [RAG: arquitectura y construcción](temas.md#rag-basico) (12)
- [RAG avanzado, re-ranking y evaluación](temas.md#rag-avanzado-evaluacion) (17)
- [Agentes y tools](temas.md#agentes-tools) (14)
- [Memoria y manejo de contexto](temas.md#memoria-contexto) (8)
- [Orquestación, estados y human-in-the-loop](temas.md#orquestacion-hitl) (11)
- [Sistemas multiagente](temas.md#multiagente) (11)
- [Despliegue, APIs y operación](temas.md#despliegue-apis) (15)

<a id="programa"></a>
## Programa y TFI

- [TFI AI Agent Developer ITBA Instrucciones Entrega](programa/tfi-instrucciones-entrega.md) — Instrucciones y formato de entrega, evaluación y defensa del Trabajo Final Integrador.
- [programa - Syllabus 2026 - Desarrollador de Agentes de IA](programa/syllabus-2026.md) — Syllabus 2026 de la certificación: objetivos, 8 módulos, bibliografía y requisitos de aprobación.
- [programa pautas tfi](programa/tfi-pautas.md) — Pautas del TFI y resumen del programa: estructura curricular, módulos y criterios.

## Usarlo desde otra máquina

1. Clonar: `gh repo clone tigrecapaz-prog/biblioteca-agentes-ia` (o `git clone https://github.com/tigrecapaz-prog/biblioteca-agentes-ia.git`).
2. Agregar al `CLAUDE.md` global (`~/.claude/CLAUDE.md`) una línea como:
   `Biblioteca de referencia sobre agentes de IA en <ruta del clon>; empezar por su README.md.`
3. Actualizar con `git pull`.

En una máquina corporativa conviene autenticarse con un token *fine-grained* de **sólo lectura**
limitado a este repositorio (GitHub → Settings → Developer settings → Fine-grained tokens), en
lugar de iniciar sesión con la cuenta completa. Revisá antes la política de tu empresa.

## Sumar material nuevo

1. Convertir PDFs: `python herramientas/pdf2md.py <carpeta>` (crea el `.md` junto a cada PDF;
   para PDFs escaneados o páginas web impresas: `python herramientas/ocr_directo.py <archivo.pdf>`).
2. Copiar el `.md` a `clase-NN/` con nombre en minúsculas-con-guiones (o a una carpeta nueva).
3. Agregar su entrada a `catalogo.json` (archivo, clase, tipo, titulo, descripcion, temas).
4. Regenerar índices: `python herramientas/generar_indices.py` y verificar: `python -m pytest -q`.
