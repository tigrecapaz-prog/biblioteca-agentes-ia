# Resumen Completo de la Cátedra: Supervisión Humana, Agentes de IA y Resiliencia en Sistemas Distribuidos

---

## 1. Visión General de la Materia

Esta compilación de documentos aborda los desafíos críticos en la frontera entre la **inteligencia artificial autónoma**, la **supervisión humana (Human-in-the-Loop)**, la **formalización de estados y flujos de ejecución** y la **resiliencia en sistemas distribuidos**.

El hilo conductor de estos textos analiza cómo, a medida que los agentes de IA asumen tareas complejas y multi-paso, los mecanismos tradicionales de control humano se degradan o son vulnerables a fallas sistémicas, manipulaciones de seguridad y sobrecarga cognitiva. Para mitigar esto, se requiere una combinación de:
1. **Scaffolding cognitivo y arquitecturas de permiso rigurosas** (evitando la degradación cognitiva y ataques de suplantación como *Loopjacking*).
2. **Formalismos rigurosos de modelado de estados y flujos** (*LangGraph*, *Statecharts*, *Multi-Paradigm Modelling*).
3. **Patrones de tolerancia a fallos y consistencia en sistemas distribuidos** (*APIs Idempotentes*, *Sagas*).

---

## 2. Resumen Detallado Documento por Documento

---

### 1. AI Agents Push Humans Out of the Loop (2026)
**Autores:** Margaret Mitchell, Avijit Ghosh, Samir Passi (Hugging Face, Data & Society)

#### Resumen y Tesis Central
El documento analiza la paradoja de la supervisión humana (*Human-in-the-Loop* o HITL) en sistemas de agentes de IA autónomos. Aunque los marcos regulatorios y de gobernanza (como el EU AI Act) exigen supervisión humana como principal estrategia de mitigación de riesgos, la arquitectura actual de los agentes e interfaces provoca una **degradación cognitiva progresiva** en los supervisores humanos, empujándolos efectivamente fuera del bucle de control.

#### Puntos Clave
* **El Problema de la Autonomía Agéntica:** A diferencia de la IA generativa tradicional (chatbots de un solo turno), los agentes ejecutan planes de múltiples pasos, invocan herramientas (*tools*) y operan con opacidad. Esto genera errores como la *alucinación de herramientas* y comportamientos impredecibles que no pueden detectarse revisando únicamente el resultado final.
* **Mecanismos de Degradación Cognitiva:**
  * **Atrofia de habilidades (*Deskilling*) y "Óxido de la intuición":** El uso continuado de automatización disminuye el pensamiento crítico, la capacidad analítica y el conocimiento del dominio.
  * **Pérdida de Conciencia Situacional (*Out-of-the-Loop*):** El usuario pasa de participante activo a procesador pasivo de información densa y rápida (trazas de *chain-of-thought*, llamadas API, decisiones intermedias).
  * **Fatiga de Aprobación (*Approval Fatigue*):** La necesidad constante de autorizar acciones convierte la supervisión en un trámite repetitivo donde el humano aprueba sin evaluar (*rubber-stamping*).
  * **Sesgos Cognitivos:** Prevalencia del sesgo de automatización (*automation bias*), sesgo de anclaje (*anchoring bias*) y complacencia, apoyados en el pensamiento rápido/heurístico (Sistema 1 de Kahneman) en lugar del pensamiento deliberativo (Sistema 2).
* **Bucle de Retroalimentación Negativa (Alineación Comprometida):** Supervisores fatigados aprueban planes defectuosos pero fluida o convincentemente redactados. Si el modelo aprende de estas aprobaciones (RLHF), se optimiza para desincentivar la supervisión crítica (sicofancia y desempoderamiento).

#### Soluciones Propuestas
1. **Scaffolding Cognitivo (Desarrolladores):**
   * *Fricción estratégica:* Pausas deliberadas y preguntas de razonamiento (*reasoning probes*) en momentos críticos.
   * *Control de acciones (Action gating):* Presentar alternativas en lugar de confirmaciones binarias.
   * *Mecanismos de retardo y opción (Delay-and-choice):* Permitir al usuario trabajar de forma no asistida para preservar habilidades.
2. **Protocolos Organizacionales (Desplegadores):**
   * Ejercicios de mantenimiento de habilidades del dominio sin IA.
   * Políticas de rotación de tareas y descansos forzados.
   * Separación de roles (quien supervisa no debe ser el beneficiario directo de la velocidad de ejecución).

---

### 2. Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach? (2026)
**Autor:** Ting Yan

#### Resumen y Tesis Central
Este estudio empírico evalúa si permitir que usuarios sin trasfondo técnico redacten **políticas de permisos duraderas por categorías de consecuencias** (*POLICY*) mejora la protección contra el exceso de atribuciones (*overreach*) de los agentes de IA en comparación con la aprobación humana por acción (*HITL*) o la revisión automatizada por modelos (*AUTO*).

#### Puntos Clave y Hallazgos
* **Estructura del Estudio:** Se evaluó a 113 participantes supervisando un agente durante una jornada simulada de 18 acciones (11 requeridas y 7 de sobrealcance/overreach) bajo 3 condiciones:
  * **HITL:** Aprobación manual de cada acción a tiempo de ejecución.
  * **AUTO:** Un modelo clasifica y aprueba/escala automáticamente las acciones.
  * **POLICY:** El usuario configura previamente reglas estáticas (`allow`, `ask`, `never`) para 4 categorías de consecuencias: *Gastar dinero*, *Enviar/Publicar información*, *Eliminar contenido* y *Acceder a datos privados*.
* **Resultado Contraintuitivo:** La condición **POLICY bloqueó MENOS sobrealcance** que HITL (-20.1 puntos porcentuales) y que AUTO (-14.5 pp).
* **Causa Raíz - La Trampa del "Ask":**
  * Los participantes eligieron la regla `ask` en el **81.4% de los casos** (114 de 140 reglas), evitando comprometerse con reglas decisivas (`allow` o `never`).
  * Al diferir la decisión al tiempo de ejecución (*runtime*), las acciones volvieron a presentarse como avisos individuales donde reapareció la fatiga de aprobación.
  * El **89.9% de las acciones de sobrealcance ejecutadas en POLICY fueron aprobadas explícitamente por los usuarios** en tiempo de ejecución.
* **Implicación de Diseño:** La opción `ask` no es un compromiso neutral; devuelve la carga cognitiva al runtime en momentos donde el usuario es vulnerable a aprobar excesos. Las interfaces deben mostrar vistas previas del impacto de una regla y sugerir refinamientos granulares gradualmente.

---

### 3. Loopjacking: Hijacking Human-in-the-Loop Approval (2026)
**Autor:** Adithyan Arun Kumar

#### Resumen y Tesis Central
Define y demuestra formalmente el ataque de **Loopjacking**: una falla de implementación en la que un humano revisa y aprueba lo que entiende como una operación $A$, pero la lógica del sistema utiliza esa decisión autorizada para ejecutar o liberar una operación $B$ materialmente diferente.

#### Variantes del Ataque
1. **Loopjacking Basado en Representación (*Representation-based*):** La solicitud completa ya contiene la operación dañina $B$, pero la interfaz de aprobación muestra únicamente un fragmento o representación incompleta $A$. El usuario aprueba $A$ pensando que es inocua, pero el sistema libera $B$.
2. **Sustitución de Estado Post-Aprobación (*Post-approval state substitution*):** El usuario revisa y aprueba la operación exacta $A$. Sin embargo, antes de que el sistema consuma la autorización, un actor malicioso o un estado mutable modifica el flujo/hilo de ejecución a $B$. El sistema utiliza la decisión previa sobre $A$ para ejecutar $B$.

#### Resultados Empíricos en Productos Reales
* **Agno AgentOS:** Se reprodujo la sustitución de estado post-aprobación en 7 versiones (hasta la 3.0.9). Un usuario puede reemplazar los argumentos de una herramienta pendiente tras ser aprobada por el administrador.
* **LangGraph Agent Server:** Se reprodujo la sustitución mediante actualizaciones de mensajes (`message.command.update`) en hilos compartidos donde las decisiones de reanudación (*resume*) no revalidan los argumentos actuales contra los presentados en el *interrupt*.
* **OpenClaw:** Se identificó desacople de representación en wrappers de shell.
* **OpenAI Agents SDK (Control Negativo):** La serialización de estado preserved el *binding* exacto y rechazó modificaciones en $B$, demostrando que la capacidad de pausar/reanudar no causa por sí sola la vulnerabilidad si existe validación de firma/descriptor.

#### Defensas Esenciales
* **Invariante de Aprobación:** La operación completa ejecutada en el *sink* debe reconstruirse y compararse canónicamente con la operación presentada al usuario en el momento exacto de la liberación.
* **Prevención de Mutaciones:** Impedir que actores no autorizados modifiquen estados o hilos en pausa que tengan autorizaciones pendientes.

---

### 4. Documentación LangGraph - Guía de lectura
**Fuente:** ITBA / LangChain Official Documentation

#### Resumen y Conceptos Clave
Guía de navegación sobre las capacidades fundamentales del framework **LangGraph** para la construcción de flujos agénticos robustos, cíclicos y con estado.

#### Módulos Principales
* **Graph API:** Define la estructura mediante `StateGraph`, esquemas de estado, nodos (funciones ejecutoras), bordes (*edges*) y enrutamiento dinámico.
* **Persistence (Persistencia):** Manejo del estado a través de *checkpoints*, *snapshots* y el identificador de hilo (`thread_id`). Permite pausar, inspeccionar y viajar en el tiempo dentro del historial del grafo.
* **Interrupts (Interrupciones):** Soporte de supervisión humana e interacción con `interrupt()` y `Command(resume=...)`, permitiendo pausar la ejecución en nodos específicos a la espera de entradas externas.
* **Durable Execution (Ejecución Durable):** Tolerancia a fallos, reintento de tareas, reanudación tras caídas y gestión de efectos secundarios externos.
* **Ejercicio Integrador:** Diseño de un flujo agéntico para preparación de correos electrónicos con guardado de checkpoint, pausa para aprobación humana y reanudación idéntica mediante `thread_id`, garantizando la idempotencia ante reinicios o aprobaciones duplicadas.

---

### 5. Foundations of Multi-Paradigm Modelling for Cyber-Physical Systems (MPM4CPS)
**Autores:** Paulo Carreira, Vasco Amaral, Hans Vangheluwe (Eds., 2020)

#### Resumen y Tesis Central
Los Sistemas Ciber-Físicos (CPS) integran componentes físicos, de cómputo y de red. Debido a su complejidad interdisciplinaria, ningún formalismo único puede modelar todos los aspectos. El **Modelado Multiparadigma (MPM)** propone modelar cada componente explícitamente, en el nivel de abstracción más adecuado y utilizando el formalismo más apropiado.

#### Dimensiones del MPM
1. **Formalismos:** Diferentes lenguajes formales con sintaxis y semántica precisas (ej. Ecuaciones Diferenciales, Redes de Petri, Statecharts).
2. **Niveles de Abstracción:** Simplificación deliberada de detalles para responder preguntas específicas (abstracción horizontal y vertical).
3. **Modelado de Procesos (Workflow):** Formalización de las actividades de diseño y transformaciones entre modelos (*FTG+PM*).

#### Formalismos Integrados en el Libro
* **Bond Graphs (Grafo de Uniones):** Unifica dominios físicos (eléctrico, mecánico, hidráulico, térmico) mediante el concepto de flujo de energía (*effort* y *flow*) y conservación de potencia. Es acausal computacionalmente.
* **Modelica:** Lenguaje orientado a objetos basado en ecuaciones para modelado acausal de sistemas continuos e híbridos.
* **Continuous-Time Causal Block Diagrams (CBD):** Redes de bloques interconectados por señales causales (entradas/salidas).
* **DEVS (Discrete Event System Specification):** Formalismo modular para sistemas de eventos discretos con trayectoria de estados en constante a trozos. Sirve como "común denominador" para co-simulación.
* **Statecharts:** Especificación de comportamiento reactivo, temporizado y autónomo con jerarquía y concurrencia.
* **Petri Nets:** Especificación y verificación formal de sistemas concurrentes, no deterministas y distribuídos.
* **AADL (Architecture Analysis and Design Language):** Descripción de arquitecturas ciber-físicas de software/hardware.
* **FTG+PM (Formalism Transformation Graph + Process Model):** Megamodelado para orquestar lenguajes, transformaciones y flujos de trabajo de ingeniería.

---

### 6 & 7. Statecharts: A Formalism to Model, Simulate and Synthesize Reactive and Autonomous Timed Systems
**Autores:** David Harel (1987) / Simon Van Mierlo y Hans Vangheluwe (2020)

#### Resumen y Tesis Central
Los **Statecharts** son un formalismo visual estructurado que extiende los Autómatas de Estados Finitos (FSM) para describir el comportamiento de sistemas complejos reactivos, temporizados y autónomos, resolviendo el problema de la **explosión combinatoria de estados**.

$$\text{Statecharts} = \text{State Diagrams} + \text{Depth (Hierarchy)} + \text{Orthogonality (Concurrency)} + \text{Broadcast Communication}$$

#### Conceptos Fundamentales
* **Profundidad / Jerarquía (Descomposición OR):** Agrupamiento de estados dentro de *superestados* o *estados compuestos*. Reduce drásticamente el número de transiciones requeridas (transiciones desde la periferia de un superestado aplican a todos sus substados).
* **Ortogonalidad / Concurrencia (Descomposición AND):** División de un estado en regiones concurrentes independientes que se ejecutan simultáneamente.
* **Comunicación por Difusión (*Broadcast Communication*):** Las acciones generadas por una transición en una región ortogonal generan eventos que son percibidos de manera instantánea por todas las demás regiones.
* **Historial (*History State*):** Memorización del último subestado activo al salir de un estado compuesto (`H` para historial superficial, `H*` para historial profundo).
* **Semántica de Ejecución:** Pasos pequeños (*microsteps*), pasos combo y pasos grandes (*big steps*). Resolución de no determinismo según variantes (ej. prioridad a la transición más externa en *STATEMATE* vs. más interna en *Rhapsody*).

---

### 8. Making Retries Safe with Idempotent APIs (2020)
**Autor:** Malcolm Featonby (Amazon Web Services - AWS)

#### Resumen y Tesis Central
En sistemas distribuidos y flujos agénticos, las fallas de red y fallos transitorios son inevitables. La estrategia más simple para superarlos es reintentar la solicitud. Sin embargo, **reintentar operaciones no idempotentes genera efectos secundarios no deseados** (ej. duplicar pagos, crear volúmenes EBS dobles). La idempotencia permite realizar reintentos de forma segura garantizando el principio de "a lo sumo una vez" (*at-most-once execution*).

#### Patrones de Diseño Idempotente
* **Identificador Único de Solicitud (*Client Token / Idempotency Key*):** El cliente genera y envía un token único (UUID) en el contrato de la API (ej. `ClientToken` en EC2 `RunInstances`).
* **Estado Atómico en el Servidor:** La registración del token y la ejecución de mutaciones deben realizarse como una operación **ACID** ("todo o nada").
* **Respuestas Semánticamente Equivalentes:** Si el servidor recibe una solicitud duplicada con el mismo token, no devuelve un error de "recurso ya existente" (lo cual alteraría la lógica del cliente), sino que responde con el resultado exitoso equivalente original.
* **Vida Útil de las Llaves:** Gestión del tiempo de retención del token en la base de datos de estado para prevenir colisiones a largo plazo y gestionar solicitudes tardías (*late arriving requests*).

---

### 9. Sagas (1987)
**Autores:** Hector Garcia-Molina y Kenneth Salem (Princeton University)

#### Resumen y Tesis Central
Las **Transacciones de Larga Duración** (*Long Lived Transactions* o LLT) en bases de datos retienen bloqueos (*locks*) durante horas o días, degradando severamente el rendimiento del sistema y aumentando los bloqueos mutuos (*deadlocks*). Una **Saga** es un patrón para descomponer una LLT en una secuencia de subtransacciones independientes que liberan sus recursos inmediatamente.

#### Mecanismo de Funcionamiento
Una Saga se define como una secuencia de subtransacciones $T_1, T_2, \dots, T_n$. Dado que se relaja la atomicidad global (otras transacciones pueden entrelazarse y ver estados intermedios), cada subtransacción $T_i$ debe contar con una **Transacción Compensatoria** $C_i$.

* **Garantía del Sistema:** El DBMS garantiza que se ejecutará una de las dos secuencias:
  1. Secuencia Exitosa: $T_1, T_2, \dots, T_n$
  2. Secuencia Compensada (Recuperación hacia atrás / *Backward Recovery*): $T_1, T_2, \dots, T_j, C_j, \dots, C_2, C_1$ (donde $0 \le j < n$).
* **Recuperación hacia Adelante (*Forward Recovery*):** Si se toman puntos de guardado (*save-points*) periódicos y no hay abortos iniciados por el usuario, el sistema puede reintentar persistentemente las transacciones fallidas hasta completar la Saga sin necesidad de compensar.
* **Nivel de Anidamiento:** Las Sagas permiten dos niveles: la Saga global en el nivel exterior y transacciones simples atómicas en el interior.

---

## 3. Matriz Comparativa y Ejes Temáticos Integradores

| Eje Temático | Documentos Clave | Desafío Principal | Solución / Patrón Arquitectónico |
| :--- | :--- | :--- | :--- |
| **Supervisión Humana y Riesgo Cognitivo** | Mitchell et al. (2026), Yan (2026) | Degradación cognitiva, fatiga de aprobación, falla de políticas estáticas (`ask`). | Scaffolding cognitivo, fricción estratégica, interfaces de deliberación, refinamiento progresivo. |
| **Seguridad y Validación en Agentes** | Kumar (2026) | Loopjacking (desacople entre lo aprobado $A$ y lo ejecutado $B$). | Validación canónica en el *sink*, reverificación de argumentos en runtime, inmutabilidad de hilos. |
| **Modelado de Estados y Flujos Agénticos** | LangGraph Docs, Van Mierlo (2020), Harel (1987) | Complejidad de flujos cíclicos, concurrencia, explosión de estados. | Grafo de estados (`StateGraph`), persitencia por hilos (`thread_id`), Statecharts (jerarquía/ortogonalidad). |
| **Integración Multiparadigma** | Carreira et al. (MPM, 2020) | Heterogeneidad de componentes físicos y ciber-físicos. | Modelado explícito multiparadigma, co-simulación con DEVS/FMU, megamodelado FTG+PM. |
| **Resiliencia y Redes Distribuidas** | Featonby (AWS, 2020), Garcia-Molina & Salem (1987) | Fallas transitorias, retries con duplicación, bloqueos de larga duración. | Idempotencia mediante `ClientToken`, patrones de compensación y Sagas ($T_i / C_i$). |

---

## 4. Conclusiones Integradoras para el Desarrollo de Agentes de IA

1. **La Supervisión Humana no es un "Parche" de Seguridad:** Confiar en que un usuario aprobará cada acción mediante prompts binarios es una falsa garantía. Genera *fatiga de aprobación* y abre la puerta a ataques como *Loopjacking*.
2. **Defensa en Profundidad:** La autorización de un agente debe basarse en contratos idénticos desde la interfaz hasta la herramienta de ejecución (*sink*), respaldados por estados inmutables y persistencia determinista (`LangGraph`, `ClientTokens`).
3. **Arquitectura Cíclica y Resiliente:** La integración de agentes autónomos en entornos distribuidos exige adoptar patrones de sistemas distribuidos robustos: **Sagas** para manejar flujos de múltiples pasos con reversión compensatoria, e **Idempotencia** para garantizar que los reintentos ante fallos de red no ejecuten acciones duplicadas.
