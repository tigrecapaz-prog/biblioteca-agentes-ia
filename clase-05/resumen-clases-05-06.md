# Resumen Consolidado del Ecosistema de Búsqueda Vectorial e Infraestructura de Retrieval

## 1. Ingesta, Procesamiento y Chunking de Documentos
- **Carga de Documentos**: `PyPDFLoader` permite cargar PDFs con modos por página o documento único, extracción de imágenes (mediante OCR) y preservación del diseño de layout [366, 367].
- **Estrategias de Chunking**: `RecursiveCharacterTextSplitter` segmenta texto recursivamente usando separadores por jerarquía (`\n\n`, `\n`, espacio) para mantener párrafos y oraciones juntos [369, 370].
- **Parámetros Críticos**: `chunk_size` y `chunk_overlap` mitigan la pérdida de contexto entre bordes [370, 406].
- **Tipos de Chunking**:
  - *Fixed-size*: rápido y predecible, pero puede romper unidades lógicas [400, 402].
  - *Recursive*: respeta la estructura del documento [400, 402].
  - *Semantic*: detecta cambios conceptuales mediante embeddings, aunque exige mayor costo computacional [400, 402, 409].
- **Parseo Avanzado (Agentic OCR)**: LlamaParse / LlamaIndex transforma PDFs complejos, tablas de múltiples columnas y gráficos en Markdown o JSON estructurado para el pipeline de RAG [341, 347, 349, 352].
- **Metadata e Identidad Estable**: Cada chunk debe conservar un `chunk_id` único/estable (usando hash SHA-256), `document_id`, fuente (`source`), número de página (`page`) y metadatos de negocio (`topic`, `active`, `date`) para filtrado y trazabilidad auditable [412, 413, 414, 468].

## 2. Proveedores y Modelos de Embeddings
- **Invariante del Índice**: El modelo de embeddings es un invariante del índice; la consulta y el documento deben vectorizarse con exactamente el mismo modelo, dimensión y configuración [381, 393, 397].
- **OpenAI Embeddings**: Modelos de 3.ª generación como `text-embedding-3-small` (1536 dim) y `text-embedding-3-large` (3072 dim). Permiten reducción nativa de dimensiones mediante el parámetro `dimensions` sin perder sustancialmente sus propiedades representativas [48, 52, 53].
- **Cohere Embeddings**: `embed-v4.0` incluye parámetro `input_type` (`search_query`, `search_document`, `classification`, `clustering`) [32], soporte multilingüe (>100 idiomas) [33], representaciones Matryoshka [37], compresión (`float`, `int8`, `uint8`, `binary`, `ubinary`) [37, 38] y soporte para contenido mixto/multimodal (imágenes, gráficos, capturas de pantalla de PDF) [33, 36].
- **Sentence Transformers (SBERT)**: Biblioteca open source con acceso a más de 15,000 modelos en Hugging Face [85]. Soporta Bi-Encoders, Cross-Encoders (rerankers) y Sparse Encoders (p. ej., SPLADE) [84, 87]. Ofrece más de 20 funciones de pérdida para ajuste fino [89].
- **Google Gemini Embeddings**: `gemini-embedding-001` requiere asignación explícita de `task_type` (`RETRIEVAL_DOCUMENT` vs `RETRIEVAL_QUERY`) y normalización previa cuando se utilizan dimensiones reducidas [393, 431].
- **MTEB Benchmark**: Referencia estandarizada (Massive Text Embedding Benchmark) para comparar modelos en tareas de retrieval, clasificación y similitud semántica [361].

## 3. Infraestructura y Bases de Datos Vectoriales
- **Qdrant**: Escrito en Rust, almacena *points* (ID, vector y payload JSON) [285, 424]. Destaca por filtrado avanzado en payload (cláusulas `must`, `should`, `must_not`), cuantización de memoria (hasta 97% de ahorro) [292, 293] y soporte para Local Mode o servidor distribuido [286, 293, 427].
- **Weaviate**: Base de datos cloud-native escrita en Go [300]. Soporta vectorización automática al importar (mediante módulos integrados con OpenAI, Cohere, Hugging Face) o vectores precalculados [298]. Ofrece búsqueda híbrida nativa (BM25 + vectorial), RAG generativo integrado y compresión vectorial [297, 300].
- **Milvus**: Base vectorial distribuida y K8s-native escrita en Go y C++ [258]. Escalabilidad horizontal, aceleración por hardware/GPU (NVIDIA CAGRA) [258, 262] e índices avanzados (HNSW, IVF, SCANN, DiskANN) [262]. Soporta vectores densos y dispersos (BM25, SPLADE, BGE-M3) [264].
- **Pinecone**: Servicio vector DB totalmente administrado y serverless [67, 72]. Permite índices híbridos combinando vectores densos, dispersos y búsqueda de texto completo con sintaxis Lucene/BM25 en el mismo documento [72, 73, 76]. Soporta multitenancy vía namespaces [77].
- **ChromaDB**: Base de datos vectorial open-source orientada a simplicidad y prototipado rápido [23, 24]. API de 4 funciones principales (`add`, `get`, `query`, `delete`), almacenamiento de vectores y metadatos con soporte de filtros [10, 13, 315, 363].
- **Elasticsearch Dense Vector**: Tipo de campo `dense_vector` en float o Base64 binary [243]. Búsqueda exact brute-force vía `script_score` o kNN aproximado con algoritmo HNSW [244, 245]. Admite cuantización automática en `int8` (75% ahorro RAM), `int4` (87% ahorro RAM) y `bbq` (Better Binary Quantization, 96% ahorro RAM) [251, 253].
- **FAISS (Facebook AI Similarity Search)**: Biblioteca C++ con wrappers en Python desarrollada por FAIR (Meta) [40, 41]. Implementa algoritmos de vanguardia como Product Quantization (PQ), Inverted File (IVF), HNSW y aceleración en GPU [43, 318, 320]. Base algorítmica para múltiples motores vectoriales.
- **ANN-Benchmarks**: Herramienta de benchmarking empírico para algoritmos de vecinos cercanos aproximados (ANN) en CPU/GPU evaluando recall/tiempo en datasets estándar (GloVe, SIFT, Fashion-MNIST, GIST) [1, 2, 3, 6].

## 4. Frameworks de Orquestación y RAG (LangChain & LlamaIndex)
- **LangChain**: Evolución desde cadenas estáticas predeterminadas hacia arquitecturas orientadas a agentes [334, 337]. Proporciona `create_agent`, la biblioteca `LangGraph` para flujos cíclicos deterministas y orientados a estados, `Deep Agents` (planificación, sistema de archivos virtual, subagentes) y la plataforma `LangSmith` para trazabilidad, depuración y evaluación de llamadas a LLM [324, 325, 330, 339].
- **LlamaIndex / LlamaCloud**: Suite especializada en la ingesta y recuperación de documentos no estructurados [341, 354]. Incorpora LlamaParse para OCR de diseño complejo [341, 347] y LlamaCloud Index para la gestión administrada de pipelines de datos y sinks vectoriales [354, 355, 357].

## 5. Evaluación de Retrieval y Métricas de Búsqueda
- **BEIR Benchmark**: Benchmark de evaluación *zero-shot* compuesto por 18 datasets en 9 tareas de recuperación de información [95, 98, 100]. Demuestra que el rendimiento *in-domain* (p. ej., MS MARCO) no predice la generalización *out-of-domain* [101, 122].
  - *Modelos de Re-ranking (BM25 + Cross-Encoder)* y *Late-Interaction (ColBERT)* logran la mejor generalización fuera de dominio, aunque con mayor latencia y tamaño de índice [101, 126, 131, 132].
  - *Modelos Densos (ANCE, TAS-B, DPR)* son muy eficientes en latencia (<20ms), pero pueden sufrir caídas de rendimiento bajo giros drásticos de dominio [101, 125, 131].
  - *BM25* sigue siendo una línea de base sumamente sólida en escenarios zero-shot [95, 101, 122].
  - *Bias de Selección y "Hole@10"*: La presencia de sesgo léxico en datasets tradicionales perjudica injustamente a los retrievers no léxicos si los documentos relevantes recuperados no fueron evaluados previamente por anotadores humanos [102, 133, 134, 137].
- **Métricas Estandarizadas de IR (Stanford IR)**:
  - *Precision@k*: Proporción de documentos recuperados en los top-$k$ que son relevantes [220, 221, 480].
  - *Recall@k*: Proporción de todos los documentos relevantes del corpus que fueron recuperados en los top-$k$ [220, 221, 481].
  - *Mean Reciprocal Rank (MRR)*: Promedio del inverso de la posición del primer documento relevante devuelto ($1/K$) [232, 482].
  - *Mean Average Precision (MAP)*: Promedio de la precisión de cada punto relevante a lo largo de múltiples consultas [222, 224].
  - *Normalized Discounted Cumulative Gain (nDCG@k)*: Métrica con descuento logarítmico según la posición del ranking que evalúa tanto relevancia binaria como dividida en múltiples niveles (grados) [116, 226, 228, 229, 230].
- **Metodología de Ingeniería**: En la optimización del retriever, el ciclo esencial consiste en construir una línea de base (*baseline*), medir con métricas cuantitativas, diagnosticar fallas en casos concretos y ajustar parámetros (chunking, metadatos, filtros, top-$k$) antes de modificar el modelo de embeddings [450, 484, 486].
