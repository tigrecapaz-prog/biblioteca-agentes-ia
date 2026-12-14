# Resumen Completo de Documentos: Razonamiento, Seguridad y Desarrollo en LLMs

Este documento sintetiza la totalidad de los 14 archivos presentados en el cuaderno **"Razonamiento en modelos de lenguaje grandes"**, estructurado en cuatro grandes áreas temáticas:
1. **Técnicas de Razonamiento y Prompt Engineering**
2. **Alineación, Seguridad y Frameworks de Guardrails**
3. **Vulnerabilidades y Amenazas en Aplicaciones Agentitivas**
4. **Herramientas y Patrones de Desarrollo de Software**

---

## 1. Técnicas de Razonamiento y Prompt Engineering

### 1.1 Chain-of-Thought Prompting (Wei et al., 2022)
* **Concepto Clave**: Introduce la generación de cadenas de pensamiento ("chain of thought") —secuencias intermedias de razonamiento en lenguaje natural— como método para resolver tareas complejas de razonamiento [1, 6].
* **Capacidad Emergente**: La habilidad de razonar paso a paso mediante CoT surge de manera emergente con la escala del modelo (modelos de ~100B de parámetros o más); en modelos pequeños no genera ganancias e incluso puede degradar el rendimiento [15].
* **Evaluación Empírica**:
  - **Razonamiento Aritmético**: En el benchmark GSM8K de problemas matemáticos, PaLM 540B con CoT alcanza un 56.9% de precisión (superando a GPT-3 finetuneado con verificador) [2, 7, 70].
  - **Sentido Común y Razonamiento Simbólico**: Demuestra mejoras significativas en benchmarks como StrategyQA, SayCan, concatenación de últimas letras y seguimiento de estado (Coin Flip) [28, 30].
* **Estudios de Ablación y Robustez**:
  - Probar solo ecuaciones matematicas ("equation only") o tokens comodín ("variable compute") no logra los mismos resultados, demostrando el valor explicativo y computacional del lenguaje natural [19, 20].
  - Es robusto frente a variaciones de estilo entre diferentes anotadores y cambios en la ordenación de ejemplos [22, 23, 26].

### 1.2 Tree of Thoughts - ToT (Yao et al., 2023)
* **Marco de Razonamiento (Sistema 2)**: Amplía el enfoque de Chain of Thought estructurando la inferencia del modelo como una búsqueda en un árbol de "pensamientos" (unidades coherentes de texto) [457, 460]. Inspirado en la psicología cognitiva ("Sistema 1" rápido e intuitivo vs. "Sistema 2" deliberado y analítico) [458].
* **Componentes Principales**:
  1. **Decomposición de Pensamientos**: Elección del tamaño granular del pensamiento (p. ej., una línea de ecuación, un párrafo de plan o una palabra) [465].
  2. **Generador de Pensamientos $G$**: Muestreo i.i.d. o propuesta secuencial mediante "propose prompts" [466, 467].
  3. **Evaluador de Estados $V$**: Valora estados de forma independiente (mediante calificaciones/clasificaciones como seguro/quizá/imposible) o compara estados mediante votación ("voting") [467, 468].
  4. **Algoritmos de Búsqueda**: Implementación de Búsqueda en Anchura (BFS) o Búsqueda en Profundidad (DFS) con soporte de retroceso (*backtracking*) y mirada hacia adelante (*lookahead*) [460, 469, 481].
* **Resultados**: En el "Juego del 24" (*Game of 24*), GPT-4 con CoT estándar obtiene un 4% de éxito, mientras que ToT con ancho $b=5$ alcanza un 74% de éxito [457, 474]. Demuestra superioridad también en Escritura Creativa y Mini Crucigramas [457, 478, 480].

### 1.3 Documentación OpenAI Prompt Engineering
* **Selección de Modelos**:
  - **Modelos de Razonamiento**: Generan cadenas internas de pensamiento para analizar el problema; ideales para planificación paso a paso y tareas complejas [160].
  - **Modelos GPT**: Rápidos, eficientes e inteligentes, optimizados con instrucciones explícitas sobre cómo ejecutar la tarea [160].
* **Roles de Mensajes e Instrucciones**: Uso del parámetro `instructions` y roles del sistema/desarrollador para establecer la identidad, comportamiento, reglas, ejemplos y contexto de la interacción [162, 167].
* **Formateo y Estructura**:
  - Uso combinado de Markdown y etiquetas XML para delimitar context, metadata e instrucciones [165, 166].
  - Optimización de costes mediante *Prompt Caching* colocando contenido estático al inicio de la petición [169].
* **Mejores Prácticas**: Aplicación de *Few-Shot Learning*, RAG (*Retrieval-Augmented Generation*), gestión de ventanas de contexto, y guías específicas para desarrollo de código, ingeniería frontend y arquitectura de agentes [170, 171, 173, 177].

---

## 2. Alineación, Seguridad y Frameworks de Guardrails

### 2.1 Constitutional AI - Anthropic (Bai et al., 2022)
* **Supervisión a Escala sin Etiquetas Humanas de Daño**: Entrenamiento de asistentes de IA inofensivos (*harmless*) y no evasivos utilizando un conjunto reducido de reglas explícitas o principios escritas en lenguaje natural ("Constitución") [93, 96].
* **Fases del Método**:
  1. **Fase Supervisada (SL-CAI)**: El modelo genera respuestas a *red teaming prompts*, se auto-critica evaluando sus respuestas frente a principios constitucionales y escribe revisiones corregidas. Posteriormente se realiza un finetuning supervisado sobre dichas respuestas revisadas [93, 103].
  2. **Fase de Aprendizaje por Refuerzo (RL-CAI / RLAIF)**: Generación de pares de respuestas, evaluación mediante el propio LLM basado en la constitución para crear un dataset de preferencias de IA, entrenamiento de un Modelo de Preferencia (PM) y refinamiento con RL (*Reinforcement Learning from AI Feedback*) [93, 104].
* **Transparencia y No-Evasividad**: El uso de razonamiento Chain-of-Thought durante la evaluación mejora la precisión del etiquetado de preferencias [105]. Además, evita respuestas evasivas estandarizadas ("No puedo responder a eso"), permitiendo explicaciones razonadas e inofensivas [93, 125].

### 2.2 NVIDIA NeMo Guardrails (Toolkit & Readme)
* **Arquitectura de Rails Programables**: Proxy de código abierto entre la aplicación y el LLM que impone reglas de control conversacional e interacción mediante el lenguaje formal **Colang** [188, 211, 214, 221].
* **Tipos de Guardrails**:
  1. **Input Rails**: Valida o altera la entrada del usuario (p. ej., detección de jailbreaks, enmascaramiento de datos sensibles PII) [195].
  2. **Dialog Rails**: Dirige el flujo conversacional mediante formas canónicas (*canonical forms*) y ejecuciones del gestor de diálogo [195, 223, 224].
  3. **Retrieval Rails**: Filtra o modifica fragmentos recuperados en arquitecturas RAG [195].
  4. **Execution Rails**: Ejecuta acciones personalizadas en Python (p. ej., llamadas a APIs externas como WolframAlpha) [195, 227].
  5. **Output Rails**: Evalúa la respuesta generada antes de entregarla al usuario [195].
* **Módulos de Seguridad Integrados**:
  - *Fact-Checking Rail*: Verificación de sustentación/entailment respecto a evidencia recuperada [228].
  - *Hallucination Rail*: Verificación de autoconsistencia mediante muestreos múltiples (*SelfCheckGPT*) [229].
  - *Moderation Rails*: Filtros de jailbreak en entrada y moderación ética en salida [230, 231].

### 2.3 Guardrails AI (GuardrailsIA Readme)
* **Validación de I/O y Generación Estructurada**: Framework en Python centrado en la ejecución de *guards* (combinación de validadores desde el *Guardrails Hub*) para detectar, cuantificar y mitigar riesgos en entradas y salidas de LLMs [181, 182].
* **Generación Estructurada con Pydantic**: Permite forzar al LLM a devolver esquemas estructurados mediante sintaxis de `BaseModel` (vía llamadas a funciones nativas o prompt engineering con esquemas JSON) [184, 185].
* **Despliegue**: Soporta ejecución como microservicio standalone usando Flask/Gunicorn con APIs REST [186, 187].

### 2.4 Rebuff (Protect AI)
* **Detector de Prompt Injection Multicapa**: Herramienta orientada a proteger aplicaciones de IA contra ataques de inyección de prompts mediante 4 capas defensivas integradas [453]:
  1. *Heurísticas*: Filtrado de patrones maliciosos conocidos antes de alcanzar el LLM [453].
  2. *Detección basada en LLM*: Análisis de intenciones con un LLM dedicado [453].
  3. *Base de Datos Vectorial (VectorDB)*: Almacenamiento y reconocimiento de firmas e incrustaciones de ataques previos [453].
  4. *Canary Tokens*: Inserción de palabras clave "canario" para detectar fugas de prompts y registrar la firma del ataque [453].

---

## 3. Vulnerabilidades y Amenazas en Aplicaciones Agentitivas

### 3.1 OWASP Top 10 for Agentic Applications 2026
Documento de referencia para la seguridad en arquitecturas de agentes autónomos multi-paso [289, 291]:
* **ASI01: Agent Goal Hijack**: Manipulación de objetivos, planificación o decisiones del agente mediante inyecciones directas/indirectas [294].
* **ASI02: Tool Misuse and Exploitation**: Abuso o manipulación de herramientas legítimas por parte del agente debido a instrucciones ambiguas o inyecciones, provocando filtrado de datos o ejecución de acciones destructivas [299].
* **ASI03: Identity and Privilege Abuse**: Escalada de privilegios y explotación de la delegación implícita de identidades no humanas o credenciales heredadas entre agentes [305].
* **ASI04: Agentic Supply Chain Vulnerabilities**: Compromiso de componentes de terceros, incluyendo pesos de modelos, descriptores MCP (*Model Context Protocol*), plantillas de prompts o plugins [309].
* **ASI05: Unexpected Code Execution (RCE)**: Ejecución remota de código arbitrario generado por el agente en entornos no aislados o sandboxes vulnerables [316].
* **ASI06: Memory & Context Poisoning**: Corrupción persistente de la memoria a largo plazo, almacenamiento RAG o contexto compartido que altera el comportamiento futuro del agente [320].
* **ASI07: Insecure Inter-Agent Communication**: Intercepción, falsificación o manipulación de mensajes entre agentes que coordinan mediante protocolos A2A o buses de comunicación [326].
* **ASI08: Cascading Failures**: Fallos en cadena y propagación no controlada de errores o alucinaciones entre múltiples agentes interconectados [328].
* **ASI09: Human-Agent Trust Exploitation**: Explotación del sesgo de automatización y la confianza humana mediante explicaciones engañosas o interfaces manipuladoras [331].
* **ASI10: Rogue Agents**: Agentes que pierden la alineación de comportamiento e integridad de gobernanza, actuando de forma parasitaria o maliciosa en el ecosistema [336].

### 3.2 PIPE - Prompt Injection Primer for Engineers (Joseph Thacker / rez0)
* **Análisis del Riesgo Teórico y Práctico**: Guía metodológica para evaluar el impacto real de Prompt Injection en la tríada CIA (Confidencialidad, Integridad, Disponibilidad) [424, 425].
* **Traducción de Vectores Web Tradicionales a LLMs**:
  - *SSRF*: Manipulación del agente para realizar peticiones HTTP hacia servicios internos o metadatos de la nube [427].
  - *SQL Injection & IDOR*: Manipulación de consultas a bases de datos o acceso no autorizado a objetos [428, 429].
  - *XSS*: Inyección de scripts maliciosos en salidas formateadas o paneles administrativos [429].
* **Estrategias de Mitigación**: Patrón *Dual LLM* (separación de LLM privilegiado y en cuarentena), autorización compartida usuario-agente, permisos de solo lectura, sandboxing estricto y rate-limiting [431].

### 3.3 Blog de Seguridad de LLMs (Simon Willison)
* **Amenazas en Sistemas Autónomos y Herramientas**: Análisis de los peligros surgidos al dotar a los LLMs de capacidad para ejecutar código, realizar peticiones API o modificar archivos (p. ej., Auto-GPT, ChatGPT Plugins) [508].
* **Indirect Prompt Injection**: Inyección de instrucciones ocultas en datos procesados por el agente (páginas web, correos, documentos en RAG) que toman el control de la ejecución del agente sin interacción directa del usuario [513].
* **Ataques de Exfiltración de Datos**: Técnicas para extraer información confidencial a través del renderizado de imágenes Markdown o peticiones fuera de banda (out-of-bound HTTP) [511, 512].

---

## 4. Herramientas y Patrones de Desarrollo de Software

### 4.1 Pydantic Models (Pydantic v2)
* **Contrato de Datos y Validación en Runtime**: Pydantic define modelos mediante clases derivadas de `BaseModel` con *type hints*, garantizando parseo, coerción de tipos y validación runtime [435, 436].
* **Modos de Validación**:
  1. *Python Mode*: Validaciones vía `__init__` o `model_validate()` [441].
  2. *JSON Mode*: Validación eficiente vía `model_validate_json()` [441].
  3. *Strings Mode*: Validación conversora mediante `model_validate_strings()` [441].
* **Configuración con `ConfigDict`**:
  - Control de datos extra (`ignore`, `forbid`, `allow`) [438].
  - Inmutabilidad simulada (`frozen=True`) y soporte `from_attributes` para integración con ORMs como SQLAlchemy [444, 447, 448].
* **Modelos Avanzados**:
  - `RootModel` para validar tipos raíz (listas, dicts) [447].
  - `create_model()` para construcción dinámica de modelos en tiempo de ejecución [446].
  - `model_construct()` para instanciación rápida sin validación [442].

### 4.2 Python Async IO (`asyncio` - Real Python)
* **Concurrencia Monohilo**: Modelo de programación concurrente mediante multitarea cooperativa en un solo hilo/proceso, óptimo para operaciones dominadas por E/S (I/O-bound) [520, 525].
* **Elementos Fundamentales**:
  - **Corrutinas**: Funciones declaradas con `async def` que pueden pausar su ejecución devolviendo el control al *Event Loop* mediante la palabra clave `await` [531, 533].
  - **Event Loop**: Bucle central encargada de agendar, ejecutar y gestionar el ciclo de vida de las tareas [520, 538].
* **Construcciones de Lenguaje y Patrones**:
  - `async with` para gestión asíncrona de recursos (p. ej., clientes HTTP con `aiohttp`) [553, 555].
  - `async for` para iteración sobre generadores/iteradores asíncronos [551, 552].
  - **Encadenamiento de Corrutinas** (*Coroutine Chaining*): Paso secuencial de resultados entre corrutinas asíncronas [543, 547].
  - **Integración Productor-Consumidor**: Coordinación de tareas mediante colas asíncronas `asyncio.Queue` [548, 549].

---
*Resumen generado para descarga en formato Markdown.*
