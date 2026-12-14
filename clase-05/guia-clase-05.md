<!-- Convertido desde: clase05.pdf (38 páginas) -->

EDUCACIÓN 

ITBA 

Guía 

Embeddings 

Chunking 

Metadata 

Actividad 

Caso guiad 

Vector store 

EJECUTIVA_ 

MÓDULO 3 — EMBEDDINGS, MEMORIA SEMÁNTICA Y RETRIEVAL · CLASE 5 DE 16 

# Ingeniería de Embeddings y Chunking 

En esta clase transformamos información no estructurada en una colección preparada para búsqueda semántica. Comprenderemos qué representa un embedding, compararemos estrategias de chunking, preservaremos metadata y construiremos con Qdrant Local Mode una interfaz Retriever reutilizable. Además, trabajaremos en grupos para diseñar una estrategia de indexación antes de tocar código: la hipótesis que luego pondremos a prueba en la Clase 6. 



<!-- Start of picture text -->
Embeddings Chunking Metadata Qdrant Retriever<br>Representar Segmentar Recuperar<br>Convertir texto en vectores Crear chunks coherentes Buscar en Qdrant detrás de<br>comparables por sin perder contexto ni un contrato independiente<br>significado trazabilidad<br><!-- End of picture text -->

NÚCLEO OBLIGATORIO 

Lo que debe quedar comprendido 

Embeddings, similitud, chunking, metadata y contrato Retriever. 

PRÁCTICA DE CONSOLIDACIÓN 

Lo que se integra al proyecto 

Ingesta y búsqueda sobre corpus propio con Qdrant Local Mode. 

AMPLIACIÓN 

##### Profundización opcional 

Semantic chunking y comparación de modelos de embeddings. 

Criterio de lectura: la guía prioriza conceptos, decisiones, arquitectura y criterios de validación. Los fragmentos de código se incluyen únicamente cuando ayudan a leer un contrato, un flujo o una 

política. 

GUÍA 

# Preguntas guía y conexión curricular 

▾ 

###### PREGUNTAS 

#### Al finalizar deberías poder responder 

- ¿Qué es un embedding? 

- ¿Cómo se elige una estrategia de chunking? 

- ¿Qué metadata debe tener un chunk? 

- ¿Por qué el modelo de embeddings es un invariante del índice? 

- ¿Qué resuelve una base vectorial y por qué usamos Qdrant? 

###### OBJETIVOS 

#### Resultados de aprendizaje 

Explicar embeddings y similitud como base de la recuperación semántica. 

- Diseñar chunks según la unidad de conocimiento que debe recuperarse. 

- Definir metadata, IDs estables y manifiestos de indexación. 

- Persistir documentos en Qdrant detrás de un contrato Retriever. 

- Comparar Qdrant con otras opciones y elegir por requisitos, no por moda. 

###### SECUENCIA 

#### Lugar de esta clase en el curso 

Prerrequisito: Clases 1 a 3: tokens, contratos y arquitectura modular. Conexión: Diseña la unidad recuperable; la Clase 6 medirá si se recupera correctamente. 

#### Foco didáctico de la teórica 

La clase diseña la unidad recuperable: embeddings, chunks, identidad y metadata. El objetivo es comprender cómo esas decisiones condicionan relevancia, trazabilidad, actualización y costo. 

PARTE 1 

▾ 

# Embeddings: representar significado 

### 🧭 Frontera didáctica 

En esta clase se diseña qué será recuperable. La calidad del retrieval se mide en la Clase 6 y la generación aumentada se incorpora en la Clase 7. 

En las clases anteriores utilizamos modelos para generar texto y salidas estructuradas. Ahora necesitamos resolver otro problema: encontrar, dentro de nuestros propios documentos, los fragmentos que mejor responden una consulta aunque no compartan exactamente las mismas palabras. 

## Recorrido de la clase — temático 

|Bloque temático|Resultado esperado|
|---|---|
|Embeddings y similitud semántica|Comprender qué se representa y cómo se compara|
|Estrategias de chunking|Segmentar documentos con criterios explícitos|
|Metadata, trazabilidad e IDs|Conservar el origen de cada fragmento|
|Qdrant y contrato Retriever|Persistir y buscar sin acoplar el dominio al store|
|Caso integrado|Ingerir un corpus propio y realizar búsquedas|
|Cierre y comprobación|Verificar el incremento y preparar la Clase 6|



## El problema de la coincidencia literal 

Supongamos que un reglamento contiene esta oración: 

_Las solicitudes deberán presentarse dentro de los diez días hábiles posteriores a la notificación._ 

#### Una persona consulta: 

_¿Cuánto tiempo tengo después de que me avisan?_ 

Una búsqueda literal puede fallar porque “tiempo”, “avisan” y “después” no aparecen en el documento. Una búsqueda semántica intenta reconocer que ambas expresiones refieren al mismo concepto. 

Búsqueda léxica 

Compara términos o patrones presentes en la consulta y el documento. 

Excelente para nombres, códigos, fechas y frases exactas 

No requiere un modelo de embeddings Puede perder sinónimos o paráfrasis 

Búsqueda vectorial 

Compara representaciones numéricas aprendidas de la consulta y el documento. 

Recupera conceptos expresados con palabras diferentes 

Requiere generar y almacenar embeddings 

Puede confundir textos semánticamente cercanos pero irrelevantes 

Ningún enfoque gana siempre. En la Clase 8 combinaremos señales léxicas y vectoriales mediante búsqueda híbrida. Hoy aislamos el componente vectorial para comprender su geometría y diseñar la indexación; la medición del retrieval comienza en la Clase 6. 

## ¿Qué es un embedding? 



Idea central: texto → modelo de embeddings → vector → comparación. El valor útil aparece en la relación entre vectores, no en leer cada coordenada. El mismo modelo y configuración deben usarse para indexar y consultar. 

#### Cómo leer este gráfico 

El 

###### modelo de embeddings 

- es quien aprende la representación; la base vectorial no “entiende” el texto por sí sola. 

- Cada texto se transforma en un vector de dimensión fija. Lo importante no es interpretar cada número, sino comparar posiciones relativas. 

- Textos con significado parecido tienden a quedar próximos según la métrica para la que fue entrenado el modelo. 

Un embedding es una lista de números que representa ciertas propiedades del contenido. Textos con significado parecido suelen quedar próximos en el espacio vectorial definido por el modelo. 



Intuición: un embedding real vive en cientos o miles de dimensiones. La proyección 2D solo ayuda a visualizar cercanía relativa; no representa literalmente el espacio original. 

#### Una proyección 2D es una metáfora visual, no el espacio real 

Los embeddings reales viven en cientos o miles de dimensiones. Al proyectarlos a dos ejes se pierde información: sirve para imaginar _vecindades_ , pero no para interpretar que “el eje X significa tema” o que las distancias dibujadas son exactamente las del modelo. 

CLAVE PARA NO CONFUNDIRSE 

Los números individuales no son la explicación. 

Lo que usamos es la 

posición relativa 

: textos semánticamente parecidos tienden a producir vectores cercanos bajo el mismo modelo y configuración. 

El vector no es una base de datos de hechos legible por una persona. Cada dimensión, por separado, normalmente no tiene una interpretación útil. Lo que aprovechamos es la geometría relativa entre vectores. 

🧭 📐 Embedding Dimensionalidad 

🔎 Query embedding 



<!-- Start of picture text -->
📄<br>Vector generado para<br>representar contenido<br>candidato a ser recuperado.<br><!-- End of picture text -->

Document embedding 

## Similitud coseno 

La similitud coseno compara la orientación de dos vectores. La intuición matemática mínima que conviene recordar es esta: 

###### LECTURA GUIADA 

TEXTCopiar 

- a · b = a `ₓ` b `ₓ` + a `ᵧ` b `ᵧ` = ||a|| ||b|| cos(θ) 

cos(a, b) = (a · b) / (||a|| × ||b||) 

#### Qué observar en el fragmento 

El producto punto mezcla dos ideas: magnitud y dirección. 

- Al dividir por `||a||` y `||b||` , nos quedamos con la orientación relativa entre ambos vectores. 

La métrica compara dirección, no magnitud. Por eso suele acompañar embeddings normalizados. 

|Ángulo entre vectores|cos(**θ**)|Interpretación|
|---|---|---|
|0°|1|Vectores alineados→textos muy similares|
|90°|0|Sin similitud direccional clara|
|180°|-1|Vectores en direcciones opuestas|



#### Idea clave para embeddings 

No nos interesa cuánto “mide” el vector, sino 

##### hacia dónde apunta 

- . Dos textos con vectores orientados de forma parecida tendrán una similitud coseno alta, aunque sus componentes individuales no se puedan interpretar directamente. 

cercana a `1` : orientaciones muy parecidas; 

- cercana a `0` : poca relación direccional; 

- cercana a `-1` : orientaciones opuestas. 

#### Importante: el score no tiene significado universal 

Un coseno de 0.80 no significa “80% correcto” ni “80% semánticamente igual”. La distribución de scores depende del modelo, del corpus y de la tarea. Incluso un valor negativo representa direcciones opuestas en el espacio vectorial, no necesariamente “significados humanos opuestos”. Los umbrales se calibran con datos reales. 

##### Calculador visual de vectores 

Mové los componentes de a y b para ver cómo cambian el producto punto, el ángulo y la similitud coseno. 



<!-- Start of picture text -->
y<br>b(5,7)<br>a(6,4)<br>θ<br>0 x<br><!-- End of picture text -->

Interpretación rápida: cuando ambos vectores apuntan en una dirección parecida, `cos(θ)` se acerca a 1. 



<!-- Start of picture text -->
Vector a<br>a ₓ 6<br>a ᵧ 4<br>Vector b<br>b ₓ 5<br>b ᵧ 7<br>A · B ||A|| ||B|| COS(Θ)<br>58 7.21 8.60 0.93<br>ÁNGULO<br>21°<br><!-- End of picture text -->

En muchos sistemas se utiliza distancia coseno: 



<!-- Start of picture text -->
LECTURA GUIADA TEXTCopiar<br>distancia_coseno = 1 - similitud_coseno<br><!-- End of picture text -->

#### Qué observar en el fragmento 

La métrica compara dirección, no magnitud. Por eso suele acompañar embeddings normalizados. 

Un score alto indica proximidad en el espacio del modelo, no verdad ni relevancia de negocio garantizada. 

Por eso es indispensable revisar qué devuelve cada biblioteca: en una similitud, más alto suele ser mejor; en una distancia, más bajo suele ser mejor. 

###### LECTURA GUIADA 

import math 



<!-- Start of picture text -->
PYTHONCopiar<br><!-- End of picture text -->

def cosine_similarity(a: list[float], b: list[float]) -> float: if len(a) !| len(b): 

raise ValueError("Los vectores deben tener la misma dimensión") 

dot = sum(x * y for x, y in zip(a, b)) norm_a = math.sqrt(sum(x * x for x in a)) norm_b = math.sqrt(sum(y * y for y in b)) if norm_a =| 0 or norm_b =| 0: raise ValueError("No se puede comparar un vector nulo") 

return dot / (norm_a * norm_b) 

#### Qué observar en el fragmento 

La métrica compara dirección, no magnitud. Por eso suele acompañar embeddings normalizados. Un score alto indica proximidad en el espacio del modelo, no verdad ni relevancia de negocio garantizada. 

💡 El score no es una probabilidad. Un valor de `0.82` no significa “82% correcto”. Solo permite ordenar resultados bajo una métrica, un modelo y una colección determinados. 

## Documentos y consultas no son la misma tarea 



<!-- Start of picture text -->
INDEXACIÓN Documento → embedding(document)<br>MISMO ESPACIO VECTORIAL<br>BÚSQUEDA Pregunta → embedding(query)<br><!-- End of picture text -->

Los modelos modernos de embeddings pueden aceptar un tipo de tarea. Durante la ingesta queremos representar pasajes recuperables; durante la búsqueda queremos representar la intención del usuario. 

LECTURA GUIADA 

PYTHONCopiar 

class Embedder(Protocol): 

def embed_documents(self, texts): . def embed_query(self, text): . 

# mismo espacio vectorial, # task_type distinto según el rol 

Notebook: La notebook implementa el adaptador completo y permite comparar document/query task types. 

#### Qué observar 

El corpus se representa con intención de documento recuperable 

y la consulta con intención de búsqueda 

. Ambos deben terminar en el mismo espacio vectorial compatible. 

Nota de versión: _El nombre del modelo, sus dimensiones admitidas, cuotas y costos pueden cambiar. Deben configurarse fuera del código y verificarse en la documentación vigente del proveedor._ 

## Elegir un modelo de embeddings 

No alcanza con preguntar cuál es “el mejor”. La selección depende de: 

|Criterio|Pregunta útil|
|---|---|
|Calidad|¿Recupera correctamente lenguaje y dominio del corpus?|
|Idioma|¿Representa bien español y consultas multilingües?|
|Dimensión|¿Qué almacenamiento y latencia requiere?|
|Contexto|¿Admite el tamaño de los chunks enviados?|
|Costo|¿Cuánto cuesta reindexar el corpus completo?|
|Privacidad|¿El contenido puede enviarse a un proveedor externo?|
|Operación|¿Necesitamos ejecución local o por API?|
|Estabilidad|¿Podemos reproducir el índice con una versión identificable?|



Un modelo comercial simplifica la operación inicial. Un modelo local puede aportar control, privacidad y costos predecibles a escala, pero exige infraestructura y evaluación propias. La decisión se valida sobre consultas reales, no sobre popularidad. 

###### ☁ CLOUD 

##### Menos operación inicial 

API administrada, costos por uso y políticas del proveedor. Útil para empezar rápido y escalar sin operar el runtime. 

###### 💻 LOCAL 

##### Más control operativo 

Inferencia bajo infraestructura propia, mayor control de datos y costos computacionales propios. Requiere validar calidad y capacidad. 

## Invariante del índice 

Los embeddings de documentos y consultas deben ser compatibles: 

- mismo modelo o familia compatible; 

- misma dimensionalidad; 

- configuración coherente de tarea; 

- misma estrategia de normalización cuando corresponda. 

Si cambia el modelo o la dimensionalidad, normalmente hay que recrear los embeddings del corpus. Guardar esa información junto al índice evita búsquedas silenciosamente inválidas. 

ANTES DE CREAR UN ÍNDICE 

Definí el idioma y dominio del corpus 

Elegí modelo y dimensionalidad Distingo configuración de documento y consulta Conozco el límite de entrada del modelo Puedo identificar la versión del índice Estimé costo y tiempo de reindexación 

Diferencio una base vectorial, una extensión como pgvector y una librería como FAISS 

PARTE 2 

# Chunking: diseñar la unidad recuperable 

▾ 

Un modelo de embeddings no debería recibir indiscriminadamente un manual completo. Necesitamos dividir cada documento en unidades que puedan recuperarse y comprenderse por separado. 

El chunk es una decisión de producto 

FRASE DE LA CLASE 

Chunking no es cortar texto. Es decidir cuál será la 

unidad de conocimiento que el sistema podrá recuperar, filtrar, citar y actualizar 

Un chunk demasiado pequeño puede perder contexto: 

LECTURA GUIADA TEXTCopiar "El plazo es de diez días." 

¿Plazo para qué? ¿Desde cuándo? ¿Días corridos o hábiles? 

Un chunk demasiado grande puede mezclar asuntos y diluir la señal: 

LECTURA GUIADA 

TEXTCopiar 

Capítulo completo con requisitos, plazos, sanciones, contactos y anexos. 

La unidad ideal contiene suficiente contexto para responder una pregunta concreta sin arrastrar información irrelevante. 

## Tres estrategias 

Decisión de ingeniería: no existe un tamaño universal. Fixed-size prioriza simplicidad; recursive preserva estructura; semantic intenta detectar cambios de significado a mayor costo. 

#### Qué está comparando realmente la imagen 

Fixed-size: 

corta por longitud; es reproducible, pero puede romper unidades lógicas. 

Recursive: 

intenta respetar separadores y estructura antes de cortar por tamaño. 

Semantic: 

busca fronteras donde cambia el significado; puede preservar mejor temas, pero agrega costo y complejidad. 

El objetivo no es elegir el método “más avanzado”, sino crear la unidad de conocimiento que esperamos recuperar 

|Estrategia|Cómo corta|Ventaja|Riesgo|
|---|---|---|---|
|Fixed-size|Cantidad fija de caracteres<br>o tokens|Simple y predecible|Puede cortar ideas o<br>estructuras|
|Recursive|Prueba separadores de<br>mayor a menor nivel|Preserva párrafos y<br>oraciones|Sigue dependiendo de<br>umbrales|
|Semantic|Detecta cambios de tema<br>mediante embeddings|Respeta transiciones<br>conceptuales|Mayor costo,<br>complejidad y<br>variabilidad|



No hay una estrategia universal. Para documentación con títulos y párrafos, recursive suele ser un punto de partida razonable. Semantic chunking debe justificar su costo mediante mejoras medidas. 

Documento de ejemplo # Licencias → Vacaciones / Licencia de estudio 

###### FIXED 

Chunk 1: “…vacaciones… derecho a 15 días… ## Licencia de…” 

Chunk 2: “…estudio… hasta 10 días…” 

###### RECURSIVE 

Chunk 1: sección completa de Vacaciones. 

Chunk 2: sección completa de Licencia de estudio. 

###### SEMANTIC 

Chunk 1: idea completa sobre vacaciones. 

Chunk 2: idea completa sobre estudio, según cambio semántico detectado. 

## Modelo de dominio 

Creá `src/ai_agent_course/retrieval/models.py` : 

###### LECTURA GUIADA 

PYTHONCopiar 

class Chunk(BaseModel): chunk_id: str document_id: str text: str source: str page: int | None = None metadata: dict = {} 

Notebook: La notebook contiene los modelos completos, validaciones y helpers de identidad. 

Estos objetos no dependen de Qdrant. Representan conceptos de nuestra aplicación y podrán reutilizarse si cambia el vector store. 

## Fixed-size con solapamiento 

Creá `src/ai_agent_course/retrieval/chunking.py` : 

###### LECTURA GUIADA 

PYTHONCopiar 

for start in range(0, len(text), chunk_size - overlap): end = start + chunk_size chunk = text[start:end] emit(chunk) # simple y reproducible; # puede cortar unidades lógicas 

Notebook: La notebook implementa el chunker completo y permite experimentar con chunk_size y overlap. 

#### Qué observar 

El algoritmo es simple y reproducible: avanza una ventana de tamaño fijo y retrocede `overlap` caracteres antes del siguiente chunk. El costo es que no entiende estructura ni significado. 

En este ejemplo el tamaño se expresa en caracteres para que el algoritmo sea transparente. En un sistema real puede convenir medir tokens con el tokenizer del modelo utilizado. 

## ¿Qué hace el overlap? 

El solapamiento repite una parte del final de un chunk al comienzo del siguiente: 

LECTURA GUIADA 

Chunk 0: [---------------- contenido ----------------] Chunk 1:                                  [overlap][----------------] 



<!-- Start of picture text -->
TEXTCopiar<br><!-- End of picture text -->

Ayuda cuando una idea atraviesa el límite, pero tiene costos: 

- aumenta la cantidad de embeddings; 

- duplica texto y resultados parecidos; 

- consume más contexto al recuperar chunks vecinos; 

- puede requerir deduplicación posterior. 

“Más overlap” no significa automáticamente “mejor retrieval”. Es un hiperparámetro que debe evaluarse. 

## Recursive chunking simplificado 

El algoritmo recursive intenta respetar primero límites fuertes —secciones y párrafos— y utiliza límites menores solo cuando un bloque sigue siendo demasiado grande. 

###### LECTURA GUIADA 

PYTHONCopiar 

def split_recursive(text, separators): for sep in separators: if sep in text: parts = split(text, sep) return pack(parts, chunk_size, overlap) return fixed_size(text) 

# intenta preservar estructura antes de cortar 

Notebook: La notebook incluye la versión completa, casos límite y pruebas. 

#### Qué observar 

Primero intenta preservar separadores fuertes; solo baja a separadores más pequeños cuando una unidad sigue excediendo el tamaño permitido. 

Esta versión es deliberadamente didáctica. Bibliotecas especializadas agregan conteo por tokens, overlap, encabezados, offsets y separadores propios de cada formato. 

## Semantic chunking: concepto y criterio de uso 

###### Ampliación 

Si el tiempo de clase queda justo, profundizar implementación de semantic chunking puede quedar como extensión asincrónica. En vivo alcanza con comprender cuándo aporta valor y qué trade-off introduce. 

Una estrategia semántica típica: 

1. separa el texto en oraciones o pequeños bloques; 

2. genera un embedding para cada unidad; 

3. compara unidades contiguas; 

4. crea un corte cuando la similitud cae por debajo de un umbral; 

5. agrupa bloques respetando un tamaño máximo. 

LECTURA GUIADA PYTHONCopiar 

vectors = embed(sentences) for i in range(len(sentences) - 1): score = cosine(vectors[i], vectors[i + 1]) if score < boundary_threshold: 

start_new_chunk() 

Notebook: La notebook permite experimentar con el threshold y comparar costo/calidad contra estrategias determinísticas. 

No lo implementaremos como estrategia principal de la implementación de referencia. Antes deberíamos definir cómo separar oraciones, calibrar el umbral, limitar tamaños y comprobar que el costo adicional mejora resultados reales. 

- ⚠ Chunking semántico no corrige automáticamente documentos mal extraídos, tablas destruidas, encabezados repetidos ni contenido sin estructura. La calidad de ingesta sigue siendo determinante. 

## Experimento visual de chunking 

Tomá un documento de entre 1.500 y 3.000 palabras y compará: 

Cantidad de Tamaño ¿Corta ¿Duplica chunks promedio ideas? mucho? 

Configuración 

Fixed 500 / overlap 0 

Fixed 800 / overlap 120 



Recursive 800 

Inspeccioná manualmente el primer, un chunk intermedio y el último. Todavía no estamos evaluando recuperación: estamos verificando que la segmentación produzca unidades legibles y trazables. 

#### Frontera Clase 5 **→** Clase 6 

Hoy hacemos inspección cualitativa: ¿los chunks son legibles y recuperables? En la Clase 6 hacemos evaluación cuantitativa: Precision@k, Recall@k, latencia y dataset de evaluación. 

PARTE 3 

# Metadata, identidad y trazabilidad 

▾ 

Un resultado útil no puede devolver solamente texto. Debe permitir responder de dónde salió, qué documento lo contiene y cómo localizarlo. 

## Metadata mínima 

Para cada chunk conservaremos: 

|Campo|Propósito|
|---|---|
|`chunk_id`|Identificar un fragmento de forma estable|
|`document_id`|Agrupar fragmentos del mismo documento|
|`source`|Mostrar archivo, URL o sistema de origen|
|`page`|Localizar el contenido cuando existe paginación|
|`chunk_index`|Reconstruir el orden dentro del documento|
|`strategy`|Saber cómo se generó el fragmento|
|metadata de negocio|Filtrar por área, fecha, categoría o permisos|



CONSULTA 

“¿Cuál es la política de vacaciones de Argentina?” 

→ 

FILTRO PREVIO 

```
country = "AR"
```

La metadata reduce el universo antes del ranking vectorial. 

La metadata cumple tres funciones: 

- trazabilidad: explicar el origen de un resultado; 

- filtrado: restringir el universo antes de comparar vectores; 

- operación: actualizar o eliminar los chunks de un documento. 

## IDs estables 

Un identificador basado solo en posición puede cambiar si se agrega contenido al comienzo. Para prácticas simples alcanza `document_id:index` , pero un pipeline repetible puede incorporar una huella del contenido. 

LECTURA GUIADA 

PYTHONCopiar 

import hashlib 

def stable_document_id(source: str, text: str) -> str: payload = f"{source}\n{text}".encode("utf-8") return hashlib.sha256(payload).hexdigest()[:16] 

def stable_chunk_id(document_id: str, index: int, text: str) -> str: digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12] return f"{document_id}:{index}:{digest}" 

#### Qué observar en el fragmento 

Un ID estable permite reindexar sin duplicar y rastrear cada chunk hasta su documento de origen. 

Hay que decidir qué comportamiento queremos: 

- si cambia el texto, ¿debe cambiar el ID?; 

- si cambia solo metadata, ¿actualizamos o duplicamos?; 

- si desaparece un documento, ¿cómo eliminamos sus chunks?; 

- si reejecutamos la ingesta, ¿es idempotente? 

## Metadata útil, no indiscriminada 

No todo debe copiarse al vector store. Conservá campos que ayuden a filtrar, citar, operar o aplicar permisos. 

###### LECTURA GUIADA 

PYTHONCopiar 

document = Document( document_id="reglamento-becas-2026", source="documentos/reglamento_becas.md", page=None, text=".||", metadata={ "area": "becas", "year": 2026, "document_type": "reglamento", "language": "es", }, ) 

Qué observar en el fragmento 

La metadata debe habilitar filtros, trazabilidad y actualización; cada campo adicional tiene costo operativo. 

🚨 Metadata no equivale a autorización. Un filtro por área ayuda a restringir resultados, pero el control de acceso debe aplicarse antes y durante la recuperación mediante identidad y permisos confiables. 

## Separar texto, metadata y embedding 

###### LECTURA GUIADA 

Chunk de dominio ├── text .............. contenido que podrá leer el modelo ├── metadata .......... origen, filtros y trazabilidad └── embedding ......... representación numérica para búsqueda 



<!-- Start of picture text -->
TEXTCopiar<br><!-- End of picture text -->

El embedding puede regenerarse. El texto y su procedencia constituyen la evidencia que luego utilizará RAG. Si no podemos reconstruir esa relación, el índice pierde auditabilidad. 

## Manifiesto de indexación 

###### IDEA OPERACIONAL 

#### El índice también tiene versión. 

Modelo, dimensionalidad y política de chunking forman parte de la identidad lógica del índice. Cambiarlos puede exigir reindexar. 

Guardá junto al índice un pequeño manifiesto: 



<!-- Start of picture text -->
LECTURA GUIADA JSONCopiar<br>{<br>  "index_version": "2026-06-18-v1",<br><!-- End of picture text -->

- "embedding_model": "gemini-embedding-001", "embedding_dimensions": 768, "document_task_type": "RETRIEVAL_DOCUMENT", "query_task_type": "RETRIEVAL_QUERY", "chunk_strategy": "recursive", "chunk_size": 800, "created_at": "2026-06-18T00:00:00Z" } 

Este archivo hace visibles decisiones que de otro modo quedarían escondidas en el código. 

###### TRAZABILIDAD DEL CORPUS 

Cada documento tiene un document_id 

Cada fragmento tiene un chunk_id único 

Conservo source y chunk_index 

Conservo page cuando el formato la provee 

La metadata usa valores simples y filtrables 

Puedo eliminar o actualizar un documento completo 

Registro modelo, dimensiones y estrategia del índice 

ACTIVIDAD GRUPAL 

# Diseñar el retrieval antes de indexar 

▾ 

35–45 MINUTOS · EQUIPOS 

## Consigna: ¿cómo convertirían este documento en conocimiento recuperable? 

Todos los equipos reciben el mismo documento. Antes de ejecutar una sola línea de código, deben proponer una estrategia de chunking, metadata e identidad y justificarla a partir de las preguntas que esperan responder. 

DECISIÓN 1 

##### Unidad recuperable 

¿Qué debería devolver el retriever como evidencia autocontenida: párrafo, sección, procedimiento, artículo, tabla? 

DECISIÓN 2 

##### Chunking 

Elijan fixed-size, recursive o semantic. Propongan chunk size y overlap solo si tienen una razón concreta. 

DECISIÓN 3 

Trazabilidad 

Definan metadata e IDs estables. Piensen qué necesitarán para filtrar, actualizar, citar y depurar. 

5 min leer el documento 

15–20 min diseñar 

5 min crear 3 queries 

15 min puesta en común 

## Canvas de decisión del equipo 

_Las celdas amarillas son editables. Completen el canvas durante la actividad._ 

|Decisión|Propuesta del equipo|Justificación|
|---|---|---|
|Unidad de conocimiento|Ej.: sección / procedimiento|¿Qué debería poder responder sola?|
|Estrategia de chunking|Recursive / fixed / semantic|¿Qué estructura preserva?|
|Chunk size / overlap|—|¿Qué riesgo intenta reducir?|
|Metadata|source, section, version…|¿Para qué filtro o trazabilidad?|
|ID estable|—|¿Cómo soporta reindexación?|
|3 preguntas de prueba|1… 2… 3…|¿Qué fragmento debería recuperar?|



#### Regla del ejercicio 

No gana el equipo con el número “más técnico”. Gana la propuesta que pueda explicar qué unidad de conocimiento quiere recuperar y por qué sus decisiones ayudan a lograrlo. 

### 🔁 Continuidad con la Clase 6 

Guarden este canvas. En la próxima clase transformaremos estas decisiones en una hipótesis medible y veremos si realmente mejoran Precision@k, Recall@k y MRR. 

PARTE 4 Vector stores: qué son y por qué usamos Qdrant 

▾ 

## Antes de Qdrant: ¿qué problema resuelve una base vectorial? 

Una base tradicional responde muy bien preguntas como _id = 42_ , _fecha > X_ o _estado = activo_ . Una búsqueda semántica necesita otra operación: “dame los objetos cuyos vectores están más 

##### cerca de este vector de consulta”. 

Una base vectorial combina almacenamiento de vectores, índices de vecinos cercanos, 

metadata y APIs de consulta. No crea el embedding ni decide qué texto es relevante: organiza y 

##### busca eficientemente las representaciones que produce el modelo. 



<!-- Start of picture text -->
Texto / chunk<br>Embedding model<br>Vector + metadata<br>Vector store<br><!-- End of picture text -->

#### Dos responsabilidades distintas 

Modelo de embeddings: 

decide cómo representar significado. Vector store: 

persiste esas representaciones y encuentra vecinos cercanos de forma eficiente. Cambiar uno no equivale a cambiar el otro. 

## Qdrant en un minuto 

Qdrant organiza la información en collections. Dentro de ellas guarda points; cada point puede tener un identificador, uno o más vectores y un payload JSON con metadata. Esa combinación permite buscar por similitud y, al mismo tiempo, aplicar restricciones estructuradas. 

ID 

##### Identidad estable 

Permite actualizar o borrar el mismo objeto sin duplicarlo. 

Representación 

VECTOR 

Es el embedding que participa del ranking por similitud. 

###### PAYLOAD 

##### Contexto estructurado 

Texto, fuente, página, tenant, permisos o cualquier metadata útil para filtrar y citar. 

### 🧠 Modelo mental 

Qdrant no reemplaza al modelo de embeddings y tampoco reemplaza necesariamente a PostgreSQL. Es una pieza especializada en retrieval vectorial que puede convivir con la base transaccional de la aplicación. 

## ¿Qdrant, ChromaDB, Weaviate, Pinecone, pgvector o FAISS? 

|Opción|Qué es|Fortaleza típica|Cuándo la mir|
|---|---|---|---|
|Qdrant|Motor/base vectorial open<br>source + cloud|Vectores + payload, filtros,<br>búsqueda avanzada y camino<br>local→servicio|Retrieval de<br>de infraestru|
|ChromaDB|Infraestructura open source<br>para retrieval + cloud|Inicio muy simple; dense,<br>sparse/hybrid, full-text y<br>metadata|Prototipos, a<br>que prioriza<br>desarrollo|
|Weaviate|Base/plataforma de búsqueda<br>vectorial|Hybrid search BM25 + vector y<br>filtros como capacidades<br>centrales|Casos donde<br>son parte ce|
|Pinecone|Servicio vectorial<br>administrado/serverless|Menor carga operativa;<br>búsqueda dense/sparse e<br>híbrida|Cuando se p<br>gestionado y<br>infraestruct|
|||Datos relacionales y vectores|Cuando Post|
|pgvector|Extensión de PostgreSQL|en el mismo motor;<br>HNSW/IVFFlat|del sistema y<br>permiten|
|FAISS|Libreríade búsqueda vectorial|Algoritmos eficientes de<br>nearest-neighbor|Cuando nece<br>search pero<br>completo|



PREGUNTA 1 

##### ¿Quién opera la infraestructura? 

Self-hosted, cloud administrado o embedded/local cambian costo y responsabilidad operativa. 

PREGUNTA 2 

##### ¿Qué filtros y búsqueda necesito? 

Metadata, permisos, hybrid search y multitenancy pueden pesar más que el benchmark vectorial puro. 

###### PREGUNTA 3 

##### ¿Dónde viven mis datos? 

Si todo ya está en PostgreSQL, pgvector puede simplificar; si retrieval es central, un motor especializado puede ganar. 

#### ¿Por qué Qdrant en este curso? 

No porque sea universalmente “el mejor”, sino porque nos permite mantener un mismo contrato desde desarrollo local hasta despliegue como servicio, trabajar explícitamente con payload/metadata y evolucionar después hacia filtros y retrieval avanzado sin cambiar el dominio. 

Qdrant almacenará points: cada punto combina un identificador, un vector y un payload con texto y metadata. El objetivo no es acoplar la aplicación a su API, sino utilizarlo detrás del contrato `Retriever` que ya definimos. 

En las Clases 5 a 13 utilizaremos Qdrant Local Mode, persistido en disco y sin Docker. En la Clase 14 cambiaremos la configuración para conectarnos a Qdrant Server sin modificar el dominio ni las tools. 

## Dependencias y estructura 

Agregá al proyecto: 

LECTURA GUIADA TEXTCopiar qdrant-client=|1.18.0 google-genai pydantic>|2 LECTURA GUIADA BASHCopiar python -m pip install qdrant-client=|1.18.0 google-genai pydantic 

Estructura incremental: 



<!-- Start of picture text -->
LECTURA GUIADA TEXTCopiar<br>src/ai_agent_course/retrieval/<br>├── models.py       # dominio<br>├── chunking.py     # segmentación<br>├── embeddings.py   # adapter del modelo<br>├── base.py         # contratos<br>└── qdrant_store.py # adapter del vector store<br>data/qdrant/        # persistencia local<br>Notebook: la estructura completa del proyecto y los scripts de ingesta/búsqueda quedan allí.<br><!-- End of picture text -->

## Modelo mental: collection, point y payload 



<!-- Start of picture text -->
LECTURA GUIADA TEXTCopiar<br>Collection: course_documents_v1<br>└── Point<br>├── id → identidad estable<br>├── vector → embedding del chunk<br>└── payload → texto + source + page + metadata<br><!-- End of picture text -->

Qdrant acepta IDs enteros o UUID. Como nuestros `chunk_id` son identificadores legibles, los conservaremos en el payload y generaremos un UUID determinístico con `uuid5` . De esta forma, volver a ingerir el mismo chunk actualiza el punto en lugar de duplicarlo. 

## Contratos de embeddings y retrieval 

Creá `src/ai_agent_course/retrieval/base.py` : 

PYTHONCopiar 

###### LECTURA GUIADA 

from typing import Protocol, Sequence 

from .models import Chunk, SearchResult 

class Embedder(Protocol): @property def dimensions(self) -> int: . def embed_documents(self, texts: Sequence[str]) -> list[list[float]]: . def embed_query(self, text: str) -> list[float]: . 

class Retriever(Protocol): def index(self, chunks: Sequence[Chunk]) -> None: . 

def search( self, query: str, top_k: int = 5, filters: dict | None = None, ) -> list[SearchResult]: . 

El consumidor no necesita saber si debajo existe Qdrant, FAISS, pgvector o un servicio administrado. 

## Adaptador de Gemini Embeddings 

Creá `src/ai_agent_course/retrieval/embeddings.py` : 

###### LECTURA GUIADA 

PYTHONCopiar 

class GeminiEmbedder: def embed_documents(self, texts): return self._embed(texts, "RETRIEVAL_DOCUMENT") def embed_query(self, text): return self._embed([text], "RETRIEVAL_QUERY")[0] 

# provider, modelo y dimensión quedan encapsulados 

Notebook: La notebook conserva la implementación completa: configuración, normalización, validación de dimensión y manejo de errores. 

Qué observar 

El adaptador encapsula proveedor, modelo, dimensión y `task_type` . Como `gemini-embedding-001` no normaliza automáticamente las salidas reducidas, el adaptador normaliza los vectores de 768 dimensiones antes de utilizarlos. El resto de la aplicación consume el contrato `Embedder` . 

_INFO: Para corpus grandes, la ingesta debe dividirse en batches respetando los límites del provider. Batch processing, caché y reintentos específicos de embeddings se profundizarán en la Clase 6._ 

## Implementación con Qdrant Local Mode 

Creá `src/ai_agent_course/retrieval/qdrant_store.py` : 

LECTURA GUIADA PYTHONCopiar 

class QdrantRetriever: def index(self, chunks): 

vectors = self.embedder.embed_documents([c.text for c in chunks]) self.client.upsert(.||) 

def search(self, query, top_k=5, filters=None): 

q = self.embedder.embed_query(query) points = self.client.query_points(query=q, limit=top_k, .||) return to_search_results(points) 

Notebook: La notebook implementa creación/validación de collection, UUIDs determinísticos, payloads, filtros y traducción a SearchResult. 

#### Lectura guiada 

No hace falta memorizar la API de Qdrant. Mirá cuatro decisiones: crear la collection con la dimensión correcta 

, generar IDs determinísticos, hacer `upsert` y traducir resultados de Qdrant a `SearchResult` . 

Con distancia coseno, Qdrant devuelve un score de similitud ordenado de mayor a menor. Sigue sin ser una probabilidad: un score alto indica cercanía vectorial, no verdad ni suficiencia de evidencia. 

#### Vector DB **≠** verdad 

El store devuelve vecinos según una métrica. Que un chunk esté primero solo significa que quedó mejor rankeado entre los candidatos consultados. La pregunta “¿era realmente evidencia relevante?” se responde con un dataset de evaluación en la Clase 6. 

## Filtros por payload 

###### LECTURA GUIADA 

PYTHONCopiar 

results = retriever.search( query="¿Cuál es el plazo de presentación?", top_k=3, filters={"area": "becas"}, ) 

El filtro reduce el universo autorizado antes de rankear. Es útil cuando una consulta debe limitarse a un área, período, tipo documental, estado o tenant. 

## Criterio de elección: tecnología por requisitos 

###### Ampliación 

No hace falta memorizar APIs ni declarar un ganador. Lo importante es distinguir motor especializado, servicio administrado, extensión relacional y librería , y entender qué trade-off resuelve cada opción. 

El contrato `Retriever` es justamente la protección arquitectónica frente a esta decisión: el consumidor pide _buscar evidencia_ ; el adaptador traduce esa intención a Qdrant, ChromaDB, pgvector u otra implementación. 

###### Apéndice técnico — compatibilidad y ciclo de vida de Qdrant 

Apéndice técnico — compatibilidad y ciclo de vida de Qdrant La configuración compartida El adaptador valida Si la inicialización falla resuelve collection, dimensión, dimensión, distancia después de crear el opiarLECTUR GUIADA distancia, modelo e Cosine, modelo y cliente, el adaptador try: index_version. La configuración versión lógica. Una cierra únicamente el compartida debe declarar una collection cliente que posee. versión lógica del índice y el incompatible no se También expone close() exce modelo de embeddings activo. borra y context manager. automáticamente. 

▾ 

Caso guiado — Corpus propio y búsqueda semántica 

PARTE 5 

El objetivo es ingerir archivos de texto o Markdown del proyecto de cada estudiante. La carga de PDF y formatos complejos se incorporará en la Clase 6. 

## Paso 1 — Preparar el corpus 

Guardá entre tres y cinco archivos `.txt` o `.md` en `clase05/corpus/` . Cada documento debería tener un tema identificable y suficiente extensión para generar varios chunks. 

Ejemplos: 

- reglamento de becas; 

- preguntas frecuentes de soporte; 

- políticas de devolución; 

- documentación de un producto; 

- apuntes de una materia. 

No utilices información personal, confidencial ni material que no puedas enviar al proveedor elegido. 

## Paso 2 — Cargar documentos 

Creá `clase05/ingest.py` : 

LECTURA GUIADA PYTHONCopiar documents = load_documents("clase05/corpus") chunks = chunker.split(documents) retriever.index(chunks) print(len(documents), "documentos") print(len(chunks), "chunks") 

Notebook: La notebook incluye loaders, manejo de errores, batching e inspección de metadata. 

Ejecutá: 

LECTURA GUIADA BASHCopiar python clase05/ingest.py 

El uso de `upsert` permite repetir la ingesta sin duplicar chunks que conservan el mismo ID. 

## Paso 3 — Buscar e inspeccionar 

Creá `clase05/search.py` : 

LECTURA GUIADA PYTHONCopiar 

results = retriever.search( "¿Cuál es el plazo de presentación?", top_k=5, ) 

for r in results: 

print(r.score, r.source, r.page, r.text[:120]) 

Notebook: La notebook permite repetir consultas y comparar resultados con distintas configuraciones. 

Probá al menos: 

1. una consulta con palabras exactas del documento; 

2. una paráfrasis sin compartir términos principales; 

3. una consulta ambigua; 

4. una consulta que el corpus no puede responder; 

5. una consulta filtrada por metadata. 

## Paso 4 — Comparar chunking 

Creá dos colecciones separadas para no mezclar configuraciones: 



<!-- Start of picture text -->
LECTURA GUIADA PYTHONCopiar<br>fixed_retriever = QdrantRetriever(<br>embedder,<br>collection_name="course_fixed_800_120",<br>)<br>recursive_retriever = QdrantRetriever(<br>embedder,<br>collection_name="course_recursive_800",<br>)<br><!-- End of picture text -->

Indexá el mismo corpus con: 

- fixed-size de 800 caracteres y overlap de 120; 

recursive de 800 caracteres. 

Para cinco consultas, registrá: 



<!-- Start of picture text -->
Consulta Mejor resultado fixed Mejor resultado recursive ¿Cuál aporta mejor contexto?<br>1<br>2<br>3<br>4<br>5<br><!-- End of picture text -->

No alcanza con comparar score: leé el texto recuperado y justificá si contiene la evidencia necesaria. 

## Paso 5 — Notebook derivable 

La práctica puede trasladarse a Jupyter en estas celdas: 

1. instalación e imports; 

2. configuración del cliente; 

3. definición de `Document` , `Chunk` y `SearchResult` ; 

4. funciones de chunking; 

5. inspección de chunks; 

6. `GeminiEmbedder` ; 

7. `QdrantRetriever` con una ruta temporal; 

8. indexación; 

9. búsqueda interactiva; 

10. comparación de estrategias; 

11. conclusiones. 

En una notebook conviene utilizar una colección con nombre único o eliminarla deliberadamente antes de repetir el experimento para evitar mezclar configuraciones. 

## Desafío integrador 

Extender El caso guiado para que: 

- acepte `chunk_size` y estrategia desde configuración; 

- genere un manifiesto de indexación; 

- permita filtrar por al menos un campo de negocio; 

- muestre source, page, score y metadata; 

rechace consultas vacías; 

permita reindexar sin duplicar chunks; 

incluya una función para eliminar todos los chunks de un `document_id` . 

No agregues generación de respuestas con un LLM. En esta clase el producto es el componente de recuperación; RAG comienza en la Clase 7. 

## Criterios de éxito 

ENTREGABLE DE LA CLASE 5 

- Puedo explicar qué representa un embedding 

Distingo similitud de distancia No interpreto el score como probabilidad Distingo embeddings de documentos y consultas Comparé fixed-size y recursive chunking Justifiqué tamaño y overlap elegidos Cada chunk conserva document_id, source e índice Conservo page cuando el origen la ofrece El índice registra modelo, dimensión y estrategia Qdrant persiste la colección localmente La aplicación utiliza el contrato Retriever La búsqueda devuelve texto, score, documento, página y metadata 

Puedo filtrar resultados por metadata La ingesta repetida no duplica los mismos IDs 

## Tarea asincrónica 

Entregar en el repositorio personal: 

1. corpus propio de tres a cinco documentos no sensibles; 

2. modelos `Document` , `Chunk` y `SearchResult` ; 

3. fixed-size y recursive chunking; 

4. tabla de inspección de ambas estrategias; 

5. `GeminiEmbedder` detrás del contrato `Embedder` ; 

6. `QdrantRetriever` persistente; 

7. manifiesto del índice; 

8. cinco consultas con resultados y observaciones; 

9. al menos una búsqueda con filtro de metadata; 

10. decisión justificada de configuración inicial. 

Este entregable será el punto de partida de la evaluación de retrieval de la Clase 6. 

## Preguntas frecuentes 

|¿Un embedding contiene el texto original?||▾|
|---|---|---|
|¿Mayor dimensionalidad siempre significa mejor|i  calidad?|▾|
|¿Por qué no usar un documento completo como un|único chunk?|▾|
|¿Cuánto overlap debo utilizar?||▾|
|¿Semantic chunking es siempre superior?||▾|
|¿Qdrant genera embeddings automáticamente?||▾|
|¿Por qué no implementamos FAISS también?||▾|
|¿Ya construimos un RAG?||▾|
|¿Cómo sabemos si los resultados son buenos?||▾|
|¿Este material puede convertirse en notebook?||▾|
|RECURSOS<br>Para profundizar||▾|
|DOCUMENTACIÓN OFICIAL · GOOGLE|DOCUMENTACIÓN OFICIAL · GOOGLE||
|Embeddings en Gemini API|Google Gen AI SDK para Python||



Guía de generación de embeddings, tipos de tarea, dimensionalidad y casos de recuperación. 

Referencia actual del cliente Python y del método embed_content. 

Oficial Python SDK 

Oficial Embeddings Gemini 

Ir al recurso **→** 

Ir al recurso **→** 

DOCUMENTACIÓN OFICIAL · QDRANT 

##### Qdrant Documentation 

Colecciones, persistencia, consultas, metadata, filtros y operaciones de indexación. 

Oficial Vector Store Qdrant 

DOCUMENTACIÓN OFICIAL · META RESEARCH 

##### FAISS 

Biblioteca para búsqueda eficiente y clustering de vectores densos, presentada como alternativa conceptual. 

Vector Search FAISS Referencia 

Ir al recurso **→** 

Ir al recurso **→** 

DOCUMENTACIÓN OFICIAL · PYDANTIC 

##### Pydantic Models 

Modelos tipados y validación utilizados para documentos, chunks y resultados de búsqueda. 

Python Validación Modelos 

Ir al recurso **→** 

# Cierre 

CIERRE 

1 

#### Representar 

Los embeddings permiten comparar significado, pero su score no es una probabilidad ni reemplaza la evaluación. 

2 

#### Segmentar 

Chunk size, estructura y overlap determinan qué unidad puede recuperarse y cuánto contexto conserva. 

▾ 

3 

#### Trazar 

Texto, IDs y metadata conectan cada vector con una fuente verificable; el Retriever desacopla Qdrant y prepara evaluación, RAG y futuras tools. 

ITBA Educación Ejecutiva · AI Agent Developer Clase 5 de 16 · AI Agent Developer 

