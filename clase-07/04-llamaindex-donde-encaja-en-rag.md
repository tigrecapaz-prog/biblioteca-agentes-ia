# LlamaIndex — dónde encaja en un sistema RAG

## ¿Por qué aparece este nombre?

En C7 usamos LangChain como ejemplo de composición, pero no es la única biblioteca importante del ecosistema RAG.

**LlamaIndex** es especialmente relevante cuando el problema está centrado en **conectar datos y documentos con modelos**, incluyendo ingesta, parsing, segmentación, índices y retrieval.

No lo usamos como framework principal del curso: lo presentamos para que puedas ubicarlo cuando lo encuentres en proyectos reales.

## La intuición

Un pipeline documental típico puede pensarse así:

```text
fuentes / documentos
        ↓
     parsing
        ↓
 chunks / nodes
        ↓
   embeddings
        ↓
      índice
        ↓
    retriever
        ↓
 contexto para el LLM
```

LlamaIndex ofrece abstracciones y herramientas alrededor de varias de esas etapas.

## Relación con lo que ya construimos

| En el curso | Concepto equivalente en el ecosistema LlamaIndex |
|---|---|
| documentos de entrada | documentos / readers / conectores |
| chunking | transformaciones / nodes |
| embeddings | modelos de embedding |
| Chroma/Qdrant u otro store | índices / vector stores |
| `Retriever` | retrievers |
| pipeline RAG | query / retrieval / response pipelines |

Los nombres y APIs pueden cambiar, pero las responsabilidades arquitectónicas son las mismas.

## ¿Qué significa “Index”?

La palabra **índice** en RAG describe la estructura que permite encontrar información de manera eficiente. Un vector store con embeddings es una forma de índice.

En el ecosistema actual de LlamaIndex/LlamaCloud también existe un producto llamado **Index** que automatiza buena parte del pipeline de ingesta: conexión de fuentes, parsing, chunking, embeddings, sincronización con vector stores y retrieval.

Por eso conviene distinguir:

- **index** como concepto general de recuperación;
- **Index** como nombre de un producto/servicio concreto del ecosistema LlamaCloud.

## LlamaIndex vs. LangChain — regla mental útil

No son excluyentes y sus capacidades se superponen, pero como primera aproximación:

**LlamaIndex**

`datos/documentos → ingesta → índice → retrieval → contexto`

**LangChain**

`modelo + prompts + tools + RAG + otros componentes → aplicación/agente`

La frontera no es rígida. Ambos ecosistemas crecieron y hoy cubren áreas superpuestas.

## ¿Cuál debería usar?

La respuesta depende del problema.

- Si querés aprender cómo funciona RAG: primero entendé las piezas sin esconderlas detrás de un framework.
- Si el desafío principal es document ingestion/retrieval: LlamaIndex puede reducir bastante plumbing.
- Si necesitás combinar modelos, herramientas y flujos de aplicación: LangChain puede ser una opción natural.
- En producción, la elección depende también de observabilidad, control, costos, mantenibilidad y experiencia del equipo.

## Conexión con C7

La conclusión importante no es memorizar APIs. Es reconocer que:

`framework ≠ arquitectura`

Cambiar LangChain por LlamaIndex no elimina decisiones como presupuesto de contexto, suficiencia, seguridad, validación o trazabilidad.

## Para profundizar

En la carpeta opcional se deja una copia extensa de documentación actual del ecosistema LlamaIndex/LlamaCloud. Está pensada como referencia, no como lectura obligatoria.
