<!-- Convertido desde: Clase_01_Fundamentos_IA_Generativa_y_Tokenomics.pdf (26 páginas) -->

**MÓDULO 1 — FUNDAMENTOS DE LLMS Y COMUNICACIÓN ESTRUCTURADA · CLASE 1** 

# Fundamentos de IA Generativa y Tokenomics 

En esta clase construimos el mapa mental que sostendrá todo el curso: qué hace realmente un modelo de lenguaje, cómo procesa tokens, por qué Transformer cambió la disciplina y cómo evaluar costo, latencia y calidad. La clase termina con una primera aplicación funcional conectada a Gemini. 



<!-- Start of picture text -->
LLMs Transformers Tokens Tokenomics Google GenAI SDK<br>Comprender Medir Construir<br>Distinguir qué hace un Relacionar tokens, Realizar una llamada real<br>LLM, qué no hace y dónde contexto, latencia y costo a Gemini y observar su<br>aparecen sus límites consumo<br>Edición completa para PDF: incluye todas las pestañas, pasos, respuestas, definiciones y ambas caras de las<br>tarjetas interactivas.<br><!-- End of picture text -->

###### PARTE 1 

### El mapa de la IA generativa 

Antes de programar agentes necesitamos entender su componente central: el modelo de lenguaje. Un agente puede incorporar tools, skills, memoria y reglas de ejecución, pero sigue dependiendo de un modelo que interpreta contexto y predice una salida. 

#### **Recorrido de la clase — temático** 

|**Bloque temático**|**Resultado esperado**|
|---|---|
|Apertura y mapa de sistemas con LLMs|Distinguir chatbot, workflow, agente y multiagente|
|Intuición de Transformer|Explicar atención e inferencia sin recurrir a matemática avanzada|
|Pausa|Descanso|
|Tokens, contexto y tokenomics|Estimar consumo y costo de un caso de uso|
|Laboratorio con Gemini API|Ejecutar y medir una primera aplicación con un LLM|
|Cierre y comprobación|Integrar los aprendizajes y verificar el entregable|



#### **¿Qué es un modelo de lenguaje?** 

Un modelo de lenguaje (Sistema que estima qué secuencia de tokens es más probable a partir de un contexto de entrada. No consulta una respuesta almacenada: calcula la continuación.) Recibe contexto, calcula probabilidades y genera una continuación token a token. 

Esta definición parece simple, pero tiene consecuencias profundas: 

   - puede producir texto nuevo que nunca estuvo escrito exactamente así; 

   - puede adaptar una respuesta al contexto recibido; 

   - puede generar una afirmación lingüísticamente convincente aunque sea incorrecta; 

   - no tiene acceso automático a información privada, actualizada o externa; 

   - una misma entrada puede producir resultados diferentes; 

   - la calidad de la aplicación depende también del contexto, las herramientas y los controles que rodean al modelo. 

- 💡 Un LLM es un componente probabilístico dentro de una aplicación. No es por sí solo una base de datos, un buscador, una calculadora confiable ni un agente completo. 

#### **¿Qué es un agente de IA?** 

Un agente de IA (Un agente de IA es una aplicación basada en IA que decide dinámicamente qué hacer a continuación —usando contexto, herramientas, memoria, estado y reglas de control— para avanzar hacia un objetivo bajo límites definidos.) No es simplemente un chatbot con mejor conversación. Es una arquitectura que combina modelo, contexto, herramientas y criterios de decisión para avanzar hacia un resultado. 

La definición operativa que vamos a usar durante todo el curso es: 

Un agente de IA es una aplicación basada en IA que decide dinámicamente qué hacer a continuación —usando contexto, herramientas, memoria, estado y reglas de control— para avanzar hacia un objetivo bajo límites definidos. 

El ciclo mínimo de un agente puede pensarse así: 

Esta idea separa tres conceptos que suelen mezclarse: 

   - **El modelo no es el agente:** el LLM genera y razona sobre texto, pero no define por sí solo la arquitectura. **La herramienta no convierte automáticamente al sistema en agente:** puede haber APIs o funciones dentro de un workflow fijo sin autonomía real. 

   - **La autonomía tiene grados:** algunos agentes solo eligen entre pocas herramientas; otros planifican, recuerdan, delegan, piden revisión humana o coordinan múltiples pasos. 

- ✨ En esta clase usamos “agente” como mapa integrador del curso. No necesitamos implementar todavía un agente completo; necesitamos entender qué piezas lo componen y por qué las vamos a estudiar. 

#### **Infografía: el agente como integrador del curso** 





<!-- Start of picture text -->
📘 Parte del curso 🤖 Pieza del agente que construye<br>→<br>🧠 Fundamentos, modelos y tokenomics Motor cognitivo, costo y límites<br>→<br>✍ Prompting y structured outputs Instrucciones, formato y comportamiento<br>→<br>🐍 Python profesional, APIs y configuración Integración con sistemas externos<br>→<br>🔎 Embeddings, vectorstores y RAG Conocimiento, recuperación y contexto<br>→<br>📊 Evaluación de RAG y respuestas Criterios de calidad y evidencia<br>→<br>🛠 Tools y Agentic RAG Capacidad de acción y selección de herramientas<br>→<br>🧭 Skills, memoria, estado y HITL Continuidad, control y supervisión humana<br>→<br>🕸 Multiagente y MCP Coordinación e integración estandarizada<br>→<br>🚀 Deploy, testing y observabilidad Operación real, monitoreo y mejora continua<br><!-- End of picture text -->

💡 La pregunta que nos va a acompañar en cada clase es: ¿qué pieza nueva necesitamos para que una aplicación con LLM se acerque más a un agente confiable, útil y operable? 

#### **Cuatro niveles que no debemos confundir** 

###### **Chatbot** 

Recibe un mensaje y genera una respuesta conversacional. 

- **Decisión principal:** qué texto responder. 

**Estado:** normalmente limitado al historial. 

**Acciones externas:** no necesariamente. 

**Ejemplo:** asistente que responde preguntas generales. 

###### **Workflow con LLM** 

Combina pasos definidos por el desarrollador con una o más llamadas al modelo. 

- **Decisión principal:** el código fija la secuencia de pasos; el modelo solo decide qué poner dentro de cada paso. 

- **Estado:** explícito y controlado por el código. 

- **Acciones externas:** previstas por la aplicación. 

- **Ejemplo:** clasificar un reclamo y redactar una respuesta según su categoría. 

###### **Agente** 

El modelo controla el bucle: en cada vuelta decide qué hacer, con qué herramienta, y si ya terminó. 

- **Decisión principal:** próximo paso y cuándo detenerse, según el resultado del paso anterior. 

- **Estado:** puede persistir entre pasos o sesiones. 

- **Acciones externas:** consulta o modifica sistemas mediante tools. 

- **Ejemplo:** investigar un problema, consultar documentación y crear un ticket. 

###### **Sistema multiagente** 

Distribuye el trabajo entre agentes con responsabilidades diferentes. 

   - **Decisión principal:** qué agente debe resolver cada subtarea. **Estado:** compartido, aislado o coordinado por un supervisor. **Acciones externas:** distribuidas entre especialistas. 

   - **Ejemplo:** un supervisor coordina investigación, análisis y redacción. 

- ✨ En este curso no vamos a llamar “agente” a cualquier chatbot. La autonomía aparece cuando el sistema puede seleccionar acciones o recorridos en función del estado y del objetivo. 

#### **Del aprendizaje automático a los modelos fundacionales** 

La evolución relevante para este curso puede resumirse así: 



|**Etapa**|**Descripción**|**Ejemplo simple para alumnos**|
|---|---|---|
|Modelos especializados|Entrenados para una tarea concreta, como clasificación o<br>predicción.|Un modelo que predice si un cliente va a<br>cancelar un servicio.<br>**→**|
|Redes secuenciales|Procesaban texto en orden, manteniendo una<br>representación limitada del pasado.|Un modelo que lee una frase palabra por<br>palabra para predecir la siguiente.<br>**→**|
|Transformers|Permitieron relacionar posiciones de una secuencia de<br>forma más directa y paralelizable.|Un modelo que relaciona distintas partes<br>de un texto al mismo tiempo.<br>**→**|
|Modelos fundacionales|Entrenados sobre grandes volúmenes de datos y<br>adaptables a múltiples tareas mediante contexto e<br>instrucciones.|GPT, Gemini o Claude respondiendo<br>distintas tareas con instrucciones.<br>**→**|
|Sistemas agénticos|Combinan modelos con herramientas, memoria, estado,<br>reglas y supervisión.|Un asistente que consulta documentos, usa<br>una API, guarda estado y crea un ticket.<br>**→**|



#### **Capacidades y límites** 

🧠 

###### **Modelo** 

📚 

###### **Contexto** 

Componente estadístico entrenado para transformar entradas en salidas. Sus parámetros capturan patrones aprendidos durante el entrenamiento. 

Información disponible para el modelo durante una ejecución. Incluye instrucciones, conversación, documentos recuperados y resultados de tools. 

_Un modelo recibe una pregunta y genera una respuesta token a token._ 

_Dos llamadas al mismo modelo pueden responder distinto si reciben contextos diferentes._ 

## 🎲 

###### **Probabilidad** 

## 🧩 

###### **Aplicación** 

El modelo asigna probabilidades a posibles tokens siguientes. La generación selecciona tokens aplicando una estrategia de muestreo. 

_Una temperatura baja suele producir respuestas más consistentes; una alta aumenta la variabilidad._ 

Sistema de software que rodea al modelo con datos, herramientas, validaciones, interfaces y reglas de negocio. 

_Un agente de soporte combina un LLM con búsqueda, tickets, memoria y aprobación humana._ 

#### **Actividad de diagnóstico** 

Para cada caso, indicá si conviene comenzar con un chatbot, un workflow, un agente o un sistema multiagente. Justificá la decisión en una oración. 

1. Extraer nombre, fecha y monto de una factura. 

2. Responder preguntas sobre un manual interno. 

3. Consultar el estado de un pedido y crear un reclamo si está demorado. 

4. Investigar un mercado, analizar competidores y producir un informe ejecutivo. 

5. Clasificar automáticamente correos en cinco categorías conocidas. 

⚠ No elijas una arquitectura por moda. Cada grado adicional de autonomía aumenta costo, latencia, superficie de error y dificultad de evaluación. 

### PARTE 2 La intuición detrás de Transformer 

Transformer es la arquitectura que hizo posible entrenar modelos capaces de relacionar información distante dentro de una secuencia y procesar grandes volúmenes de datos con mayor paralelismo. 

#### **El problema de procesar una secuencia** 

Una oración no es solamente una lista de palabras. Cada término cambia de significado según los demás: 

“El banco rechazó la operación porque detectó un riesgo.” 

Para interpretar “banco”, el sistema necesita relacionarlo con “operación” y “riesgo”. Para comprender “la”, debe reconocer a qué elemento hace referencia. En documentos largos, esas relaciones pueden encontrarse a mucha distancia. 

Las arquitecturas recurrentes procesaban la secuencia paso a paso. Esto generaba dos problemas principales: 

- dificultad para conservar dependencias lejanas; 

- entrenamiento poco paralelizable, porque cada paso dependía del anterior. 

#### **Self-Attention: relacionar cada token con el contexto** 

El mecanismo de Self-Attention (Proceso mediante el cual cada token pondera la relevancia de los demás tokens de la misma secuencia para construir una representación contextual.) 

Para cada token se generan tres representaciones: 

- **Query (Q):** qué información está buscando este token; 

**Key (K):** qué información ofrece cada token; 

- **Value (V):** qué contenido aporta si resulta relevante. 

Podemos pensarlo como una búsqueda interna: 

1. La Query de un token se compara con las Keys de los demás. 

2. Las coincidencias producen puntajes de atención. 

3. Los puntajes se normalizan. 

4. Se combinan los Values según su importancia. 

5. El token obtiene una representación enriquecida por el contexto. 

- 💡 Atención no significa que el modelo “comprenda” como una persona. Es una operación matemática aprendida que pondera relaciones útiles para la tarea. 

#### **Ejercicio visual de atención** 

Analizá esta oración: 

“María guardó el informe en la carpeta porque **lo** necesitaba para la reunión.” 

Preguntas: 

1. ¿Con qué palabras debería relacionarse principalmente “lo”? 

2. ¿Qué ocurriría si solo observáramos la palabra inmediatamente anterior? 

3. ¿Qué relaciones adicionales podrían aprender diferentes cabezas de atención? 

#### **Multi-Head Attention** 

Una sola relación no alcanza para representar todos los aspectos de una secuencia. Por eso se utilizan múltiples cabezas de atención, capaces de aprender patrones diferentes: 

- referencias entre pronombres y sustantivos; 

- relaciones sintácticas; 

- proximidad semántica; 

- dependencias entre entidades; 

- estructura de una instrucción; 

- relación entre pregunta y evidencia. 

Los resultados de esas cabezas se combinan para construir una representación más rica. 

#### **¿Cómo conoce el orden?** 

La atención por sí sola no incorpora automáticamente el orden de los tokens. Los modelos agregan información posicional para distinguir secuencias como: 

- “El cliente llamó al banco”. 

- “El banco llamó al cliente”. 

No profundizaremos hoy en sus fórmulas. Lo importante es conservar esta intuición: 



**Del prompt a la respuesta** 

El proceso de inferencia puede resumirse en seis pasos: 

1. La aplicación construye el contexto de entrada. 

2. El tokenizer transforma el contenido en tokens. 

3. El modelo calcula representaciones contextuales. 

4. Produce probabilidades para el token siguiente. 

5. La estrategia de generación selecciona un token. 

6. El ciclo se repite hasta completar la respuesta o alcanzar un límite. 

#### **Temperature y variabilidad** 

La temperatura modifica cómo se utilizan las probabilidades durante la generación: 

   - **temperatura baja:** favorece tokens con mayor probabilidad y respuestas más estables; 

   - **temperatura intermedia:** equilibra consistencia y variedad; 

   - **temperatura alta:** aumenta diversidad, pero también riesgo de desviaciones. 

- 🧮 **Estimador pedagógico:** temperatura baja prioriza consistencia; temperatura alta aumenta variabilidad. Para extracción, clasificación, RAG y selección de tools, empezá con valores bajos y ajustá solo si necesitás diversidad. 

- ✨ En extracción, clasificación, RAG y selección de tools suele convenir priorizar consistencia. La creatividad no siempre es una ventaja. 

##### 🎛 **Probá temperature y max_tokens** 

**TEMPERATURE: 0.2** 

Máxima consistencia. Ideal para extracción, clasificación, RAG y selección de tools. 

###### **MAX_TOKENS: 256** 

Permite respuestas de longitud moderada. Suficiente para análisis y explicaciones concisas. 

#### **Comprobación de comprensión** 

###### **MODELO MENTAL DE TRANSFORMER** 

Puedo explicar por qué una oración no debe procesarse como palabras aisladas 

Puedo describir Query, Key y Value sin utilizar fórmulas 

Entiendo que varias cabezas pueden aprender relaciones diferentes 

Puedo explicar por qué el modelo genera un token por vez 

Entiendo que temperatura no agrega conocimiento al modelo 

###### PARTE 3 

### Tokens, contexto y tokenomics 

Los modelos no reciben palabras directamente: reciben tokens. Esa unidad afecta límites, latencia y costo, por lo que debe tratarse como una decisión de ingeniería. 

#### **¿Qué es un token?** 

Un token (Unidad de texto que procesa un modelo. Puede ser una palabra, parte de una palabra, un signo de puntuación o un espacio — no coincide necesariamente con una palabra.) 

###### Ejemplos conceptuales: 

una palabra frecuente puede ocupar un token; 

   - una palabra infrecuente puede dividirse en varios; 

   - puntuación, espacios y código también consumen tokens; 

   - idiomas y formatos distintos pueden producir relaciones diferentes entre palabras y tokens. 

- ⚠ Las reglas aproximadas sirven para presupuestar, pero no reemplazan el contador del tokenizer o de la API del modelo elegido. 

🧮 **Estimador pedagógico:** una estimación rápida ayuda a presupuestar contexto, latencia y costo, pero la medición final debe hacerse con el tokenizer o la API del modelo elegido. 

🧮 **Estimá los tokens de tu propio texto PEGÁ O ESCRIBÍ UN TEXTO DE EJEMPLO** 



<!-- Start of picture text -->
Escribí acá el prompt o mensaje que querés estimar.<br>PRECIO INPUT (USD / 1M TOKENS) PRECIO OUTPUT (USD / 1M TOKENS)<br>0.15 0.60<br>51 14 $0.000010 $0.10<br>CARACTERES TOKENS ESTIMADOS COSTO POR LLAMADA COSTO CADA 10.000<br>LLAMADAS<br><!-- End of picture text -->

Estimación aproximada (~3.8 caracteres por token) asumiendo una respuesta de longitud similar a la entrada. No reemplaza el tokenizer oficial del modelo. 

#### **Ventana de contexto** 

La ventana de contexto (Cantidad máxima de tokens que el modelo puede considerar en una ejecución. Funciona como un presupuesto compartido entre la instrucción, el historial y la respuesta.) 

Puede incluir: 

instrucciones del sistema; 

- mensaje del usuario; 

- historial de conversación; 

- ejemplos; 

- documentos recuperados; 

- schemas de tools; 

- resultados de herramientas; 

- respuesta generada. 

Una ventana amplia no elimina la necesidad de diseñar el contexto. Incluir información irrelevante puede: 

- aumentar el costo; 

- incrementar la latencia; 

- ocultar evidencia importante; 

- generar contradicciones; 

- dificultar la evaluación. 

#### **Tokenomics: costo de una ejecución** 

En la mayoría de las APIs, input y output tienen precios diferentes. Algunos proveedores también distinguen tokens almacenados en caché, procesamiento por lotes o modalidades especiales. 

La fórmula básica es: 

**TEXT** `costo = (tokens_input / 1.000.000) × precio_input + (tokens_output / 1.000.000) × precio_output` 

Para un sistema completo: 



<!-- Start of picture text -->
costo_mensual = costo_promedio_por_ejecución TEXT<br>              × ejecuciones_por_usuario<br>              × usuarios_activos<br>              × días_de_uso<br><!-- End of picture text -->

#### **Calculadora reproducible de costos** 

Los valores de precio son variables deliberadamente. Deben completarse con la página oficial del proveedor al momento de realizar el análisis. 



<!-- Start of picture text -->
🧮  Probá la calculadora en vivo<br>TOKENS DE ENTRADA TOKENS DE SALIDA<br>2500 600<br>PRECIO INPUT (USD / 1M TOKENS) PRECIO OUTPUT (USD / 1M TOKENS)<br>0.15 0.60<br>$0.0004 $0.0004 $0.0007<br>COSTO INPUT COSTO OUTPUT COSTO TOTAL<br>Los precios de ejemplo son ilustrativos. Reemplazalos por los valores oficiales vigentes del proveedor elegido.<br><!-- End of picture text -->

**PYTHON** `def costo_llm( tokens_input: int, tokens_output: int, precio_input_millon: float, precio_output_millon: float, ) -> dict[str, float]: """Calcula el costo estimado de una ejecución.""" costo_input = tokens_input / 1_000_000 * precio_input_millon costo_output = tokens_output / 1_000_000 * precio_output_millon return { "costo_input": costo_input, "costo_output": costo_output, "costo_total": costo_input + costo_output, } # Reemplazá estos precios con los valores oficiales vigentes. estimacion = costo_llm( tokens_input=2_500, tokens_output=600, precio_input_millon=0.00, precio_output_millon=0.00, ) print(estimacion)` 

#### **Del costo por llamada al costo de un agente** 

Un chatbot sencillo puede realizar una llamada por mensaje. Un agente puede realizar varias: 

```
Solicitud del usuario
  ├─ llamada 1: decidir próximo paso
  ├─ tool: recuperar información
  ├─ llamada 2: interpretar resultado
  ├─ tool: consultar una API
  └─ llamada 3: construir respuesta final
```

**TEXT** 

Por eso, la estimación de un agente debe considerar: 

cantidad promedio de pasos; 

- tokens acumulados entre pasos; 

- schemas de tools enviados al modelo; 

- resultados incorporados al contexto; 

- reintentos y errores; 

- llamadas de evaluación; 

- uso de modelos diferentes para tareas diferentes. 

#### **Actividad: estimar antes de construir** 

Elegí un caso de uso y completá: 

**Variable Estimación inicial** Usuarios activos por día Ejecuciones por usuario Llamadas al modelo por ejecución Tokens de entrada por llamada Tokens de salida por llamada Costo diario estimado Costo mensual estimado 

Luego respondé: 

1. ¿Qué supuesto genera mayor incertidumbre? 

2. ¿Qué podrías medir con un prototipo? 

3. ¿Qué cambio reduciría costo sin destruir calidad? 

🧾 

###### **Input tokens** 

✍ 

###### **Output tokens** 

Tokens enviados al modelo en instrucciones, mensajes, documentos, schemas y resultados previos. 

Tokens generados por el modelo como respuesta visible o como salida estructurada. 

_Un historial largo se vuelve a incluir y aumenta el input de la siguiente llamada._ 

_Limitar la extensión de un resumen reduce tokens de salida y latencia._ 

🪟 

###### **Context window** 

💰 

###### **Tokenomics** 

Presupuesto máximo de tokens que el modelo puede considerar en una ejecución. _Instrucciones, historial, documentos y respuesta compiten por el mismo espacio._ 

Análisis del consumo, costo y valor económico de utilizar modelos dentro de una solución. 

_Comparar costo mensual, calidad y latencia antes de seleccionar un modelo._ 

###### PARTE 4 

### Laboratorio — Primera aplicación con Gemini 

El objetivo del laboratorio es completar el primer incremento del proyecto del curso: un cliente de LLM funcional que pueda configurarse, contar tokens y registrar el uso de una respuesta. 

#### **Resultado esperado** 

Al finalizar deberías tener: 

```
ai-agent-developer/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── clase01/
    ├── primera_llamada.py
    └── experimento_tokens.py
```

**TEXT** 

🚨 La API key nunca debe escribirse dentro del código, una notebook, una captura de pantalla o un repositorio. En la Clase 3 profundizaremos la gestión profesional de credenciales. 

#### **Preparación del proyecto** 

###### **1 Creá la carpeta de trabajo** 

##### **Creá la carpeta de trabajo** 

Usá una carpeta que puedas conservar durante las 16 clases. 

```
mkdir ai-agent-developer
cd ai-agent-developer
mkdir clase01
```

**BASH** 

###### ✓ **VERIFICACIÓN** 

la terminal debe estar ubicada dentro de `ai-agent-developer`. 

###### **2 Creá y activá un entorno virtual** 

##### **Creá y activá un entorno virtual** 

Si ya lo preparaste en el precurso, podés reutilizarlo. 

```
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate
```

**BASH** 

✓ **VERIFICACIÓN** 

el prompt debe mostrar `(.venv)` y `python --version` debe responder sin error. 

**3 Instalá las dependencias oficiales** 

##### **Instalá las dependencias oficiales** 

Utilizaremos el Google GenAI SDK y `python-dotenv` . 

```
python -m pip install --upgrade google-genai python-dotenv
python -m pip freeze > requirements.txt
```

**BASH** 

✓ **VERIFICACIÓN** 

`python -m pip show google-genai` debe mostrar el paquete instalado. 

**4 Creá una API key en Google AI Studio** 

##### **Creá una API key en Google AI Studio** 

Guardala temporalmente en un lugar seguro y no la compartas. 

- ✓ **VERIFICACIÓN** 

debés contar con una clave habilitada para Gemini API. 

**5 Configurá variables de entorno** 

##### **Configurá variables de entorno** 

Creá `.env` , `.env.example` y `.gitignore` en la raíz. 

```
# .env — contiene valores reales y NO se comparte
GEMINI_API_KEY=tu_clave_real
GEMINI_MODEL=gemini-3.1-flash-lite
# .env.example — se comparte, pero no contiene secretos
GEMINI_API_KEY=
GEMINI_MODEL=gemini-3.1-flash-lite
# .gitignore
.env
.venv/
__pycache__/
*.pyc
```



<!-- Start of picture text -->
TEXT<br><!-- End of picture text -->

✓ **VERIFICACIÓN** 

- `.env` debe figurar dentro de `.gitignore` antes de crear un repositorio. 

💡 El nombre del modelo se configura mediante `GEMINI_MODEL` para poder actualizarlo sin modificar el código. Si el modelo sugerido cambia, reemplazá solamente el valor del entorno. 

#### **Primera llamada** 

Guardá este código como `clase01/primera_llamada.py` . 

```
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")
if not api_key:
    raise RuntimeError(
        "Falta GEMINI_API_KEY. Creá el archivo .env antes de continuar."
    )
client = genai.Client(api_key=api_key)
prompt = """
Explicá en no más de 80 palabras la diferencia entre
un chatbot y un agente de IA. Incluí un ejemplo de cada uno.
""".strip()
response = client.models.generate_content(
    model=model,
    contents=prompt,
    config=types.GenerateContentConfig(
        system_instruction=(
            "Sos docente de ingeniería de IA. "
            "Respondé con precisión, claridad y sin exageraciones."
        ),
        temperature=0.2,
        max_output_tokens=300,
    ),
)
print("MODELO:", model)
print("\nRESPUESTA:\n")
print(response.text)
```

###### **PYTHON** 

Ejecutá: 

```
python clase01/primera_llamada.py
```

**BASH** 

#### **Inspeccionar tokens y metadatos de uso** 

El siguiente archivo está preparado para convertirse después en celdas de una notebook. Cada bloque realiza una tarea observable: configurar, contar, generar y medir. 

Guardalo como `clase01/experimento_tokens.py` . 

**PYTHON** 

```
import os
from dataclasses import asdict, dataclass
from dotenv import load_dotenv
from google import genai
from google.genai import types
@dataclass
class Medicion:
    modelo: str
    tokens_estimados_entrada: int
    tokens_reales_entrada: int | None
    tokens_salida: int | None
    tokens_totales: int | None
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")
if not api_key:
    raise RuntimeError("Falta GEMINI_API_KEY en el archivo .env")
client = genai.Client(api_key=api_key)
```

```
prompt = """
Una empresa recibe reclamos por email y necesita clasificarlos,
consultar el estado del cliente y crear un ticket cuando corresponda.
Indicá si conviene comenzar con un chatbot, un workflow o un agente.
Justificá la decisión con tres criterios técnicos.
""".strip()
```

```
# 1. Contar tokens antes de generar
conteo = client.models.count_tokens(
    model=model,
    contents=prompt,
)
print("Tokens estimados de entrada:", conteo.total_tokens)
```

```
# 2. Generar la respuesta
response = client.models.generate_content(
    model=model,
    contents=prompt,
    config=types.GenerateContentConfig(
        system_instruction=(
            "Sos arquitecto de soluciones de IA. "
            "Priorizá la alternativa más simple que resuelva el problema."
        ),
        temperature=0.2,
        max_output_tokens=500,
    ),
)
print("\nRespuesta:\n", response.text)
# 3. Leer metadatos reales informados por la API
usage = response.usage_metadata
```

```
medicion = Medicion(
    modelo=model,
    tokens_estimados_entrada=conteo.total_tokens,
    tokens_reales_entrada=getattr(usage, "prompt_token_count", None),
    tokens_salida=getattr(usage, "candidates_token_count", None),
    tokens_totales=getattr(usage, "total_token_count", None),
)
print("\nMedición:")
```

```
for clave, valor in asdict(medicion).items():
    print(f"- {clave}: {valor}")
```

#### **Experimento 1 — El idioma y la tokenización** 

Reemplazá `prompt` sucesivamente por: 

```
prompts = {
    "español": "Explicá qué es un agente de inteligencia artificial.",
    "inglés": "Explain what an artificial intelligence agent is.",
    "código": "def calcular_total(precios): return sum(precios)",
    "json": '{"cliente": 42, "estado": "pendiente", "monto": 1500.50}',
}
```

**PYTHON** 

```
for nombre, contenido in prompts.items():
    conteo = client.models.count_tokens(
        model=model,
        contents=contenido,
    )
    print(f"{nombre:8} → {conteo.total_tokens:4} tokens")
```

###### Registrá tus resultados: 

|**Tipo de contenido**|**Caracteres**|**Tokens**|**Caracteres/token**|
|---|---|---|---|
|Español||||
|Inglés||||
|Código||||
|JSON||||



#### **Experimento 2 — Consistencia y temperatura** 

Ejecutá tres veces el mismo prompt con temperatura `0.0` , `0.5` y `1.0` . 



<!-- Start of picture text -->
def generar_con_temperatura(temperatura: float) -> str:<br>    response = client.models.generate_content(<br>        model=model,<br>        contents=(<br>            "Proponé tres nombres para una aplicación que coordina "<br>            "agentes de análisis financiero."<br>        ),<br>        config=types.GenerateContentConfig(<br>            temperature=temperatura,<br>            max_output_tokens=150,<br>        ),<br>    )<br>    return response.text<br>for temperatura in (0.0, 0.5, 1.0):<br>    print(f"\nTEMPERATURA {temperatura}")<br>    print(generar_con_temperatura(temperatura))<br><!-- End of picture text -->

**PYTHON** 

Preguntas: 

1. ¿Qué configuración produjo respuestas más similares entre ejecuciones? 

2. ¿Cuál elegirías para extraer datos de una factura? 

3. ¿Cuál podría ser útil para una lluvia de ideas? 

4. ¿La temperatura cambió el conocimiento disponible o solamente el patrón de generación? 

#### **Experimento 3 — Medición económica** 

Completá las tarifas vigentes y conectá los tokens reales con la función de costos. 

**PYTHON** `def estimar_costo( input_tokens: int, output_tokens: int, input_usd_por_millon: float, output_usd_por_millon: float, ) -> float: return ( input_tokens / 1_000_000 * input_usd_por_millon + output_tokens / 1_000_000 * output_usd_por_millon ) input_tokens = medicion.tokens_reales_entrada or 0 output_tokens = medicion.tokens_salida or 0 # Consultá la página oficial y reemplazá ambos valores. precio_input = 0.00 precio_output = 0.00 costo_ejecucion = estimar_costo( input_tokens=input_tokens, output_tokens=output_tokens, input_usd_por_millon=precio_input, output_usd_por_millon=precio_output, ) print(f"Costo estimado por ejecución: USD {costo_ejecucion:.8f}") print(f"Costo estimado por 10.000 ejecuciones: USD {costo_ejecucion * 10_000:.2f}")` 

- ✨ Guardar tokens, modelo y latencia desde el primer prototipo permite reemplazar opiniones por evidencia cuando llega el momento de optimizar. 

#### **Desafío integrador del laboratorio** 

Construí una función `consultar_modelo()` que: 

1. reciba un prompt y una temperatura; 

2. cuente tokens antes de llamar al modelo; 

3. genere la respuesta; 

4. devuelva un diccionario con modelo, texto y metadatos de uso; 

5. produzca un error claro si falta la API key; 

6. no contenga secretos dentro del código. 

Firma esperada: 

**PYTHON** 

```
def consultar_modelo(prompt: str, temperatura: float = 0.2) -> dict:
    ...
```

Ejemplo de salida: 

- `{ "modelo": "gemini-3.1-flash-lite", "respuesta": "...", "tokens_input": 42, "tokens_output": 118, "tokens_totales": 160, }` 

**PYTHON** 

#### **Criterios de éxito del laboratorio** 

**ENTREGABLE DE LA CLASE 1** 

El proyecto utiliza un entorno virtual 

- `google-genai` y `python-dotenv` están instalados 

La API key se carga desde `.env` y `.env` está ignorado por Git 

- `primera_llamada.py` genera una respuesta válida 

- `experimento_tokens.py` cuenta tokens antes de generar 

El programa muestra metadatos reales de uso 

- Comparaste al menos tres temperaturas 

- Completaste una estimación de costo con tarifas vigentes 

- Implementaste o bosquejaste `consultar_modelo()` 

#### **Evaluación formativa** 

Respondé individualmente antes de comparar con el grupo: 

1. ¿Por qué un LLM puede responder de manera convincente y aun así equivocarse? 

2. ¿Qué resuelve Self-Attention frente al procesamiento estrictamente secuencial? 

3. ¿Por qué un token no equivale siempre a una palabra? 

4. ¿Qué elementos compiten por la ventana de contexto? 

5. ¿Por qué un agente puede costar más que un chatbot aun usando el mismo modelo? 

6. ¿Qué diferencia existe entre un workflow y un agente? 

#### **Preguntas frecuentes** 

###### **¿Por qué usamos Gemini como API principal?** 

Permite trabajar con generación, conteo de tokens, structured outputs, function calling y capacidades multimodales mediante un SDK oficial. Los conceptos del curso son transferibles a otros proveedores. 

###### **¿Tengo que memorizar Query, Key y Value?** 

Tenés que poder explicar la intuición: cada token busca información, ofrece señales para ser encontrado y aporta contenido cuando resulta relevante. No necesitás memorizar hoy las fórmulas matriciales. 

###### **¿Un contexto más grande siempre produce mejores respuestas?** 

No. Permite incluir más información, pero el contenido irrelevante aumenta costo y puede dificultar que el modelo identifique la evidencia importante. 

###### **¿La temperatura cero garantiza siempre la misma salida?** 

No debe tratarse como una garantía absoluta de determinismo. Reduce variabilidad, pero el servicio, el modelo y su infraestructura pueden introducir cambios. 

###### **¿Qué hago si el modelo configurado no está disponible?** 

Consultá la página oficial de modelos, elegí uno vigente compatible con generación de texto y actualizá solamente GEMINI_MODEL en .env . 

###### **¿Puedo utilizar otro proveedor?** 

Sí, pero el laboratorio guiado utiliza Google GenAI SDK para que toda la cohorte comparta el mismo punto de partida. En clases posteriores trabajaremos abstracción de proveedores. 

###### **¿El código de esta clase puede convertirse en una notebook?** 

Sí. Las secciones de configuración, conteo, generación, medición y experimentos están separadas para poder transformarlas en celdas de código y Markdown sin modificar la lógica. 

RECURSOS Para profundizar 

**DOCUMENTACIÓN OFICIAL · GOOGLE** 

##### **Gemini API — Quickstart** 

Instalación del Google GenAI SDK, configuración de la API key y primera llamada desde Python. 

**Oficial Gemini Python** 

**REFERENCIA ACTUALIZADA · GOOGLE** 

##### **Modelos disponibles en Gemini API** 

Fuente oficial para verificar modelos vigentes, identificadores, capacidades y estado de disponibilidad. 

**Oficial Modelos Actualización** 

**Ir al recurso →** 

**Ir al recurso →** 

**GUÍA TÉCNICA · GOOGLE** 

##### **Comprender y contar tokens** 

Explicación oficial sobre tokenización, límites y uso del método count_tokens. 

**Oficial Tokens Consulta** 

**REFERENCIA ECONÓMICA · GOOGLE** 

##### **Pricing de Gemini Developer API** 

Tarifas vigentes para completar los ejercicios de tokenomics sin depender de precios escritos en el material. 

**Oficial Pricing Tokenomics** 

**Ir al recurso →** 

**Ir al recurso →** 

**PAPER FUNDACIONAL · INVESTIGACIÓN** 

##### **Attention Is All You Need** 

Trabajo que introdujo la arquitectura Transformer. Se recomienda leer el resumen, la introducción y el diagrama general. 

**Paper Transformer Profundizar** 

**Ir al recurso →** 

**EXPLICACIÓN VISUAL · JAY ALAMMAR** 

##### **The Illustrated Transformer** 

Recorrido visual por embeddings, atención, posiciones y generación, útil para consolidar la intuición de la clase. 

**Visual Transformer Complementario** 

**Ir al recurso →** 

CIERRE Cierre 

1 

##### **Comprender** 

Un LLM genera tokens a partir de contexto y probabilidades; una aplicación confiable debe compensar sus límites con software, datos y evaluación. 

2 

##### **Medir** 

Tokens, ventana de contexto, cantidad de llamadas y longitud de salida conectan directamente diseño técnico con costo y latencia. 

3 

##### **Construir** 

La primera aplicación con Gemini deja una base medible y reutilizable que en las próximas clases evolucionará hacia workflows, tools y agentes. 

ITBA Educación Ejecutiva · AI Agent Developer Clase 1 de 16 · AI Agent Developer 

