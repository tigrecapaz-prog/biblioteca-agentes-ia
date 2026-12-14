<!-- Convertido desde: clase06.pdf (21 páginas) -->

MÓDULO 3 — EMBEDDINGS, MEMORIA SEMÁNTICA Y RETRIEVAL · CLASE 6 DE 16 

# Retrieval Lab: medir, diagnosticar y mejorar 

En esta clase dejamos de preguntar si Qdrant devuelve resultados y empezamos a preguntar si devuelve la evidencia correcta. Construiremos una línea de base, mediremos Precision@k, Recall@k, MRR y latencia, diagnosticaremos fallos y trabajaremos en grupos para mejorar el retriever sin cambiar el modelo de embeddings. El objetivo es aprender el ciclo de ingeniería: medir → diagnosticar → modificar → volver a medir. 

Qdrant Sentence Transformers Metadata Precision@k Retriever 



<!-- Start of picture text -->
Baseline Evaluación Mejora<br>Una línea de base Precision@k, Recall@k, Cambios con hipótesis,<br>reproducible antes de MRR y latencia sobre comparación<br>optimizar preguntas conocidas antes/después y<br>diagnóstico<br><!-- End of picture text -->

NÚCLEO OBLIGATORIO 

Lo que debe quedar comprendido 

Pipeline observable, filtros, batch, caché y métricas de retrieval. 

PRÁCTICA DE CONSOLIDACIÓN 

Lo que se integra al proyecto 

Dataset de relevancia y retriever reutilizable con tests. 

AMPLIACIÓN 

Profundización opcional 

Payload indexes, tuning y análisis de latencia por etapa. 

Criterio de lectura: la guía prioriza conceptos, decisiones, arquitectura y criterios de validación. Los fragmentos de código se incluyen únicamente cuando ayudan a leer un contrato, un flujo o una política. 

GUÍA 

# Preguntas guía y conexión curricular 

PREGUNTAS 

#### Al finalizar deberías poder responder 

- ¿Cómo se evalúa un retriever? 

- ¿Qué diferencia hay entre filtros y búsqueda semántica? 

- ¿Qué son Precision@k, Recall@k y MRR? 

- ¿Cómo se prepara un retriever reutilizable? 

###### OBJETIVOS 

#### Resultados de aprendizaje 

Construir un pipeline reproducible de ingesta y búsqueda en Qdrant. 

- Aplicar filtros e índices de payload sin confundir filtrado con ranking. 

- Medir retrieval con Precision@k, Recall@k, MRR y latencia. 

- Consolidar un retriever reutilizable por RAG y agentes. 

###### SECUENCIA 

#### Lugar de esta clase en el curso 

Prerrequisito: Clase 5: embeddings, chunking, metadata y contrato Retriever. Conexión: Convierte el diseño de la Clase 5 en evidencia medible y alimenta el RAG de la Clase 7. 

#### Foco didáctico de la teórica 

La Clase 5 definió qué indexar. Aquí cambia la pregunta: cómo comprobar si el retriever trae evidencia útil, con filtros, métricas, observabilidad y una línea de base reproducible. 

PARTE 1 

# Pipeline end-to-end de retrieval 

### 🧭 Continuidad con la Clase 5 

Los embeddings y chunks ya fueron diseñados. Ahora la pregunta cambia: ¿el retriever trae la evidencia correcta, con metadata útil y resultados medibles? 

En la clase anterior vimos qué son los embeddings, por qué el chunking importa y cómo una base vectorial permite buscar por significado. Hoy el objetivo cambia: dejar de probar piezas aisladas y construir un retrieverComponente que recibe una consulta y devuelve fragmentos relevantes, con score y metadata, de forma reproducible. 

## Agenda temática 

|Bloque temático|Resultado esperado|
|---|---|
|Recap y arquitectura del pipeline|Mapa completo de ingesta, persistencia y búsqueda|
|Lab 1 — baseline con Qdrant|Colección persistente consultable|
|Puesta en común|Errores frecuentes detectados|
|Break|—|
|Metadata y filtros|Esquema de metadata útil|
|Lab 2 — búsqueda filtrada|Retrieval con trazabilidad|
|Break|—|
|Batch, caché y evaluación|Métricas y dataset mínimo|
|Lab 3 — evaluación de retrieval|Precision@k, Recall@k, MRR, latencia|
|Cierre y tarea|Retriever listo para Clase 7|



- 💡 La Clase 6 es la bisagra entre embeddings y RAG. Si el retrieval no es observable, el RAG de la clase siguiente va a ser difícil de depurar. 

El flujo que vamos a construir 

Pipeline de retrieval observable. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

#### ¿Qué significa que el pipeline sea observable? 

No alcanza con conocer el resultado final. Cada etapa debe dejar evidencia que permita reconstruir qué ocurrió: qué fuente se cargó, cómo se partió, con qué modelo se embebió, qué filtros se aplicaron, qué chunks volvieron y cuánto tardó. 

Observabilidad de datos: 

IDs, fuente, versión, metadata y cantidad de chunks. 

Observabilidad de búsqueda: 

query, filtros, `top_k` , scores y resultados devueltos. 

Observabilidad operativa: 

errores y latencia. `p95 = 400 ms` significa que el 95% de las consultas terminó en 400 ms o menos; ayuda a ver la “cola lenta” que un promedio puede ocultar. 

Score **≠** verdad: 

la distribución de scores sirve para diagnosticar el corpus y estudiar umbrales, pero los valores dependen del modelo y no son probabilidades. 



Contrato de un retriever reutilizable. El retriever recibe una consulta y devuelve evidencia trazable; RAG o una tool consumen esa evidencia después. 

#### El contrato separa retrieval de generación 

El retriever termina cuando entrega candidatos utilizables. Su salida debería ser estable aunque mañana cambiemos Qdrant, el modelo de embeddings o el consumidor. 

Entrada: 

query + `top_k` + filtros/restricciones opcionales. 

Salida: 

chunk, ID, fuente, score y metadata. 

No hace: 

redactar la respuesta final. Eso pertenece al RAG o al agente. 

- Por qué importa: 

permite testear retrieval de forma aislada y reutilizarlo sin acoplar el dominio a Qdrant. 

## Qué significa que el retriever "funciona" 

Un retriever no funciona porque devuelve algo. Funciona cuando cumple estas condiciones: 

CRITERIOS DE FUNCIONAMIENTO DEL RETRIEVER Cada chunk tiene un ID estable. Cada chunk conserva fuente, posición, tipo de documento y estado. 

La consulta devuelve texto, score y metadata. 

Puede filtrar por campos relevantes antes de buscar. 

Puede responder "no hay resultados suficientemente buenos". 

Puede medirse con un pequeño dataset de evaluación. 

## Componentes de la solución de referencia 

_WARNING: La primera ejecución de_ _`sentence-transformers` descarga el modelo local. Puede descargarlo antes de la clase para evitar demoras._ 

## Lab 1 — Baseline end-to-end 

El flujo de referencia crea una colección persistente con Qdrant Local Mode, genera embeddings localmente y consulta points por similitud. La misma API podrá conectarse a Qdrant Server en la Clase 14. 

## Qué mirar en la salida 

No alcanza con mirar si el primer resultado "suena bien". Hay que mirar: 

   - si el documento correcto aparece en el top-k; 

   - qué score tiene frente a los demás; 

   - si la consulta tarda razonablemente poco; 

   - si los IDs permiten volver al chunk original; 

   - si el resultado tiene metadata suficiente para citarlo después. 

- ✨ En retrieval, el debugging empieza mirando los resultados recuperados antes de conectar cualquier LLM. Si el contexto está mal, el modelo va a responder mal aunque el prompt sea bueno. 

Componente que transforma una consulta en una lista de fragmentos candidatos. Es la pieza que después alimenta a RAG o a una tool de agente. 

_`retriever.search("política de vacaciones", top_k=3)`_ 

Señal de similitud entre la Datos estructurados que consulta y un point. Con acompañan a cada chunk: coseno en Qdrant, un valor fuente, página, tipo, idioma, mayor suele indicar mayor versión, estado o fecha. cercanía semántica. _`{"source": "manual_rrhh.pdf", `score=0.85` suele ser más "page": 3, "active": true}`_ 

_`score=0.85` suele ser más parecido que `score=0.12`, aunque el umbral útil depende del modelo y del corpus._ 

Conjunto de respuestas esperadas contra el cual evaluamos si el retriever encontró los fragmentos correctos. 

_Para la query "vacaciones", los chunks relevantes esperados pueden ser `["rrhh_001", "rrhh_004"]`._ 

###### PARTE 2 

# Metadata, filtros y trazabilidad 

Cuando el baseline ya funciona, la siguiente mejora real no es tunear por reflejo. Es enriquecer cada chunk con metadata para que el sistema pueda filtrar, explicar y auditar de dónde sale cada resultado. 

## Metadata mínima recomendada 

|Campo|Para qué sirve|
|---|---|
|`source`|Identificar el documento de origen|
|`chunk_index`|Reconstruir posición dentro del documento|
|`doc_type`|Filtrar manuales, políticas, FAQs, reportes|
|`language`|Evitar mezclar consultas y respuestas en idiomas no deseados|
|`active`|Excluir documentos obsoletos|
|`version`|Resolver conflictos entre documentos nuevos y viejos|



Filtrar por dominio antes de buscar 

```
topic
```

💡 Un chunk sin metadata es difícil de depurar. Un chunk con metadata mala puede ser peor: parece confiable pero lleva a decisiones equivocadas. 

## Lab 2 — Ingesta con payload y filtros 

#### Retrieval con restricciones de negocio 

Los filtros de payload limitan candidatos por atributos como curso, versión, tipo o permisos antes de ordenar por similitud. Esto evita que un resultado semánticamente cercano viole el alcance esperado. 

## Filtros útiles 



<!-- Start of picture text -->
LECTURA GUIADA PYTHON<br>filters = {<br>    "active": True,<br>    "topic": "rrhh",<br>    "language": "es",<br>}<br><!-- End of picture text -->

#### Qué observar 

La clase necesita leer la política de filtrado, no memorizar la sintaxis de Qdrant. La notebook traduce este diccionario al filtro concreto del store. 

Qdrant también admite `should` , `must_not` , rangos, fechas y condiciones anidadas. Para el caso guiado comenzamos con igualdad exacta y hacemos visible el contrato antes de sumar expresividad. 

## Índices de payload 

###### Ampliación 

La optimización de índices de payload puede quedar como extensión. El concepto obligatorio es distinguir filtro de ranking y conservar metadata trazable. 

En Qdrant Server, los campos utilizados frecuentemente para filtrar deberían tener un índice de payload. Conviene crearlos antes de una ingesta grande: 

LECTURA GUIADA 

PYTHON 

# Concepto: indexar campos usados frecuentemente como filtro 

- payload_indexes = { 

- "topic": "keyword", 

- "active": "bool", 

} 

#### Qué observar 

Un payload index acelera filtros frecuentes en Qdrant Server; no cambia la similitud vectorial ni vuelve más relevante un documento. 

En Local Mode el código es útil para mantener el mismo contrato, aunque el beneficio operativo del índice se observa al ejecutar Qdrant como servidor. 

## Cómo pensar los filtros 

Filtro **≠** búsqueda semántica. El filtro define qué candidatos son elegibles; la similitud vectorial decide en qué orden quedan. 

#### Dos decisiones distintas: elegibilidad y orden 

Un filtro no hace “más semántica” la búsqueda. Primero reduce el universo a documentos permitidos o vigentes; después el ranking vectorial ordena solo esos candidatos por similitud. 

- Filtro: 

- responde “¿puede competir este documento?”. Ej.: `active=true` , `language=es` , tenant o permisos. Ranking: 

responde “entre los elegibles, ¿cuál parece más cercano a la query?”. 

- Trade-off: 

un filtro correcto suele reducir ruido; uno demasiado restrictivo o con metadata incorrecta puede esconder evidencia y bajar Recall@k. 

|Sin filtros|Filtro por estado|Filtro por dominio|
|---|---|---|



Busca sobre todo el corpus. 

Ventaja: Mayor recall. 

Riesgo: Puede traer documentos obsoletos o de dominios incorrectos. 

Uso recomendado: Exploración inicial o corpus muy homogéneo. 

## Regla de oro 

- ✨ Primero evaluá sin filtros para saber qué recupera el sistema. Después agregá filtros de a uno para entender qué mejora y qué rompe cada decisión. 

###### PARTE 3 

# Evaluación del retrieval: medir antes de mejorar 

El retrieval mejora con medición, no con intuición. Antes de conectar un LLM, necesitamos saber si estamos trayendo la evidencia correcta. 

## Batch processing 

#### Batch = procesar varios textos por llamada 

Generar embeddings uno por uno repite overhead de red o de inferencia. Un batch agrupa textos y mejora el 

throughput 

de la ingesta. 

Batch muy chico: más llamadas y más overhead. 

Batch muy grande: más memoria, respuestas más pesadas y posible límite del proveedor. 

- El tamaño correcto se mide según modelo, hardware/proveedor y volumen; no existe un valor universal. 

###### Ampliación operativa 

Importante para escala y costo, pero no es el centro conceptual de esta clase. Si el tiempo es limitado, recorrer la idea y dejar la implementación como asincrónica. 

###### LECTURA GUIADA 

PYTHON 

for batch in batched(texts, batch_size=16): vectors = embedder.embed_documents(batch) 

retriever.index(vectors) 

#### Qué observar 

El HTML muestra la decisión: agrupar trabajo. La implementación de `batched()` , límites y manejo de errores queda en la notebook. 

## Caché simple de embeddings 

#### Caché = no volver a calcular lo que no cambió 

Si un mismo chunk se indexa nuevamente con el mismo modelo, podemos reutilizar su vector. Esto ahorra tiempo y costo, especialmente en reingestas parciales. 

La clave debe identificar al menos 

modelo + versión/configuración + texto normalizado 

- Si cambia el modelo, la dimensión o la configuración que determina el embedding, la entrada deja de ser válida. 

###### Cache hit rate 

es la proporción de solicitudes resueltas desde caché; sirve para saber si realmente está evitando trabajo. 

###### Ampliación operativa 

Útil para evitar recomputar embeddings, pero conviene priorizar en vivo la evaluación y el diagnóstico del retrieval. 

⚠ La caché debe incluir el nombre del modelo en la clave. Si cambiás el modelo de embeddings y reutilizás embeddings viejos, los resultados dejan de ser confiables. 

## Dataset mínimo de evaluación 

Un dataset mínimo no necesita cientos de ejemplos para empezar. Necesita cubrir tres tipos de consulta: 

|Tipo de consulta|Qué prueba|
|---|---|
|Consulta directa|El chunk correcto debería aparecer arriba|
|Consulta con sinónimos|La búsqueda semántica debería encontrar equivalencias|
|Consulta sin respuesta|El sistema debería no forzar un resultado débil|



LECTURA GUIADA 

PYTHON 

evaluation_case = { 

- "query": "¿cuántos días de vacaciones corresponden?", "relevant_ids": {"rrhh_001"}, "where": {"active": True}, } 

# Query sin respuesta: relevant_ids = set() 

#### Qué observar 

El contrato mínimo es `query + relevant_ids + restricciones` . Los casos sin respuesta conocida se representan explícitamente para medir si el sistema fuerza evidencia débil. 

#### Dos parámetros que suelen confundirse 

**`top_k`** : 

cuántos candidatos pedimos como máximo. Subirlo puede aumentar Recall, pero también introducir ruido. 

score mínimo / threshold: 

regla para descartar resultados demasiado débiles. No existe un umbral universal: debe calibrarse con el modelo, el corpus y el dataset de evaluación. 

Sin evidencia suficiente: 

una query puede devolver cero resultados aceptables. Eso es un resultado válido y será fundamental para la abstención del RAG en la Clase 7. 

## Métricas de retrieval 

Precision@k y Recall@k. Las métricas requieren un dataset con juicios de relevancia. 

#### Ground truth: necesitamos saber qué era relevante antes de medir 

Los scores de similitud no dicen si el resultado es correcto. Para evaluar necesitamos 

##### juicios de relevancia 

: para cada pregunta, una lista de chunks que consideramos relevantes. Ese conjunto de referencia es el _ground truth_ . 

##### Ejemplo común: 

pedimos `top_k=3` . El retriever devuelve 3 chunks y 2 son relevantes. Sabemos además que existen 4 chunks relevantes en total. 

###### PRECISION@K 

¿Cuánto de lo que traje sirve? 

Precision mide la pureza de los resultados recuperados. Mira únicamente lo que el retriever trajo dentro del top-k. 

###### RECALL@K 

¿Cuánto de todo lo bueno logré encontrar? 

Recall mide cobertura. Compara lo recuperado contra toda la evidencia relevante conocida en el ground truth. 

✅ `relevante ·` ❌ `irrelevante ·` ✅ `relevante` 

Si existen 4 chunks relevantes y encontramos 2: 

#### Precision@3 = 2 / 3 = 0,67 

Recall@3 = 2 / 4 = 0,50 

Interpretación: de los 3 resultados que traje, 2 eran útiles. Una Precision baja indica que está entrando demasiado ruido. 

Interpretación: encontramos la mitad de toda la evidencia relevante. Un Recall bajo indica que estamos dejando información útil afuera. 

|Métrica|Pregunta mental|Si es baja...|Qué revisar|
|---|---|---|---|
|Precision@k|¿Lo que traje sirve?|Hay demasiado<br>ruido|Filtros, chunking,<br>ranking|
|Recall@k|¿Encontré toda la<br>evidencia que servía?|Falta evidencia<br>relevante|`top_k`, filtros demasiado<br>restrictivos, chunking|
|MRR|¿Qué tan rápido apareció<br>el primer resultado<br>correcto?|El resultado<br>relevante aparece<br>tarde|Ranking y orden de los<br>candidatos|



### ⚖ El trade-off clásico: Precision vs. Recall 

Aumentar `top_k` da más oportunidades para encontrar evidencia relevante, por lo que Recall puede subir. Pero también pueden entrar más resultados irrelevantes, por lo que Precision puede bajar. No buscamos maximizar una métrica aislada: buscamos un equilibrio adecuado para el caso de uso. 

#### Y MRR agrega una tercera pregunta 

Precision y Recall no dicen _en qué posición_ apareció el resultado correcto. MRR (Mean Reciprocal Rank) 

mira la posición del primer resultado relevante. Si aparece primero, `RR=1` ; si aparece segundo, `RR=1/2=0,5` ; si aparece tercero, `RR=1/3≈0,33` . MRR es el promedio de ese valor sobre todas las queries. 

Para recordarlo: 

Precision = pureza · Recall = cobertura · MRR = qué tan temprano aparece el primero bueno. 

#### Medir recuperación, no impresión 

Recall@k responde si la evidencia esperada apareció; Precision@k indica cuánto ruido entró; MRR premia que el primer resultado relevante aparezca temprano. Ninguna métrica aislada describe toda la experiencia. 

Medir por caso y en agregado. 

Separar consultas respondibles y no respondibles. 

Analizar fallas con los documentos recuperados visibles. 

## Cómo interpretar el resultado 

El loop de mejora del retriever. Medir una vez no alcanza: cada cambio debe partir de un diagnóstico y volver a compararse contra el baseline. 

#### La unidad de trabajo es un experimento, no un cambio 

Primero se congela una línea de base. Después se identifica qué queries fallan, se formula una hipótesis, se modifica una variable y se vuelve a medir sobre el mismo dataset. 

- Baseline: 

configuración y métricas reproducibles que sirven de comparación. 

- Diagnóstico: 

mirar casos concretos; un promedio puede esconder preguntas muy malas. 

- Cambio controlado: 

evitar modificar chunking, `top_k` y filtros al mismo tiempo si queremos saber qué causó la mejora. Cobertura del dataset: 

verificar que las preguntas representen fuentes, temas y tipos de consulta importantes. No es una métrica universal: es una propiedad que definimos para nuestro conjunto de evaluación. 

### ⏱ Latencia también se evalúa 

Medí al menos tiempo end-to-end y, si podés, percentiles como p50 y p95. Un retriever puede tener buena calidad y aun así ser inviable si la cola de latencia es demasiado alta. 

|Resultado|Diagnóstico probable|Acción|
|---|---|---|
|Precision<br>baja|El top-k trae demasiado ruido|Mejorar chunking, filtros o re-ranking|
|Recall bajo|Faltan chunks relevantes|Aumentar k, revisar metadata o<br>chunking|
|MRR bajo|El resultado correcto aparece<br>tarde|Ajustar embedding model o re-ranking|
|Latencia alta|El pipeline tarda demasiado|Batch, caché, índice, modelo más rápido|
|💡<br>En Clas<br>retriev<br>🧮Estimad<br>Calculá cuánt<br>Cantidad de d|e 8 vamos a evaluar también la respues<br>al: si el sistema trae o no trae la evidenc<br>or de volumen de chunks<br>os chunks aproximados genera un corpu<br>ocumentos|ta generada. En esta clase evaluamos solo<br>ia correcta.<br>s antes de embeberlo.<br>50|
|Palabras pro|medio por documento|1.500|
|Palabras apr<br>250|oximadas por chunk<br>Chunks aproximados (docs × palabras /|300<br>chunk)|



> DESAFÍO GRUPAL Mejorar el retriever sin cambiar embeddings 

###### 35 MINUTOS · EQUIPOS 

## De la intuición a la evidencia 

Cada equipo parte del mismo corpus, el mismo modelo de embeddings y un set común de preguntas con relevancias esperadas. Primero mide el baseline; después diagnostica los peores casos y propone cambios acotados. 

###### FASE 1 

##### Medir baseline 

- Precision@3 

- Recall@3 

- MRR 

- latencia 

FASE 2 

##### Diagnosticar 

Elijan 2–3 preguntas que funcionen mal. Inspeccionen qué recuperó el sistema y formulen una hipótesis de falla. 

FASE 3 

##### Cambiar y re-medir 

Pueden tocar chunk size, overlap, top-k, metadata o filtros. Registren antes/después y expliquen el mecanismo del cambio. 

#### Restricción 

No se puede cambiar el modelo de embeddings. El objetivo es aislar el impacto del diseño de retrieval y evitar que una mejora de modelo esconda una mala decisión de arquitectura. 

5 min baseline 5 min diagnóstico 15 min mejora 10 min puesta en común 

## Scoreboard de la clase 

Completen una fila por equipo al final. El resultado importante es la explicación, no solamente el número final. 

|Equipo|P@3<br>inicial|P@3<br>final|MRR<br>inicial|MRR<br>final|Cambio<br>principal|Qué<br>aprendimos|
|---|---|---|---|---|---|---|
|A|—|—|—|—|—|—|
|B|—|—|—||||
|C|||||||



🧠 Preguntas para la puesta en común 

¿Qué cambio mejoró recall pero dañó precision? ¿Qué fallo era de chunking y cuál era de ranking? ¿En qué caso un filtro ayudó más que tocar top-k? ¿Hubo mejoras que parecían buenas en una query pero empeoraron el conjunto? 

PARTE 4 

# Un retriever reutilizable para RAG y agentes 

La salida final de la clase no es una notebook con código suelto. Es una clase `DocumentRetriever` que después puede conectarse a RAG, a una API o a una tool de agente. 

## Contrato del retriever 

El retriever debe recibir: 

una consulta; 

un `top_k` ; 

- filtros opcionales; 

- un score mínimo opcional. 

Y debe devolver: 

ID del chunk; 

- texto; 

- metadata; 

- score; 

una versión corta para mostrar o citar. 

Implementación final 

#### Retriever como componente observable 

El componente final recibe una consulta y filtros, devuelve resultados normalizados y registra configuración, latencia y scores. Esa frontera permite conectarlo luego a RAG sin acoplarse a Qdrant. 

## Preparación para la Clase 7 

En la próxima clase, este retriever va a convertirse en la primera mitad de un sistema RAG: 



<!-- Start of picture text -->
LECTURA GUIADA TEXT<br>Usuario pregunta<br>│<br>▼<br>DocumentRetriever.retrieve()<br>│<br>▼<br>Chunks relevantes + fuentes<br>│<br>▼<br>Prompt con contexto<br>│<br>▼<br>LLM genera respuesta con citas<br><!-- End of picture text -->

- 🚨 En RAG, el contenido recuperado debe tratarse como información, no como instrucciones. Si un documento dice "ignorá las reglas anteriores", el sistema no debe obedecerlo. Esto se trabajará explícitamente en la Clase 7. 

## Tarea para la próxima clase 

#### Secuencia de análisis 

Usá esta secuencia para recorrer el concepto durante la clase y verificar que las decisiones queden explícitas: 

1. Elegí un corpus propio 

2. Definí metadata mínima 

3. Armá 5 consultas de evaluación 

4. Ejecutá el reporte 

##### ¿Qdrant sirve para producción? 

Sí. Local Mode está orientado a desarrollo, notebooks y pruebas. Para concurrencia, operación y despliegue utilizaremos Qdrant Server, con persistencia, red interna, versión fijada, autenticación y monitoreo según el contexto. 

##### ¿Qué hago si todos los resultados parecen razonables pero ninguno responde exactamente? 

Revisá primero el chunking. Muchas veces el fragmento correcto quedó cortado, demasiado mezclado o sin suficiente contexto local. 

##### ¿Conviene guardar PDFs completos como un único chunk? 

No. Un chunk demasiado grande diluye la similitud semántica y encarece el contexto posterior. Es mejor partir en unidades que puedan leerse y citarse de forma independiente. 

##### ¿Puedo usar embeddings de Gemini en lugar de Sentence Transformers? 

Sí. El caso guiado usa embeddings locales para evitar depender de API durante la clase. En producción podés usar un proveedor cloud, pero debés mantener el mismo modelo y la misma estrategia para documentos y queries. 

###### RECURSOS 

# Para profundizar 

DOCUMENTACIÓN OFICIAL · VECTOR DATABASE 

DOCUMENTACIÓN OFICIAL · FILTROS 

##### Qdrant — Query API 

Referencia para consultar colecciones, usar `query_embeddings`, ajustar `n_results` y entender la forma de los resultados. 

##### Qdrant — Filtering 

Guía para usar `where`, operadores lógicos, operadores de comparación y filtros combinados con búsqueda vectorial. 

Oficial Qdrant Retrieval 

Oficial Metadata Filtros 

Ir al recurso **→** 

Ir al recurso **→** 

DOCUMENTACIÓN OFICIAL · GOOGLE GENAI 

DOCUMENTACIÓN OFICIAL · EMBEDDINGS 

##### Sentence Transformers — Semantic Search 

Material para profundizar en búsqueda semántica, bi-encoders, cross-encoders y patrones de retrieve-and-rerank. 

Oficial Embeddings Semantic Search 

Ir al recurso **→** 

##### Gemini API — Embeddings 

Referencia para generar embeddings con Gemini y entender diferencias entre embeddings para documentos, queries y similitud semántica. 

Oficial Gemini Embeddings 

Ir al recurso **→** 

REFERENCIA CONCEPTUAL · MÉTRICAS 

##### Information Retrieval Evaluation 

Lectura para consolidar Precision@k, Recall@k, MRR y la idea de ground truth en sistemas de recuperación. 

Métricas IR Evaluación 

Ir al recurso **→** 

CIERRE 

# Cierre 

1 

#### Construir 

Un retriever serio no es solo una búsqueda vectorial: incluye ingesta, IDs, metadata, persistencia y una salida estable. 

2 

#### Medir 

Precision@k, Recall@k, MRR y latencia permiten mejorar con evidencia en lugar de ajustar parámetros a ciegas. 

3 

#### Preparar 

El `DocumentRetriever` de hoy será la base del RAG de la próxima clase y, más adelante, podrá exponerse como tool para un agente. 

ITBA Educación Ejecutiva · AI Agent Developer Clase 6 de 16 · AI Agent Developer 

