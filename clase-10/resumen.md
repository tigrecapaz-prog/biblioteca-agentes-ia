# Resumen Ejecutivo de Documentos: Agentes Generativos, Memoria a Largo Plazo y Estructura de Habilidades

Este documento reúne un resumen estructurado y detallado de los 6 documentos de investigación y especificación técnica del corpus de la asignatura.

---

## 1. Agent Skills Specification (`Agent_Skills_Specification.md`)

* **Propósito**: Especificación del formato estándar para la definición de habilidades (*skills*) modulares en agentes de IA, permitiendo extender sus capacidades mediante paquetes autónomos de instrucciones y recursos.
* **Estructura de Directorios**:
  * `SKILL.md` (Obligatorio): Archivo principal que contiene los metadatos en YAML y las instrucciones ejecitables en Markdown.
  * `scripts/` (Opcional): Código ejecutable (Python, Bash, JS) para realizar tareas específicas.
  * `references/` (Opcional): Documentación detallada y guías de referencia cargadas a demanda.
  * `assets/` (Opcional): Recurso estáticos, plantillas, esquemas o imágenes.
* **Formato del YAML Frontmatter**:
  * Campos obligatorios: `name` (identificador en minúsculas y guiones, max 64 caracteres) y `description` (resumen explicativo de qué hace y cuándo usarlo, max 1024 caracteres).
  * Campos opcionales: `license`, `compatibility`, `metadata` y `allowed-tools`.
* **Principio de Revelación Progresiva (*Progressive Disclosure*)**:
  1. *Metadatos* (~100 tokens): Cargados al inicio para que el agente identifique habilidades disponibles.
  2. *Instrucciones principales* (< 5000 tokens en `SKILL.md`): Cargados solo cuando la habilidad se activa.
  3. *Recursos y referencias*: Cargados dinámicamente según la necesidad específica de la tarea.
* **Validación**: Uso de la librería `skills-ref` para asegurar la conformidad sintáctica y de nombramiento.

---

## 2. Generative Agents: Interactive Simulacra of Human Behavior (`Generative Agents.pdf` - Park et al.)

* **Visión General**: Presenta el concepto de *agentes generativos*, simulacros computacionales creíbles del comportamiento humano en entornos interactivos (poblado sandbox "Smallville" con 25 agentes estilo *The Sims*).
* **Arquitectura del Agente**:
  * **Memory Stream**: Base de datos en lenguaje natural que registra cronológicamente todas las observaciones y acciones del agente. Incorpora una función de recuperación ponderada por *recencia* (decaimiento exponencial), *importancia* (puntuación del LLM) y *relevancia* (similitud de coseno en vectores de embedding).
  * **Reflection**: Mecanismo que sintetiza recursivamente observaciones básicas en pensamientos y conocimientos abstractos de mayor nivel (árboles de reflexión), permitiendo a los agentes generalizar y formar valores u opiniones.
  * **Planning**: Generación jerárquica de planes diarios (de visión general a bloques de 5-15 minutos) con capacidad de re-planificación y reacción dinámica ante eventos del entorno o interacciones con otros agentes.
* **Resultados Clave**: Demuestra la emergencia autónoma de conductas sociales complejas, como difusión de información, formación de relaciones y coordinación grupal (ej. organización comunitaria de una fiesta de San Valentín a partir de la intención de un solo agente).

---

## 3. LONGMEMEVAL: Benchmarking Chat Assistants on Long-Term Interactive Memory (`LONGMEMEVAL.pdf` - Wu et al., ICLR 2025)

* **Objetivo**: Evaluar de manera sistemática las capacidades de memoria a largo plazo en asistentes de chat conversacionales a lo largo de interacciones sostenidas.
* **Taxonomía de 5 Habilidades de Memoria**:
  1. *Information Extraction (IE)*: Recuerdo preciso de datos mencionados por el usuario o asistente.
  2. *Multi-Session Reasoning (MR)*: Síntesis y agregación de información distribuida en múltiples sesiones.
  3. *Knowledge Updates (KU)*: Reconocimiento y actualización dinámica de cambios en el estado/vida del usuario.
  4. *Temporal Reasoning (TR)*: Razonamiento con metadatos temporales y referencias explícitas al tiempo.
  5. *Abstention (ABS)*: Identificación de premisas falsas o preguntas sin respuesta en el historial ("No lo sé").
* **Configuraciones del Benchmark**: `LONGMEMEVALS` (~115k tokens por problema) y `LONGMEMEVALM` (500 sesiones, ~1.5M tokens).
* **Hallazgos e Innovaciones**:
  * Revela caídas drásticas de precisión (30% a 60%) en asistentes comerciales (ChatGPT, Coze) y LLMs de contexto largo en historias interactivas prolongadas.
  * Propone un marco unificado de 3 etapas (*Indexación, Recuperación, Lectura*) con optimizaciones como descomposición en rondas, expansión de claves ($K=V+fact$) y lectura estructurada mediante *Chain-of-Note* (CoN) en JSON.

---

## 4. LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues (`LongMemEval-V2.pdf` - Wu et al., 2026)

* **Objetivo**: Evaluar cómo los módulos de memoria permiten a los agentes web asimilar la experiencia acumulada de ejecuciones previas para convertirse en "colegas experimentados" en entornos personalizados (Magento, Postmill, ServiceNow).
* **Habilidades de Memoria de Agente**:
  * *Static State Recall*: Recuerdo de elementos de interfaz, botones y diseños.
  * *Dynamic State Tracking*: Modelado de transiciones de estado tras acciones específicas.
  * *Workflow Knowledge*: Procedimientos paso a paso para completar tareas complejas.
  * *Environment Gotchas*: Identificación de fallos o trampas recurrentes del entorno.
  * *Premise Awareness*: Detección de asunciones incorrectas trasladadas de otros entornos.
* **Infraestructura**: 451 preguntas asociadas a trayectorias multimodales con contextos de hasta 500 ejecuciones (25M tokens en variante *Small* y 115M tokens en variante *Medium*).
* **Métodos Evaluados**:
  * *AgentRunbook-R*: Sistema RAG estructurado con tres depósitos (*raw state slices*, *state transition events* y *notes*).
  * *AgentRunbook-C*: Módulo basado en agente de código (*coding agent*) que gestiona las trayectorias como archivos en un sandbox con scripts auxiliares y manifiestos. Logra la máxima precisión (72.5%), superando significativamente a las aproximaciones RAG tradicionales.

---

## 5. Lost in the Middle: How Language Models Use Long Contexts (`Lost in the Middle.pdf` - Liu et al.)

* **Tesis Central**: Investiga cómo los modelos de lenguaje procesan y recuperan información ubicada en diferentes posiciones de ventanas de contexto extensas.
* **Descubrimiento Principal (Curva en Forma de U)**:
  * El rendimiento de recuperación y respuesta es máximo cuando la información relevante se encuentra al **inicio** (*primacy bias*) o al **final** (*recency bias*) del contexto.
  * Sufre una degradación severa cuando la información crítica se ubica en el **medio** del contexto, cayendo en ocasiones por debajo del rendimiento en modo "libro cerrado" (sin documentos).
* **Evaluación**: Realizada sobre tareas de Multi-Document Question Answering y sintéticas de Key-Value Retrieval sobre diversos modelos (GPT-3.5-Turbo, Claude-1.3, MPT-30B-Instruct, LongChat-13B).
* **Implicaciones**: Demuestra que ampliar la longitud nominal del contexto no resuelve automáticamente la capacidad de razonamiento del modelo sobre la información intermedia, requiriendo estrategias de reordenamiento (*reranking*) o compresión activa.

---

## 6. MemGPT: Towards LLMs as Operating Systems (`MemGPT.pdf` - Packer et al.)

* **Concepto Clave**: Introduce la *gestión de contexto virtual* para proporcionar la ilusión de una memoria infinita a modelos de lenguaje con ventanas de contexto fijas, inspirándose en los sistemas de memoria jerárquica y paginación de los sistemas operativos tradicionales.
* **Jerarquía de Memoria**:
  * **Main Context** (Memoria RAM / En contexto):
    * *System Instructions*: Instrucciones estáticas e inmutables del sistema.
    * *Working Context*: Bloque de lectura/escritura en texto no estructurado para datos clave de usuario y persona.
    * *FIFO Queue*: Cola circular de mensajes de conversación y alertas.
  * **External Context** (Almacenamiento en Disco / Fuera de contexto):
    * *Recall Storage*: Base de datos con el historial completo de mensajes pasados.
    * *Archival Storage*: Base de datos vectorial para documentos extensos y conocimiento de archivo.
* **Mecanismos de Control**:
  * *Function Calls*: El propio LLM ejecuta llamadas a funciones autónomas para mover datos entre niveles de memoria y editar su contexto.
  * *Memory Pressure Alerts*: Notificaciones automáticas cuando el contexto principal se satura para forzar el volcado de datos.
  * *Function Chaining / Heartbeats*: Permite encadenar múltiples llamadas a funciones seguidas antes de devolver el control al usuario, posibilitando búsquedas multi-salto (*multi-hop retrieval*).
