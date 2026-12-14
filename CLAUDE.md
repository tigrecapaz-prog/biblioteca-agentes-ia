# Cómo consultar esta biblioteca (para asistentes de IA)

Base documental de la Certificación Desarrollador de Agentes de IA (ITBA 2026): ~140 documentos
en Markdown (papers, documentación oficial, guías de clase y resúmenes). Repositorio público de uso
personal; cada documento conserva la licencia de sus autores.

## Cómo buscar sin gastar tokens de más

1. Leer `README.md` (índice por clase) o `temas.md` (índice por tema) para ubicar candidatos.
2. Abrir el `clase-NN/README.md` correspondiente: cada documento tiene tipo y una línea de descripción.
3. Para un panorama, preferir `resumen*.md` y `guia-clase-NN.md` antes que los papers completos.
4. Los documentos grandes (papers, RFCs, documentación extensa) se leen por partes: buscar con
   grep el término y leer sólo esa sección.
5. Al usar algo, citar la ruta del documento (ej. `clase-08/crag-2024.md`).

## Notas

- Los `.md` vienen de PDFs convertidos con pymupdf4llm; algunos marcados "vía OCR" pueden tener
  errores menores de reconocimiento.
- Las citas tipo `[2, 7]` dentro de los resúmenes refieren a fuentes del cuaderno donde se
  generaron, no a archivos de este repo.
- Para sumar o corregir material, ver la sección "Sumar material nuevo" del README; los índices
  se regeneran desde `catalogo.json` con `herramientas/generar_indices.py`.
