# Compendio de Conceptos y Relaciones en Arquitecturas RAG (Retrieval-Augmented Generation)

Este documento presenta una síntesis estructurada e interconectada de los conceptos fundamentales expuestos en los 16 documentos analizados sobre la arquitectura de **Generación Aumentada por Recuperación (RAG)** y la recuperación de información semántica en modelos de lenguaje de gran escala (LLMs).

---

## 1. Arquitectura RAG Fundacional y Modelos de Lenguaje

### 1.1 El Enfoque Híbrido Paramétrico y No Paramétrico
La arquitectura RAG clásica combina dos tipos de memoria [1, 2, 5]:
* **Memoria Paramétrica**: Representada por un modelo secuencia a secuencia preentrenado (como BART), que almacena conocimiento implícito en sus pesos [5, 13].
* **Memoria No Paramétrica**: Un índice vectorial denso (por ejemplo, Wikipedia indexado con FAISS) al que se accede mediante un recuperador neuronal (Dense Passage Retriever - DPR) utilizando búsqueda del producto interno máximo (MIPS) [5, 12, 16].

El modelo entrena de extremo a extremo minimizando la log-verosimilitud marginal negativa, tratando los documentos recuperados como variables latentes [5, 14]. Se definen dos formulaciones principales [9]:
1. **RAG-Sequence**: Utiliza el mismo documento recuperado para generar toda la secuencia de salida [10].
2. **RAG-Token**: Permite seleccionar un documento latente diferente para cada token generado, combinando contenidos de múltiples fuentes [11, 27].

---

## 2. Fundamentos de Representación Vectorial y Búsqueda Semántica

Para que la memoria no paramétrica funcione eficientemente, las oraciones y documentos deben proyectarse en un espacio vectorial denso.

### 2.1 Bi-Encoders vs. Cross-Encoders
* **Cross-Encoder (BERT)**: Pasa el par de oraciones simultáneamente por el modelo aplicando atención completa entre todos los tokens [345]. Alcanza la máxima precisión, pero tiene un costo computacional de O(n²), requiriendo por ejemplo 65 horas para comparar 10.000 oraciones, lo que impide su uso en búsqueda vectorial masiva [346, 875, 878].
* **Bi-Encoder (Sentence-BERT / SBERT)**: Modifica BERT/RoBERTa mediante estructuras de redes siamesas y triplete para calcular embeddings independientes de tamaño fijo para cada oración [876, 888]. Esto reduce la búsqueda semántica y clustering a un cálculo de similitud coseno de O(n), ejecutándose en ~5 segundos para 10.000 oraciones [876, 880].

### 2.2 Aumento de Datos para Bi-Encoders: Augmented SBERT (AugSBERT)
Para cerrar la brecha de rendimiento entre Bi-Encoders y Cross-Encoders cuando los datos etiquetados son escasos o en adaptación de dominio [344, 347, 349]:
* **AugSBERT** utiliza un Cross-Encoder para etiquetar "suavemente" (*soft-labeling*) pares de oraciones no etiquetadas (creando un *silver dataset*) con los que luego se afina el Bi-Encoder [348, 353].
* La estrategia de muestreo de pares es crítica: el muestreo aleatorio (*Random Sampling*) degrada el rendimiento por exceso de pares negativos [355, 381], mientras que técnicas como **BM25 Sampling** o **Semantic Search Sampling** seleccionan pares informativos manteniendo la eficiencia computacional [356, 357, 381].

### 2.3 Representaciones Multilingües, Multifuncionales y de Larga Secuencia: BGE-M3
**M3-Embedding** extiende las capacidades de representación mediante tres pilares [423, 427]:
1. **Multi-Lingualidad**: Soporta más de 100 idiomas compartiendo un mismo espacio semántico para búsqueda monolingüe y cruzada (*cross-lingual*) [427, 435].
2. **Multi-Funcionalidad**: Integra de manera unificada tres modos de recuperación en un solo modelo [425, 435, 439]:
   * *Dense Retrieval*: Similitud basada en el token `[CLS]` [440].
   * *Lexical/Sparse Retrieval*: Estimación de peso de importancia de términos ($w_q \cdot w_p$) [440].
   * *Multi-Vector Retrieval (ColBERT)*: Interacción tardía (*late-interaction*) sobre múltiples embeddings de tokens [441].
3. **Multi-Granularidad**: Procesa entradas desde oraciones cortas hasta documentos de hasta 8.192 tokens mediante técnicas de agrupamiento eficiente (*split-batching*) [427, 448, 449].
* **Self-Knowledge Distillation**: Entrena estos tres predictores heterogéneos reforzándose mutuamente, donde el puntaje integrado de todos los modos actúa como señal del profesor (*teacher signal*) [428, 444, 445].

---

## 3. Optimización de la Recuperación, Fusión y Reordenamiento (Reranking)

### 3.1 Reciprocal Rank Fusion (RRF) y RAG-Fusion
* **RRF (Reciprocal Rank Fusion)**: Algoritmo no supervisado para combinar múltiples listas de ordenamiento provenientes de distintos sistemas IR [629, 630]. Asigna un puntaje inverso basado en la posición:
  $$RRFscore(d) = \sum_{r \in R} \frac{1}{k + r(d)}$$
  donde $k=60$ mitiga el impacto de ordenamientos atípicos [631]. Supera a métodos estándar como *Condorcet Fuse* y *CombMNZ* sin requerir calibración de puntajes ni entrenamiento [629, 630, 639].
* **RAG-Fusion**: Extiende RAG tradicional al tomar la consulta original del usuario, generar $n$ consultas adicionales diversificadas mediante un LLM, realizar búsquedas vectoriales independientes para cada consulta y fusionar/reordenar los documentos resultantes utilizando RRF antes de enviarlos al LLM generador [586, 590, 593, 594, 595].

### 3.2 La Vulnerabilidad del Contexto Largo: "Lost in the Middle"
Aunque los LLMs modernos soporten ventanas de contexto de miles de tokens [95, 96]:
* Su rendimiento decae drásticamente cuando la información relevante se encuentra en el medio del contexto de entrada, formando una **curva en forma de U** [94, 98, 117].
* Exhiben un sesgo de primacía (*primacy bias*) y de recidencia (*recency bias*), aprovechando eficazmente solo el inicio o el final del contexto [94, 98, 137, 144].
* Agregar más documentos no garantiza mejores respuestas si la información relevante queda "atrapada" en el medio [101, 141].

### 3.3 Integración Unificada de Ranking y Generación: RankRAG
Para resolver el problema del contexto ruidoso y saturado, **RankRAG** entrena un único LLM con ajuste de instrucciones en dos etapas para realizar tanto el reordenamiento de contexto como la generación de respuestas [642, 645, 655]:
* **Pipeline Retrieve-Rerank-Generate**: El recuperador extrae $N$ candidatos superiores (ej. 100), el modelo RankRAG calcula la relevancia de cada uno y filtra a un $k$ pequeño (ej. 5), sobre los cuales finalmente genera la respuesta [644, 646, 665].
* **Eficiencia de Datos**: Agregar solo un pequeño porcentaje de datos de ranking (~5k-50k) dentro del blend de instrucción unificado otorga al LLM capacidades de ranking superiores a modelos expertos dedicados preentrenados con 10 veces más datos [645, 647, 684].

---

## 4. Paradigma Adaptativo, Auto-Reflexivo y Correctivo

### 4.1 Enrutamiento Dinámico según Complejidad: Adaptive-RAG
No todas las consultas requieren la misma complejidad de cómputo [259, 267, 280]:
* **Adaptive-RAG** entrena un clasificador ligero (LM de menor tamaño) que evalúa la complejidad de la consulta entrante y selecciona dinámicamente entre tres estrategias [259, 268, 281]:
  1. *No Retrieval*: Para consultas directas donde el conocimiento paramétrico del LLM es suficiente [275, 281].
  2. *Single-Step RAG*: Para consultas de un solo salto (*single-hop*) que requieren recuperar un documento [276, 281].
  3. *Multi-Step RAG*: Para consultas complejas (*multi-hop*) que requieren razonamiento iterativo en cadena (*Chain-of-Thought*) y múltiples llamadas al recuperador [266, 278, 281].
* El clasificador se entrena sin etiquetado manual, utilizando resultados de predicción de modelos e inducciones inherentes de los conjuntos de datos [259, 268, 282, 284].

### 4.2 Auto-Reflexión y Controlabilidad: Self-RAG
**Self-RAG** introduce el concepto de auto-reflexión durante la generación mediante tokens especiales (*reflection tokens*) integrados en el vocabulario del modelo [746, 747, 756]:
* **Tokens de Reflexión** [747, 751, 758]:
  * `Retrieve`: Decide sobre la marcha si es necesario invocar al recuperador [747, 758].
  * `ISREL`: Evalúa si el pasaje recuperado es relevante [758, 760].
  * `ISSUP`: Revisa si la afirmación generada está totalmente respaldada, parcialmente respaldada o no respaldada por el pasaje [758, 760].
  * `ISUSE`: Califica la utilidad percibida de la respuesta (escala de 1 a 5) [758, 760].
* Permite búsqueda en haz (*beam search*) a nivel de segmento guiada por pesos ajustables en tiempo de inferencia, garantizando citación precisa y control de factualidad [752, 760, 771, 772].

### 4.3 Mecanismo Correctivo ante Fallas de Recuperación: Corrective RAG (CRAG)
Cuando la base de conocimientos estática devuelve documentos irrelevantes o engañosos, RAG tradicional empeora la alucinación [510, 513, 519]. **CRAG** introduce un mecanismo de auto-corrección [510, 515]:
1. **Evaluador Ligero de Recuperación**: Evalúa la calidad global de los documentos y calcula un grado de confianza que activa tres acciones [515, 523, 529]:
   * *Correct*: Los documentos se refinan mediante un algoritmo de descomposición y recomposición (*decompose-then-recompose*) descartando fragmentos irrelevantes (*knowledge strips*) [515, 523, 530, 533].
   * *Incorrect*: Se descartan los documentos internos y se realiza una búsqueda en la web externa para obtener conocimientos corregidos y actualizados [515, 523, 531, 534].
   * *Ambiguous*: Se combinan de forma moderada los conocimientos internos refinados y los resultados de búsqueda web [523, 532].

---

## 5. Seguridad y Fronteras de Confianza en RAG

### 5.1 Inyección Indirecta de Prompts y Envenenamiento de RAG
Al recuperar documentos de fuentes externas no controladas (páginas web, tickets, correos) [188]:
* **Indirect Prompt Injection**: Instrucciones maliciosas ocultas en los documentos recuperados que buscan sobreescribir el *system prompt* o extraer información confidencial [188, 189].
* **RAG Poisoning**: Manipulación del corpus para que el recuperador devuelva contenidos maliciosos con alta puntuación [189].
* **Principio Arquitectónico**: `retrieved ≠ trusted ≠ used` (Lo recuperado no es necesariamente confiable ni debe ser utilizado sin filtrado) [191].
* **Defensas**: Delimitación clara entre instrucciones y datos, aislamiento de permisos, filtrado previo de contexto (*ContextBuilder*), trazabilidad y pruebas adversariales [190, 191, 193].

---

## 6. Ecosistemas de Implementación y Frameworks

### 6.1 LangChain: Composición y Agentes
* **LangChain**: Framework general centrado en la composición de aplicaciones de LLMs mediante primitivas estandarizadas como `Document` y `Runnable` [178, 179, 181].
* Permite crear cadenas iterativas con el operador pipe (`|`) (ej. `retrieve | build_context | generate | validate`) [179, 180].
* Ofrece harness de agentes (`create_agent`) y *Deep Agents* que integran planificación, sistema de archivos virtual y subagentes [194, 195, 217, 227].

### 6.2 LlamaIndex y LlamaCloud: Ingesta y Recuperación Centrada en Datos
* **LlamaIndex**: Orientado a la conexión profunda entre datos no estructurados y LLMs (ingesta, parsing, chunking, almacenamiento vectorial e índices) [182, 183, 185].
* **LlamaCloud / LlamaParse**: Suite empresarial que incluye *agentic OCR* para extraer estructuras complejas de tablas, diagramas y documentos multi-columna en formato Markdown/JSON apto para LLMs [229, 231, 246, 247, 250].

---

## 7. Matriz Sintética de Relaciones Inter-Documentales

La siguiente matriz resume cómo convergen y se complementan los 16 documentos analizados dentro del flujo de trabajo de un sistema RAG avanzado:

| Fase del Flujo RAG | Documentos Clave | Problema que Resuelven | Solución / Innovación Propuesta |
| :--- | :--- | :--- | :--- |
| **1. Representación Vectorial** | `Sentence_BERT` [876]<br>`AugSBERT` [348]<br>`BGE-M3` [423] | Complejidad $O(n^2)$ de Cross-Encoders y falta de datos etiquetados monolingües/multilingües. | Embeddings vectoriales siameses de alta velocidad, aumento de datos por soft-labeling y representaciones unificadas denso/disperso/multi-vector. |
| **2. Búsqueda y Fusión de Consultas** | `RAG (Lewis et al.)` [5]<br>`RRF` [631]<br>`RAG-Fusion` [593] | Consultas de usuario vagas o incompletas que no capturan todos los ángulos requeridos. | Generación de múltiples consultas derivadas, búsqueda paralela y fusión de rangos recíprocos no supervisada. |
| **3. Selección de Contexto y Ranking** | `Lost in the Middle` [94]<br>`RankRAG` [645] | Degradación en el medio del contexto y ruido en los top-$N$ documentos del recuperador. | Reordenamiento inteligente (*reranking*) paso a paso integrado en el propio LLM para entregar solo un top-$k$ de alta precisión. |
| **4. Enrutamiento y Corrección Adaptativa** | `Adaptive-RAG` [259]<br>`Self-RAG` [747]<br>`CRAG` [515] | Computación ineficiente en consultas simples e imposibilidad de recuperarse cuando la búsqueda falla. | Clasificación de complejidad previa, generación de tokens de auto-reflexión para citación y búsqueda web correctiva externa ante fallas. |
| **5. Gobernanza y Seguridad** | `Seguridad RAG` [188] | Vulnerabilidades a inyecciones indirectas y manipulación de datos recuperados. | Aplicación del principio `retrieved ≠ trusted ≠ used`, sanitización de fragmentos y aislamiento de privilegios. |
| **6. Orquestación y Producción** | `LangChain C7 / Doc` [178, 194]<br>`LlamaIndex / LlamaCloud` [182, 229] | Complejidad de plomería (*plumbing*) e ingesta heterogénea de documentos empresariales. | Abstracciones de cadenas/agentes (LangChain) y pipelines de parsing/OCR agentico (LlamaIndex / LlamaParse). |

---

## 8. Conclusión

La evolución reflejada en estos 16 documentos muestra que RAG ha pasado de ser un patrón simple de "recuperar y concatenar" [5] a convertirse en una **arquitectura dinámica, adaptativa y consciente de la seguridad** [188, 259, 515, 747]. La combinación de mejores representaciones vectoriales multilingües (`BGE-M3`) [423], técnicas de reordenamiento e integración de consultas (`RAG-Fusion`, `RankRAG`) [593, 645], evaluación adaptativa y correctiva (`Adaptive-RAG`, `Self-RAG`, `CRAG`) [259, 515, 747], junto con controles de seguridad [188] y frameworks de orquestación maduros (`LangChain`, `LlamaIndex`) [178, 182, 194, 229], conforma la columna vertebral de los sistemas RAG de producción de última generación.
