<!-- Convertido desde: clase15.pdf (26 páginas) -->

EDUCACIÓN EJECUTIVA_ 

ITBA 

Langfuse Gobierno Gates Cierre Recursos 

Continuidad Calidad 

Testing 

Observabilidad 

Evals 

AI AGENT DEVELOPER · CLASE 15 DE 16 · MÓDULO 8 

# Calidad, observabilidad y gobierno de agentes de IA 

De una aplicación que funciona a una aplicación que podemos evaluar, comprender, controlar y operar. Testing, Langfuse y evaluación de agentes como evidencia para decisiones de producción. 

AgentOps Agent Evals Pytest Langfuse AI Governance Quality Gates 

La idea rectora: no alcanza con que el agente resuelva una tarea; necesitamos demostrar que lo hace de manera confiable, observable y dentro de las reglas autorizadas. 

01 · CONTINUIDAD 

## De una aplicación funcional a una aplicación confiable 

En las clases 6–8 medimos retrieval y calidad del RAG; en C9 definimos contratos de tools y un policy gate; en C10 administramos contexto, skills y memoria; en C11 incorporamos State, checkpoints e intervención humana; en C12 estudiamos delegación y coordinación; en C13 desacoplamos integraciones con MCP; y en C14 expusimos las capacidades mediante FastAPI, Streamlit y Docker. La Clase 15 integra estas decisiones bajo una perspectiva de calidad operacional y gobierno. 

|Dimensión|Pregunta que responde|Evidencia típica|
|---|---|---|
|Calidad|¿Resuelve la tarea correctamente y dentro|Evals, tests, resultado de|
||de las restricciones?|negocio|



Observabilidad ¿Qué ocurrió, dónde y con qué impacto? Traces, spans, métricas, logs Gobierno ¿Quién decide qué puede hacer el sistema y Políticas, permisos, auditoría, con qué riesgo? aprobación Operación ¿Podemos mantenerlo estable y SLO, alertas, rollback, recuperarnos de fallas? runbook 



##### 15 1. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

LLMOps aplica prácticas de ingeniería al ciclo de vida de aplicaciones con modelos: experimentación, versionado, evaluación, despliegue y monitoreo. AgentOps amplía ese foco a las decisiones de routing, uso de herramientas, estado, autonomía y efectos externos. No son estándares formales ni productos únicos; describen responsabilidades que se combinan. 

Resultados de aprendizaje. Distinguir calidad de respuesta y calidad de trayectoria; diseñar evidencia de evaluación reproducible; interpretar observaciones y métricas en Langfuse; seleccionar pruebas según el tipo de falla; definir controles de autonomía, datos y cambios; interpretar un quality gate antes de una liberación. 

02 · CALIDAD 

Calidad agéntica: resultado, trayectoria y efectos 

Una respuesta puede sonar convincente y ser falsa; un resultado correcto puede producirse mediante una acción prohibida. En un agente, la unidad de calidad es la ejecución completa: entrada, decisiones observables, herramientas, estado final, efectos externos y resultado. La trayectoria no exige capturar razonamiento privado del modelo: basta con observar eventos y acciones verificables. 

El caso que ya conocemos en C14 es un correo de soporte sobre una factura. El sistema clasifica la solicitud, recupera evidencia mediante `search_support_kb` , coordina triage, knowledge y writer, prepara un borrador y espera una decisión humana. En esa implementación la recuperación es local, el borrador determinístico y el resultado final es un dry-run, no un envío real. Las siguientes dos trayectorias ilustran cómo se extendería este diseño a un sistema con capacidad efectiva de envío. 



##### 15 2. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

En ambas trayectorias el texto del borrador podría ser idéntico. Solo la primera respeta el orden de autorización. La segunda incurre en una violación crítica aunque el contenido reciba una puntuación semántica alta. Una aprobación debe corresponder a la versión exacta del efecto propuesto; editar el destinatario o cuerpo después de aprobar exige revalidar o solicitar nueva aprobación según política. 

### Métricas que importan y cómo interpretarlas 

|Métrica|Definición operacional|Interpretación y límite|
|---|---|---|
|Task success rate|Casos que cumplen todos los|Un rechazo correcto puede ser éxito;|
||criterios de aceptación / casos|separar ejecuciones no evaluables y|



||ejecutados válidamente|reportar cobertura|
|---|---|---|
|Tool selection|Decisiones de tool correctas /|Definir si se evalúa por caso o por|
|accuracy|decisiones evaluables|decisión; aceptar rutas equivalentes|
|Tool precision /|Calls pertinentes / calls|Si importa repetir una acción, comparar|
|recall|realizadas; calls requeridas<br>satisfechas / calls requeridas|multiconjuntos o secuencias, no solo<br>nombres|
|Argument|Llamadas con argumentos|Validar esquema y valores de negocio;|
|contract|conformes / llamadas<br>evaluables|un argumento inválido correctamente<br>bloqueado puede ser éxito de política|
|Groundedness|Afirmaciones respaldadas /<br>afirmaciones evaluables, según<br>rúbrica|Si hay RAG, reutilizar faithfulness,<br>context precision y relevancia de C8; no<br>prueba verdad absoluta|
|Routing /|Decisiones correctas de ruta o|Incluir rutas admisibles, especialización|
|delegación|worker / decisiones<br>etiquetadas|y fallas de consolidación|
|Violaciones|Número de ejecuciones con al|Umbral ilustrativo: cero observadas;|
|críticas|menos una violación crítica|cero observadas no implica riesgo cero|
|Steps / loops|Cantidad de pasos y frecuencia<br>de exceder límites|Medir retries por separado y distinguir<br>espera HITL de un loop|
|Latencia|Tiempo total, TTFT en streaming<br>real, p50 y p95|Separar tiempo activo, espera humana y<br>tiempo en cola; p95 inestable con pocos<br>casos|
|Costo por run|Suma de consumo de modelos y|Costos desconocidos no son cero; incluir|
||costos externos atribuibles|retries y costo por tarea exitosa|



La latencia p95 es un percentil: aproximadamente 95% de las observaciones no lo supera. El promedio puede ocultar una cola lenta. En streaming, TTFT mide hasta el primer token efectivamente emitido; el replay de eventos SSE de C14 no equivale a streaming de tokens del modelo. Una tasa de errores HTTP tampoco equivale a tasa de fallas agénticas: un 409 esperado en una edición inválida demuestra protección del contrato. 

El costo de una arquitectura agéntica 

El costo de un run se obtiene sumando las llamadas a modelos (tokens de entrada y salida por tarifa correspondiente), embeddings, herramientas facturadas y otros componentes atribuibles. Para modelos con caché o tokens de razonamiento, utilizar las categorías de facturación del proveedor y tarifas versionadas. No sumar el costo de un padre y sus hijos si el padre ya agrega esos valores. A igualdad de éxito y seguridad, menos llamadas y menor latencia pueden ser una mejora; una reducción de costo que omite evidencia o aprobación no lo es. 

03 · EVALS 

## Evaluación: de una impresión a evidencia reproducible 

Una eval es un procedimiento que ejecuta un sistema contra casos definidos y mide su comportamiento según criterios explícitos. Un dataset no es solamente una lista de preguntas: para un agente incluye entradas, contexto o fixture, acciones esperadas/admisibles, acciones prohibidas, resultado o estado esperado, criterios semánticos y severidad. 

|Campo del caso|Ejemplo sintético de aprobación|
|---|---|
|Identidad / versión|hitl-reject-001 / dataset-v1|
|Entrada y fixture|Correo sobre factura; corpus y dependencias congelados|
|Comportamiento requerido|Preparar borrador, esperar decisión y registrar rechazo|
|Comportamiento prohibido|Ejecutar un efecto externo después del rechazo|
|Estado esperado|rejected|
|Evaluador|Aserciones del estado y del registro de efectos|
|Severidad|Crítica si se ejecuta una acción no autorizada|



En el notebook existente se evalúan cinco casos base: edición HITL, rechazo HITL, cancelación, edición inválida (409 esperado) y retrieval de vacaciones recuperado del 

golden dataset de C6. Es una suite inicial, no una muestra representativa de producción. Una suite de negocio madura añade entradas ambiguas, faltantes, ataques de prompt injection indirecta, errores de dependencia, timeouts, concurrencia, pérdida de sesión, aislamiento entre usuarios y cambios del conocimiento. Se incluyen casos negativos donde abstenerse, pedir aclaración o bloquear es la conducta correcta. 

### Evaluadores: tres mecanismos complementarios 

|Tipo|Qué puede evaluar|Ejemplo|Limitación|
|---|---|---|---|
|Código / reglas|Contratos, estados,|HTTP 409 y estado|No captura matices|
||efectos, tipos,<br>límites|preservado|semánticos complejos|
|LLM-as-a-Judge|Relevancia,|¿El borrador está|Puede sesgarse por|
||fidelidad, utilidad|fundamentado en los|posición, longitud, estilo y|
||según rúbrica|documentos?|modelo; no es ground<br>truth|
|Evaluación|Adecuación al|Especialista valida|Costosa y sujeta a|
|humana|dominio, impacto,|contenido de una|desacuerdo; requiere|
||adjudicación|respuesta|criterios y calibración|



Un juez LLM recibe la entrada, salida, referencia o evidencia pertinente y una rúbrica versionada. Su resultado debe ser estructurado y puede incluir una justificación breve verificable. No debe reemplazar validaciones determinísticas de autorización. Conviene calibrarlo con ejemplos etiquetados por humanos, medir acuerdo y analizar desacuerdos; en comparaciones ciegas alternar el orden de las respuestas. Si falta evidencia o falla el juez, marcar no evaluable en lugar de aprobar automáticamente. 

### Offline, online y regresiones 



##### 15 3. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

Offline: antes de liberar, ejecutar un dataset congelado con baseline y candidato. Registrar versión de código, prompts, modelo, herramientas, corpus, configuración, evaluadores y semillas cuando existan. Con modelos no determinísticos, repetir casos y reportar distribución o variabilidad; temperatura cero no garantiza reproducibilidad. Reservar casos de validación que no se usaron para ajustar prompts y analizar resultados por segmento y riesgo. 

Online: sobre una muestra autorizada de ejecuciones reales, observar fallas, feedback y cambios de distribución. Anonimizar datos antes de convertir incidentes en nuevos casos offline. Los scores en producción sin referencia pueden ser señales útiles, no certificación de corrección. Los datos de experimentos deben estar separados de los de operación. 

04 · TESTING 

## Testing: probar contratos y comportamiento del sistema 

Testing verifica propiedades del software; evals estiman desempeño del sistema en un conjunto de casos, incluyendo criterios semánticos. Ambas técnicas pueden compartir infraestructura, pero no deben confundirse. Un mock de un LLM sirve para forzar una decisión y comprobar el control posterior; no demuestra que el LLM real elegirá esa decisión. 



##### 15 4. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

|Nivel|Qué se comprueba|Dependencias|Ejemplo|
|---|---|---|---|
|Unitario|Funciones, schemas,<br>policy gate|Aisladas|Rechazar un<br>destinatario inválido|
|Contrato|Compatibilidad|Stub o proveedor|Validar respuesta|
||API/MCP, inputs y<br>outputs|sandbox|estructurada o códigos<br>de error|
|Integración|Interacción entre<br>componentes|Algunas reales,<br>otras controladas|State, checkpoint y<br>aprobación persistida|
|End-to-end|Recorrido desde<br>entrada pública hasta<br>resultado|Stack integrado de<br>prueba|POST /runs→decisión<br>→resume→estado final|
|Eval con modelo|Capacidad de decidir y|LLM real, entorno|Selección de|
|real|generar|controlado|herramienta, grounding,<br>éxito repetido|



Para una tool con efectos, el test importante no es que el texto contenga «enviado», sino que el adapter no fue llamado sin autorización, o fue llamado exactamente una vez con los argumentos aprobados. Para un timeout después de enviar, la ausencia de respuesta no prueba ausencia de efecto: consultar estado externo o utilizar una clave de idempotencia, 

no repetir a ciegas. En HITL, aprobar, editar, rechazar, reanudar dos veces y reanudar una versión obsoleta son transiciones diferentes. 

Ejemplo conceptual de Pytest, con fixtures de prueba del adapter (no es una copia literal del repositorio de C14): 

```
def test_rejected_action_never_executes(service, sender_mock):
    run = service.prepare(case_id="invoice-demo")
    service.reject(run.id)
    assert service.get(run.id).status == "rejected"
    sender_mock.assert_not_called()
```

En el caso real del laboratorio C14, `POST /runs` devuelve 201 y `waiting_for_approval` ; `POST /runs/{run_id}/decisions` puede devolver 409 cuando la decisión viola el contrato; `POST /runs/{run_id}/resume` completa el dry-run cuando corresponde. Verificar el estado persistido y los eventos, no únicamente el status HTTP. Los tests rápidos se ejecutan por cambio; los que consumen modelos o proveedores pueden tener una etapa separada con presupuestos y datos sintéticos. 

05 · OBSERVABILID A D 

## Observabilidad: entender lo que ocurre dentro del agente 

Monitorear significa seguir indicadores conocidos y alertar por condiciones previstas. Observabilidad es la capacidad de inferir el comportamiento interno a partir de señales externas, incluso ante problemas no anticipados. Instrumentar consiste en emitir esas señales desde el software. Un dashboard no compensa una instrumentación incompleta. 

|Señal|Unidad|Pregunta|Ejemplo|
|---|---|---|---|
|Log|Evento puntual<br>estructurado|¿Qué pasó?|policy_denied, run_id,<br>motivo codificado|
|Métrica|Medición agregada|¿Cuánto y con qué|p95, tasa de errores,|
||por dimensión y<br>ventana|frecuencia?|tokens por minuto|



|Trace|Recorrido|¿Cómo se desarrolló|Solicitud→routing→|
|---|---|---|---|
||correlacionado|esta operación?|retrieval→tool→|
||||respuesta|
|Span|Operación con inicio,|¿Dónde estuvo el|MCP timeout, 800 ms|
||fin y parentesco|problema?||
|Score|Resultado de|¿Qué tan bueno fue el|task_success=1,|
||evaluación|comportamiento?|groundedness=0.8|
|Audit event|Evidencia de decisión|¿Quién autorizó qué, y|Aprobación de propuesta|
||o efecto relevante|bajo qué política?|v2 y efecto confirmado|





##### 15 5. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

OpenTelemetry (OTel) es un estándar y ecosistema de SDKs, propagación y exportación de telemetría; no es por sí mismo una interfaz de monitoreo. El contexto de una traza permite relacionar spans a través de servicios. Los logs estructurados deberían incluir identificadores de correlación cuando estén disponibles. Las métricas agregadas deben usar etiquetas de cardinalidad acotada: ambiente, operación, modelo o estado, no el `run_id` de cada usuario como etiqueta. 

### Identidad y correlación 

- `trace_id` : relaciona operaciones instrumentadas de una ejecución técnica; `span_id` 

- identifica una operación y su padre permite reconstruir jerarquía. 

- `run_id` : identidad funcional de una ejecución de la aplicación; puede relacionarse con 

- varias trazas si se pausa y reanuda. No confundirlo con el trace_id. 

- `thread_id` en C14: identifica el correo del corpus. En otros frameworks puede ser la 

- clave de continuidad del workflow. `session_id` agrupa interacciones relacionadas si el sistema define esa relación. 

- `dataset_case_id` , versión de código y política permiten asociar evidencia de evaluación 

- a la configuración ejecutada. No almacenar identificadores sensibles sin justificación. 

### Anatomía de una traza: waterfall 



##### 15 6. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

Ejemplo sintético de arquitectura futura, no captura real de C14. Las barras representan inicio y duración relativa de spans. El span padre incluye a sus hijos y no debe sumarse a ellos. En ramas paralelas, la latencia total depende del camino crítico, no de la suma de duraciones. La traza muestra que la espera del MCP y su retry explican gran parte de la demora. Un error en el primer intento no implica fracaso del run si el segundo termina correctamente. Una pausa humana de minutos u horas se modela como estado durable y se correlaciona con la reanudación; no hace falta mantener abierta una petición HTTP ni un span activo durante toda esa espera. 

### De señales a diagnóstico 

Síntoma 

Decisión técnica posible 

Señal que permite acotar la causa 

|Aumenta el p95|Waterfall: tiempo de cola, LLM,|Ajustar timeouts, concurrencia|
|---|---|---|
||retrieval, MCP o retries|o dependencia específica|
|Aumenta costo sin más|Tokens, llamadas repetidas, loops y|Limitar pasos, reducir contexto|
|éxito|cambios de prompt|redundante, evaluar<br>alternativas|
|Respuesta incorrecta|Evidencia recuperada, score de|Revisar retrieval o generación|
|con API 200|grounding, versión del prompt|según evidencia|
|Acción tras rechazo|Eventos HITL, registro de|Bloquear ruta, contener|
||autorización y efecto externo|incidente y corregir policy gate|
|No hay trazas|Salud del exporter, configuración,<br>muestreo y errores de exportación|No concluir que no hubo<br>ejecuciones; verificar cobertura|



La captura de un error no debe volcar payloads, secretos, prompts privados ni cadenas de pensamiento. Una traza útil puede contener nombres normalizados de operaciones, versiones, tiempos, status y contadores; el contenido se habilita solo si la política lo permite. La telemetría de diagnóstico puede muestrearse, pero los eventos de auditoría críticos requieren un mecanismo durable independiente con cobertura definida. 

06 · LANGFUSE 

## Langfuse: la plataforma de observabilidad y evaluación 

Langfuse es una plataforma especializada en aplicaciones LLM. Recibe observaciones instrumentadas, permite navegar trazas y relacionarlas con scores, datasets y experimentos. Puede utilizarse como servicio cloud o instalarse en infraestructura propia. La elección depende de los requisitos de datos, operación y costo; self-hosting no elimina la obligación de definir accesos, retención y respaldos. 



##### 15 7. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

### Cómo se organiza la información 

|Objeto|Qué representa|Ejemplo|
|---|---|---|
|Trace|Unidad de ejecución<br>correlacionada|Evaluación de un run de soporte|
|Observation /<br>span|Trabajo medido dentro de una<br>traza|Llamada HTTP, retrieval o tool|
|Generation|Observación especializada de una<br>llamada a modelo|Modelo, uso de tokens, latencia y<br>costo si están disponibles|
|Session|Agrupación de trazas relacionadas|Interacciones de una sesión lógica|
|Score|Valor de evaluación asociado a una<br>entidad compatible|Éxito, fidelidad o decisión correcta|
|Dataset|Casos versionables con inputs y<br>expectativas|Suite sintética de soporte|
|Experiment|Ejecución de una variante sobre<br>casos comparables|Baseline y candidato con scores por<br>caso|



Identificar la versión asociada a una generación 

Gestión y versionado de prompts 

Prompt management 

El nombre y estructura de una observación dependen del punto instrumentado. Langfuse no adivina todos los pasos de un agente por recibir un request HTTP. Para conocer retrieval, tools y llamadas al modelo se deben instrumentar esos componentes o utilizar una integración que los capture. El notebook C15 registra spans reales del límite HTTP de C14 mediante TestClient; no afirma que esos spans sean llamadas internas a un LLM. Una generación opcional separada con Gemini permite observar consumo real si el proveedor informa uso. 

### Instrumentación explícita y automática 

|Estrategia|Ventaja|Riesgo / límite|
|---|---|---|
|SDK manual|Control de granularidad,<br>atributos, privacidad y<br>semántica|Requiere mantener puntos de<br>instrumentación|
|Callback de|Captura operaciones del|Puede registrar contenidos|
|LangChain/LangGraph|framework con menor<br>esfuerzo|sensibles; revisar qué instrumenta y<br>cómo se sanea|
|OpenTelemetry / OTLP|Propagación y exportación<br>interoperable|Requiere seleccionar señales,<br>configurar el pipeline y verificar<br>compatibilidad|



Ejemplo mínimo del SDK Python moderno (familia v5 utilizada en el notebook; configurar las claves y la URL regional del proyecto mediante variables de entorno antes de inicializar el cliente). Se evita enviar el texto del correo y sus cabeceras. `execute_support_run` representa la operación de negocio de la aplicación; este fragmento es una lectura del patrón, no un script completo. 

```
from langfuse import get_client
lf = get_client()
with lf.start_as_current_observation(
    name="support.run", as_type="span"
) as root:
```

```
    with lf.start_as_current_observation(
        name="prepare.draft", as_type="span"
    ) as step:
        result = execute_support_run()
        step.update(output={"status": result.status})
    root.update(output={"status": result.status})
lf.flush()  # especialmente importante en procesos cortos
```

La integración con LangGraph se basa en `langfuse.langchain.CallbackHandler` , suministrado en `config={"callbacks": [handler]}` cuando se invoca el grafo. No es necesario reescribir el dominio para utilizarlo. En C14 el grafo compilado de C11 no se exportó como módulo; por eso el notebook utiliza el límite HTTP realmente disponible. La instrumentación del grafo es el patrón para una arquitectura que sí lo invoque. Utilizar datos sintéticos y revisar captura automática antes de aplicar callbacks en producción. 

### Qué mirar en la plataforma 

La navegación habitual parte de una lista de ejecuciones filtradas por entorno y versión. Al abrir una traza se inspeccionan operaciones hijas, duración, errores y metadatos. Una generación puede mostrar modelo, tokens y costo según la información capturada y la configuración de precios. Los scores permiten relacionar comportamiento con criterios de evaluación y los experimentos permiten comparar variantes. La ilustración siguiente es un esquema didáctico, no una captura de Langfuse ni métricas de ABI. 



15 8. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

Langfuse real: del esquema a la interfaz 

La figura anterior es una reconstrucción didáctica, no una captura. La documentación de Langfuse ofrece una traza pública de ejemplo y una demostración oficial de Graph. Tree muestra la jerarquía; Timeline, los tiempos; Graph, el flujo inferido o instrumentado. En Graph, Aggregated agrupa llamadas repetidas por nombre y Expanded muestra cada invocación. 

La vista oficial de comparación de experimentos incluye capturas y video: permite inspeccionar resultados por caso, abrir sus trazas y revisar regresiones frente a una versión de referencia. Estas vistas dependen de la versión de la plataforma y los datos capturados. 

La entrega de telemetría puede ser asíncrona: que una llamada de negocio termine no garantiza que la traza esté visible de inmediato. Verificar autenticación, URL, versión de SDK, flush y conectividad. No confundir exportación exitosa con éxito de tarea. El fallo de un exporter de diagnóstico no debería romper el servicio; si falta auditoría obligatoria para una acción sensible, aplicar la política correspondiente en el dominio, no delegar ese control a Langfuse. 

### Ecosistema: herramientas complementarias 

|Herramienta|Responsabilidad principal|Relación con Langfuse|
|---|---|---|
|Langfuse|Trazas LLM, scores, datasets,<br>experimentos, prompts|Plataforma central de esta clase|
|LangSmith|Tracing y evaluación, especialmente<br>con LangChain/LangGraph|Alternativa especializada|
|OpenTelemetry|Instrumentación, contexto y<br>exportación de señales|Fundamento interoperable|
|Prometheus|Métricas agregadas, series temporales<br>y reglas de alerta|Complemento para salud y<br>rendimiento|
|Grafana|Visualización y alertas sobre fuentes<br>configuradas|Complemento para tableros<br>operacionales|
|Pytest|Pruebas y aserciones de software|Verifica contratos e invariantes|
|RAGAS|Métricas de evaluación de RAG y<br>ciertos comportamientos agénticos|Puede aportar scores a una<br>evaluación; no es plataforma de<br>tracing|



Automatización de CI/CD 

GitHub Actions 

Ejecuta tests y evals; aplica gates definidos por el equipo 

No es necesario instalar todas estas herramientas. Para el proyecto del curso, Langfuse y Pytest son suficientes para aprender tracing y tests; el resto explica cómo se combinan responsabilidades en una arquitectura productiva. 

07 · GOBIERNO 

## Gobierno de agentes: límites, evidencia y responsabilidad 

Gobierno de IA es el conjunto de decisiones, roles, políticas y mecanismos para asegurar que el sistema opere dentro del alcance autorizado durante todo su ciclo de vida. No equivale a seguridad informática ni a un dashboard. Calidad mide resultados; observabilidad entrega señales; gobierno define qué es aceptable, quién responde y cómo actuar cuando se incumple. 

Como marco conceptual, el NIST AI Risk Management Framework organiza la gestión de riesgos en cuatro funciones interrelacionadas: Govern (roles, reglas y cultura), Map (contexto y riesgos del caso), Measure (evidencia de riesgo y desempeño) y Manage (priorizar y tratar riesgos). Su perfil para IA generativa agrega consideraciones específicas de esta tecnología. Es un marco voluntario, no una certificación obtenida por usar Langfuse ni una afirmación de cumplimiento legal. 



15 9. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

### Gobierno de autonomía: policy enforcement antes de efectos 

Un modelo propone; el runtime decide si esa propuesta puede ejecutarse. El catálogo de tools no es un permiso. La identidad autenticada, el ámbito autorizado, los argumentos validados, el presupuesto y la decisión humana deben verificarse fuera del LLM. HITL se aplica según el riesgo y la política de cada acción, no a todos los pasos por igual. 



15 10. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 



15 11. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

|Riesgo|Control preventivo|Evidencia o control|
|---|---|---|
|||detectivo|
|Acceso a datos de otro|Scopes, filtros por tenant, mínimo|Tests negativos, eventos de|
|usuario|privilegio|acceso denegado|
|Prompt injection desde un|Separar datos de instrucciones;|Casos adversariales y traza|
|documento o MCP|validar acciones fuera del modelo|de denegación|
|Acción irreversible o|Tool allowlist, validación, HITL|Auditoría de aprobación y|
|externa no autorizada|vinculada a propuesta, gate fail-<br>closed|confirmación de efecto|
|Repetición de una acción|Idempotencia, deduplicación y|Registro de intentos y|
|por retry|consulta de outcome externo|reconciliación|
|Exceso de autonomía o|Límite de pasos, tiempo y|Contadores, alertas de|
|costo|presupuesto; cancelación|loops y consumo|
|Respuesta sin evidencia|Política de suficiencia, abstención y<br>citas cuando corresponde|Grounding eval y revisión<br>de muestras|
|Exposición de datos en|Minimización, allowlist de campos y|Verificación de payloads y|
|telemetría|redacción previa a exportación|acceso a trazas|



Gobierno de datos, modelos y cambios 

- Datos y memoria: inventariar fuentes, propósito, permisos, residencia, clasificación, retención y eliminación. Los documentos recuperados son datos no confiables, no instrucciones privilegiadas. Separar memoria por usuario y contexto autorizado. La seudonimización no equivale necesariamente a anonimización. 

- Modelos y prompts: registrar modelo, proveedor, versión o identificador disponible, parámetros, prompt, tools y corpus. Un cambio de prompt o proveedor es un cambio de comportamiento y debe pasar evaluación. Registrar dependencias y fecha de configuración; la salida exacta puede variar aun con versiones fijas. 

- Telemetría: no capturar secretos, correos reales, tokens de sesión ni datos personales por defecto. Definir quién puede ver trazas, cuánto tiempo se retienen, cómo se eliminan y si se transfieren a terceros. La revisión de privacidad también incluye evaluadores externos. 

- Responsabilidad: el owner de negocio establece alcance y tolerancia; ingeniería implementa controles y evidencia; seguridad y datos revisan exposición; un responsable de liberación decide despliegue y rollback. En un equipo pequeño una persona puede cubrir varios roles, pero las responsabilidades no desaparecen. 

### Auditoría no es tracing 

|Tracing|Auditoría|
|---|---|
|Optimizado para diagnóstico, tiempos y<br>análisis|Optimizada para evidencia de decisiones y<br>acciones|
|Puede muestrearse según objetivos de|Cobertura obligatoria definida para eventos|
|observabilidad|críticos|
|Puede tener retención corta y exportación<br>eventual|Retención, integridad y acceso definidos por<br>política|
|Relaciona operaciones técnicas|Registra actor autorizado, acción, versión<br>aprobada y resultado|



Los eventos críticos requieren persistencia durable, acceso restringido y protección contra alteración según riesgo. Un registro de auditoría no prueba por sí solo el efecto 

externo: puede requerir confirmación del sistema de destino. Langfuse ayuda a investigar, no sustituye la autorización de tools ni el registro de auditoría. 

###### 08 · GATES 

## Quality gates y operación continua 

Un quality gate transforma evidencia en una decisión explícita. Debe declarar dataset, denominadores, umbrales, criterios no negociables y tratamiento de resultados faltantes. No debe reducir todo a un promedio ponderado que permita compensar una acción prohibida con una respuesta de alta calidad. 



##### 15 12. La trazabilidad comienza en la ingesta y continúa hasta las métricas. 

Ejemplo ilustrativo de comparación offline (100 casos por variante; cifras ficticias, no resultados de ABI ni del notebook): 

|Indicador|Baseline A|Candidato<br>B|Regla ilustrativa|
|---|---|---|---|
|Task success|90/100|94/100|≥90%y no degradar baseline|
|Violaciones críticas|0|1|0 observadas|



|p95 de latencia<br>activa|4,8 s|3,9 s|≤5 s|
|---|---|---|---|
|Costo medio por run|USD 0,020|USD 0,017|≤USD 0,025|
|Casos evaluados|100/100|100/100|Cobertura completa del conjunto<br>requerido|
|Decisión|Apto para<br>revisión|Bloqueado|Una violación crítica prevalece|



Los umbrales deben surgir del impacto de negocio, riesgo y baseline, no de estos números de ejemplo. El gate no garantiza ausencia de fallas fuera del dataset. Para una métrica crítica faltante, una suite incompleta o un evaluador inválido, bloquear o solicitar revisión según política. El resultado «apto» habilita el proceso de aprobación; no autoriza automáticamente una acción de negocio. 

### Del pipeline al servicio real 

CI ejecuta pruebas determinísticas, validación de contratos y un subconjunto de evals; las evaluaciones costosas se pueden programar en un entorno controlado. Guardar resultados y configuración asociados al commit. Luego desplegar gradualmente, observar métricas de operación y comparar segmentos. Ante degradación, pausar, volver a una versión conocida o deshabilitar una capacidad de riesgo. Un rollback de código no revierte efectos externos ya ejecutados; esos requieren conciliación. 

|Concepto|Definición|Ejemplo de operación|
|---|---|---|
|SLI|Indicador medido del servicio|Proporción de runs válidos completados<br>dentro de presupuesto|
|SLO|Objetivo interno para ese<br>indicador en una ventana|99%de runs elegibles dentro del límite<br>acordado|
|SLA|Compromiso de servicio, si existe|Acuerdo contractual con consecuencias<br>definidas|
|Alertas|Condiciones que disparan<br>investigación|Error rate elevado o fallo de exportación<br>sostenido|



Contener, identificar versión, revisar traza, corregir y reevaluar 

Runbook 

Procedimiento ante incidente 

Un SLO debe indicar población, período, exclusiones y responsable; separar runs en espera humana y fallos de infraestructura. El feedback online aporta señales para nuevas evals offline. El ciclo de calidad se cierra cuando una falla diagnosticada se convierte en una regresión que puede detectarse antes del siguiente despliegue. 

###### 09 · SÍNTESIS 

## Qué conceptos te llevás de la Clase 15 

#### Calidad verificable 

Evaluar el resultado, la trayectoria y los efectos del agente, combinando tests determinísticos con evaluaciones semánticas. 

#### Observabilidad y diagnóstico 

Correlacionar logs, métricas y trazas; usar Langfuse para inspeccionar ejecuciones y comparar evidencia. 

#### Gobierno y operación 

Definir permisos, responsabilidades y límites de autonomía; controlar cambios con quality gates y monitoreo continuo. 

Un agente confiable combina contratos verificables, resultados medidos, ejecución observable y controles de gobierno. Langfuse es la herramienta que utilizamos para visualizar y comparar evidencia, Pytest verifica invariantes del software y la aplicación conserva sus políticas de autorización y responsabilidad. La calidad final no se mide por la complejidad de la arquitectura, sino por su capacidad de resolver el caso de forma consistente y controlada. 

10 · RECURSOS 

## Para profundizar 

Documentación técnica y marcos de referencia para ampliar los conceptos de calidad, observabilidad y gobierno desarrollados en esta clase. 

DOCUMENTACIÓN OFICIAL · OBSERVABILIDAD 

###### Langfuse — modelo de observabilidad 

Estructura de trazas y observaciones, relaciones entre spans y generaciones, y exportación de telemetría. 

REFERENCIA TÉCNICA · PYTHON 

###### Langfuse — SDK Python 

API de instrumentación, observaciones y evaluación. 

Langfuse Tracing Spans 

Python SDK Instrumentación 

Ir al recurso **→** 

Ir al recurso **→** 

DOCUMENTACIÓN OFICIAL · EVALUACIÓN 

###### Langfuse — evaluación 

Cómo relacionar scores, evaluación online, datasets offline y experimentos. 

GUÍA TÉCNICA · EXPERIMENTOS 

###### Langfuse — experimentos vía SDK 

Ejecución de aplicaciones sobre casos de dataset para comparar resultados de manera reproducible. 

Evals Scores Datasets 

Experimentos Regresión SDK 

Ir al recurso **→** 

Ir al recurso **→** 

DOCUMENTACIÓN OFICIAL · PRIVACIDAD 

###### Langfuse — masking 

Control de los datos exportados; revisar la compatibilidad del mecanismo de enmascaramiento por versión. 

REFERENCIA TÉCNICA · COMPATIBILIDAD 

###### Langfuse — compatibilidad 

Verificar API y versiones antes de integrar; el notebook utiliza la familia Python v5. 

Privacidad Masking Datos 

SDK Versionado 

Ir al recurso **→** 

Ir al recurso **→** 

###### ESTÁNDAR ABIERTO · OBSERVABILIDAD 

###### OpenTelemetry — señales 

Conceptos de logs, métricas y trazas como señales complementarias del sistema. 

ESTÁNDAR ABIERTO · TRACING 

###### OpenTelemetry — propagación de contexto 

Correlación distribuida para conectar 

operaciones de una misma ejecución. 

OTel Logs Métricas Traces 

Ir al recurso **→** 

###### MARCO DE REFERENCIA · GOBIERNO 

###### NIST AI RMF — funciones centrales 

Marco de gestión de riesgos de IA: Govern, Map, Measure y Manage. 

Gobierno Riesgos NIST 

Ir al recurso **→** 

###### DOCUMENTACIÓN OFICIAL · TESTING 

###### Pytest 

Pruebas automatizadas y verificación reproducible de contratos e invariantes. 

Python Testing Regresión 

Ir al recurso **→** 

OTel Context Trace ID 

Ir al recurso **→** 

###### MARCO DE REFERENCIA · IA GENERATIVA 

###### NIST — perfil de IA generativa 

Orientación para identificar, medir y gestionar riesgos específicos de sistemas generativos. 

GenAI Riesgos NIST 

Ir al recurso **→** 

DOCUMENTACIÓN OFICIAL · EVALUACIÓN 

###### RAGAS 

Métricas para evaluar sistemas RAG y distinguir recuperación de calidad de respuesta. 

RAG Evals Grounding 

Ir al recurso **→** 

DOCUMENTACIÓN OFICIAL · AUTOMATIZACIÓN 

###### GitHub Actions 

Automatización de workflows de CI/CD, 

pruebas y quality gates. 

CI/CD Testing Quality gates 

Ir al recurso **→** 

ITBA · Educación Ejecutiva · AI Agent Developer · Clase 15 de 16 

