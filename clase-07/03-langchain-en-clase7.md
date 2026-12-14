# LangChain en Clase 7 — qué aporta y qué no

## La idea

Hasta C7 construimos las piezas principales del RAG de forma explícita:

`retrieve → build_context → decide → generate → validate`

LangChain permite **representar y componer** esas etapas con primitivas comunes del ecosistema, sin obligarnos a reemplazar la lógica que ya construimos.

## `Document`

`Document` es un contenedor estándar para texto y metadata.

```python
from langchain_core.documents import Document

Document(
    page_content="Las vacaciones se solicitan con 15 días de anticipación.",
    metadata={
        "source": "vacaciones.md",
        "chunk_id": "VAC:0",
        "score": 0.95,
    },
)
```

En un pipeline construido completamente con LangChain, objetos `Document` pueden aparecer desde la carga y el procesamiento de documentos hasta el retrieval.

En C7 **no reconstruimos C5/C6** solamente para adoptar ese tipo. Nuestro retriever ya tiene su propio contrato y mostramos `Document` como formato de interoperabilidad.

## `Runnable`

La contribución más concreta en C7 es la composición.

```python
from langchain_core.runnables import RunnableLambda

chain = (
    RunnableLambda(retrieve)
    | RunnableLambda(build_context)
    | RunnableLambda(generate)
    | RunnableLambda(validate)
)
```

El operador `|` expresa un flujo:

`salida de A → entrada de B → salida de B → entrada de C`

Luego podemos ejecutar la cadena con:

```python
result = chain.invoke(question)
```

## Qué ganamos

- una interfaz común para componer etapas;
- menor código de orquestación;
- interoperabilidad con otros componentes del ecosistema;
- una base para flujos más complejos.

## Qué NO resuelve LangChain por nosotros

Aunque usemos LangChain, todavía debemos decidir:

- qué candidatos entran al contexto;
- cuánto contexto permitimos;
- cuándo responder, aclarar o abstenerse;
- cómo tratar contenido no confiable;
- cómo validar citas y trazabilidad;
- cómo testear el comportamiento del sistema.

Por eso en C7 primero construimos el pipeline manualmente y recién después mostramos su composición con LangChain.

## LangChain no es “sinónimo de RAG”

LangChain es un framework general para construir aplicaciones con modelos, herramientas, prompts y flujos. RAG es una arquitectura/patrón que puede implementarse:

- sin framework;
- con LangChain;
- con LlamaIndex;
- con otros frameworks;
- con código propio.

## Para profundizar

Ver `90_LangChain_documentacion_extensa.md` en la carpeta de referencias opcionales.
