# Resumen Sintético de las Fuentes de Investigación

Este documento ofrece una síntesis completa y estructurada de las 15 fuentes incluidas en el notebook, organizadas según sus interrelaciones teóricas, arquitectónicas, empíricas y metodológicas.

---

## 1. Arquitectura Transformer, Autoatención y Modelos de Lenguaje Contextuales

Este grupo de fuentes aborda los fundamentos de la IA generativa moderna, desde la superación de las limitaciones de las redes recurrentes hasta los paradigmas de preentrenamiento bidireccional y autorregresivo.

### 1.1 El Paradigma Transformer y la Autoatención
* **Superación de RNN/LSTM**: Las arquitecturas recurrentes procesaban secuencias paso a paso, lo que impedía la paralelización del entrenamiento y dificultaba el modelado de dependencias a larga distancia debido al desvanecimiento del gradiente [207, 1143]. La arquitectura Transformer [204, 208, 1144] eliminó la recurrencia y las convoluciones, basándose exclusivamente en mecanismos de atención.
* **Scaled Dot-Product Attention**: Define la atención mapeando matrices de Consulta (*Query* $Q$), Clave (*Key* $K$) y Valor (*Value* $V$) [215, 216, 439, 1146]:
  $$	ext{Attention}(Q, K, V) = 	ext{softmax}\left(rac{QK^T}{\sqrt{d_k}}ight)V$$
  El factor de escalado $rac{1}{\sqrt{d_k}}$ previene que el producto punto crezca excesivamente para dimensiones grandes, evitando regiones de gradiente muy pequeño en la función softmax [218, 1146].
* **Multi-Head Attention**: Permite al modelo atender conjuntamente a información de diferentes subespacios de representación en distintas posiciones [218-220, 441, 1146].
* **Componentes Clave de la Arquitectura**: El Transformer consta de un codificador y un decodificador apilados (habitualmente 6 capas cada uno) [213, 214, 1145]. Incluye conexiones residuales alrededor de cada subcapa seguidas de normalización por capas ($	ext{LayerNorm}(x + 	ext{Sublayer}(x))$) [213, 222, 1148], redes alimentadas hacia adelante por posición (*Position-wise Feed-Forward Networks*) [222, 1147] y codificación posicional sinusoidal para inyectar el orden secuencial [225, 226, 442, 1148].

### 1.2 Modelos Encoder vs. Decoder: BERT y GPT-3
* **BERT (Devlin et al., 2019)**: Arquitectura bidireccional basada en el Transformer Encoder [321, 334]. Alivia la restricción unidireccional mediante dos objetivos de preentrenamiento no supervisado:
  1. *Masked Language Model (MLM)*: Enmascara aleatoriamente el 15% de los tokens (*WordPiece*) para predecir el token original condicionado conjuntamente en el contexto izquierdo y derecho [325, 340, 341].
  2. *Next Sentence Prediction (NSP)*: Tarea de clasificación binaria para predecir si una oración B sigue a la oración A [325, 342].
  Se adapta a múltiples tareas mediante *fine-tuning* de unificado de todos los parámetros [323, 333, 346, 370].
* **GPT-3 (Brown et al., 2020)**: Modelo de lenguaje autorregresivo de escala masiva (175 mil millones de parámetros, 96 capas) basado en el Transformer Decoder [530, 558]. A diferencia de BERT, no requiere *fine-tuning* ni actualización de pesos para adaptarse a tareas específicas [530, 542].

### 1.3 Tokenización y Tokenomics
* **Tokenización BPE / WordPiece**: Los LLMs no procesan palabras completas sino subpalabras o tokens mediante algoritmos como BPE [448, 1162, 1163]. El software `tiktoken` facilita la tokenización exacta en modelos de OpenAI [1162].
* **Ventana de Contexto y Tokenomics**: La ventana de contexto es el presupuesto total de tokens (instrucción, historial, documentos, respuesta) que el modelo puede procesar en una sola ejecución [450-452]. Los *tokenomics* abarcan la estimación de costos (distinguiendo precios de entrada y salida) y latencia, fundamentales en entornos de producción [453-456].

---

## 2. Leyes de Escala (*Scaling Laws*), Capacidades de Aprendizaje y Rendimiento Cómputo-Eficiente

Este bloque analiza cómo varían el rendimiento, la eficiencia de datos y la capacidad de los modelos a medida que se escalan los parámetros, el volumen de datos y el cómputo.

### 2.1 Leyes de Escala Empíricas (Kaplan et al., 2020)
Kaplan et al. (2020) demuestran que la pérdida de entropía cruzada ($L$) en Transformers sigue leyes de potencia sostenidas a lo largo de más de seis a ocho órdenes de magnitud [1002, 1006-1008, 1016]:
* **Escala de Parámetros ($N$)**: $L(N) pprox (N_c / N)^{lpha_N}$ con $lpha_N pprox 0.076$ [1015, 1096].
* **Escala de Datos ($D$)**: $L(D) pprox (D_c / D)^{lpha_D}$ con $lpha_D pprox 0.095$ [1016, 1096].
* **Escala de Cómputo ($C_{	ext{min}}$)**: $L(C_{	ext{min}}) pprox (C_c^{	ext{min}} / C_{	ext{min}})^{lpha_C^{	ext{min}}}$ con $lpha_C^{	ext{min}} pprox 0.050$ [1016, 1096].

Formulación conjunta de sobreajuste [1020, 1046]:
$$L(N, D) = \left[ \left(rac{N_c}{N}ight)^{rac{lpha_N}{lpha_D}} + rac{D_c}{D} ight]^{lpha_D}$$
Para evitar sobreajuste, el tamaño del conjunto de datos debe escalar sublinealmente con respecto al tamaño del modelo: $D \propto N^{0.74}$ [1019, 1056, 1082].

### 2.2 Asignación Óptima del Presupuesto de Cómputo
* **Eficiencia de Muestra**: Los modelos grandes son significativamente más eficientes en el uso de muestras que los modelos pequeños, alcanzando el mismo nivel de pérdida con menos pasos de optimización y menos tokens vistos [1010, 1011, 1022].
* **Entrenamiento Cómputo-Eficiente**: Al aumentar el presupuesto de cómputo ($C$), la asignación óptima exige aumentar principalmente el tamaño del modelo ($N \propto C^{0.73}$), mientras que el tamaño del dataset crece más lentamente ($D \propto C^{0.27}$) y el número de pasos en serie apenas aumenta ($S \propto C^{0.03}$) [1011, 1021, 1022, 1076, 1077]. Por tanto, la estrategia óptima implica entrenar modelos muy grandes y detener el entrenamiento mucho antes de la convergencia completa [1011, 1077].
* **Tamaño Crítico de Lote**: $B_{	ext{crit}}(L) = B_* / L^{1/lpha_B}$ depende únicamente del valor de la pérdida alcanzada y es independiente del tamaño del modelo [1019, 1054, 1061].

### 2.3 Aprendizaje en Contexto (*In-Context Learning*) en GPT-3
GPT-3 demuestra que el escalado extremo habilita el meta-aprendizaje dentro de la ventana de contexto (*in-context learning*) sin actualizar pesos [530, 535, 536, 542]:
* **Zero-Shot**: Se proporciona únicamente la instrucción en lenguaje natural [542, 556].
* **One-Shot**: Se incluye la instrucción y un único ejemplo demostrado [542, 552].
* **Few-Shot**: Se incluyen la instrucción y entre 10 y 100 ejemplos en el contexto [542, 551].
Las curvas de rendimiento en evaluación aumentan sustancialmente con el tamaño del modelo y el número de ejemplos demostrados [537, 541, 547].

---

## 3. Interpretabilidad de la Atención, Métodos de Saliencia y Visualización Multiescala

Este eje temático examina si los pesos de atención pueden utilizarse legítimamente como explicación del comportamiento del modelo o si se requieren métodos de saliencia dedicados.

### 3.1 El Debate de la Atención como Explicación
* **Atención como Compuerta (*Gating Unit*)**: Vashishth et al. (2019) demuestran formalmente (Proposición 4.1) que en tareas de secuencia única (clasificación de texto), la atención se reduce a una unidad de compuerta ($u_i = 	anh(Wh_i + b)$), por lo que alterar o permutar los pesos apenas afecta la salida del modelo [159, 171, 177]. Sin embargo, en tareas de pares de secuencias (NLI, QA) y generación (NMT), la atención depende de dos secuencias y resulta crucial e interpretable [155, 159, 180, 184, 186].
* **Rebuttal a Jain & Wallace**: Wiegreffe & Pinter (2019) refutan el trabajo *Attention is not Explanation* (Jain & Wallace, 2019) señalando que desvincular los pesos de atención de los parámetros trained degrada el modelo y otorga demasiados grados de libertad por instancia [263, 272, 273]. Proponen cuatro pruebas de diagnóstico:
  1. Baseline de pesos uniformes congelados [281, 282].
  2. Calibración de variancia mediante múltiples semillas aleatorias [283, 284].
  3. Diagnóstico con perceptrón multicapa (MLP) guiado por pesos de atención congelados [285, 286, 289, 290].
  4. Entorno de entrenamiento adversarial consistente [291-293].
  Demuestran que las atenciones aprendidas por LSTMs codifican importancia real sobre los tokens que no puede ser replicada adversariamente en un MLP no contextual [290, 295, 306].

### 3.2 Saliencia de Entrada frente a Atención (Bastings & Filippova, 2020)
Bastings & Filippova (2020) argumentan que cuando el objetivo del desarrollador es obtener una atribución fiel del impacto de los tokens de entrada en la predicción final, los pesos de atención son insuficientes porque no consideran todo el flujo de cálculo (los estados ocultos ya mezclan información) [484, 487, 499-501]. Proponen recurrir a métodos de saliencia de entrada:
* **Basados en Gradientes**: Gradiente simple, Gradiente $	imes$ Entrada e *Integrated Gradients* (IG) [494, 495]. Distinguen sensibilidad (cambio en la salida) de saliencia (efecto marginal del token) [495, 496].
* **Basados en Propagación**: *Layer-wise Relevance Propagation* (LRP) [496].
* **Basados en Oclusión / Omisión**: Medición del cambio de probabilidad al omitir o enmascarar un token [497, 498].

### 3.3 Visualización Multiescala con BertViz (Jesse Vig, 2019)
Vig (2019) introduce *BertViz*, una herramienta interactiva para inspeccionar la atención en Transformers a través de tres niveles [914, 917, 1164]:
1. **Vista de Cabezas (*Head View*)**: Muestra las líneas de atención entre tokens para cabezas individuales [920, 1164].
2. **Vista del Modelo (*Model View*)**: Vista panorámica tipo *grid* de todas las capas y cabezas [927, 1165].
3. **Vista de Neuronas (*Neuron View*)**: Muestra la interacción de los elementos de los vectores Consulta ($q$) y Clave ($k$) y la computación softmax [929, 930, 1165].
Permite aplicaciones como la detección de sesgos de género en resolución de coreferencias [925, 926], localización de cabezas para tareas inter-oración [928, 929] e identificación de neuronas responsables del decaimiento por distancia [934-936].

---

## 4. Orígenes Estadísticos y Factores Evaluativos de las Alucinaciones en LLMs

Este bloque analiza las causas teóricas por las que los modelos de lenguaje generan afirmaciones falsas pero plausibles ("alucinaciones").

### 4.1 Origen Estadístico en el Preentrenamiento
Kalai et al. (2025) establecen que las alucinaciones no son misteriosas, sino una consecuencia natural de la optimización de la pérdida de entropía cruzada durante el preentrenamiento [1, 25, 33, 67]:
* **Reducción a Clasificación Binaria (IIV - *Is-It-Valid*)**: Relacionan teóricamente la generación de respuestas válidas con el problema supervisado de clasificar si una cadena es válida (+) o un error (-) [8, 10, 23, 26]. Demuestran la cota inferior [11, 28, 36]:
  $$	ext{Tasa de Error Generativo} \ge 2 \cdot 	ext{Error IIV} - rac{|\mathcal{V}_c|}{|\mathcal{E}_c|} - \delta$$
  donde $\delta$ representa la descalibración del modelo base [28, 30, 36].
* **Epistemic Uncertainty y Singleton Rate ($sr$)**: Para hechos arbitrarios sin patrón explícito (ej. fechas de cumpleaños de personas poco conocidas), el modelo base necesariamente alucinará en una proporción al menos igual a la tasa de datos que aparecen una sola vez en el corpus (*singleton rate*, basado en el estimador de masa faltante de Good-Turing) [12, 38, 41-43].

### 4.2 Persistencia en Post-Entrenamiento por Evaluación Binaria 0-1
* **Efecto de los Benchmarks de Calificación Binaria**: En la fase de post-entrenamiento (RLHF, DPO), las alucinaciones sobreconfiadas persisten debido a un incentivo socio-técnico distorsionado en las evaluaciones principales (MMLU-Pro, GPQA, SWE-bench, HLE, IFEval, etc.) [1, 14, 15, 52-55, 58].
* **Observación 1**: Bajo un esquema de calificación binario 0-1 (1 punto si es correcto, 0 puntos por respuesta incorrecta o por abstenerse/"No sé"), la estrategia matemáticamente óptima para maximizar la puntuación esperada es adivinar siempre en lugar de abstenerse o expresar incertidumbre [14, 53-55, 137].
* **Propuesta de Mitigación Socio-Técnica**: Incorporar metas de confianza explícitas (*explicit confidence targets*) en las instrucciones de los benchmarks existentes (ej. "responde solo si tienes $>t$ de confianza, de lo contrario penalización $t/(1-t)$"), fomentando la calibración conductual en lugar de crear únicamente evaluaciones aisladas de alucinaciones [57, 59, 60, 61, 67].

---

## 5. De Modelos Probabilísticos a Sistemas Agénticos y Aplicaciones Clínicas

Este eje conecta la naturaleza estadística de los LLMs con su integración en arquitecturas agénticas y aplicaciones médicas.

### 5.1 Grados de Autonomía en Sistemas con LLMs
Un LLM es un componente probabilístico que estima la probabilidad de secuencias de tokens [422, 432]. Para construir aplicaciones confiables, se definen cuatro niveles [427-429]:
1. **Chatbot**: Genera respuestas conversacionales con estado limitado al historial [427].
2. **Workflow con LLM**: Pasos fijos codificados por el desarrollador; el modelo ejecuta el contenido dentro de cada paso [427, 428].
3. **Agente de IA**: El modelo controla el bucle de decisión dinámicamente usando contexto, herramientas (*tools*), memoria, estado y reglas de control para alcanzar un objetivo [423, 424, 428, 429].
4. **Sistema Multiagente**: Distribución del trabajo entre múltiples agentes especializados bajo la coordinación de un supervisor [429].

### 5.2 Aplicaciones Especializadas y Fenotipado Clínico
En el ámbito médico y de procesamiento del lenguaje clínico (MIT 6.S897):
* **Extracción de Características e Interpretabilidad**: Evolución desde modelos de bolsa de palabras, asignación de tópicos mediante LDA (*Latent Dirichlet Allocation*) y factorización tensorial no negativa (SANTF en subgrafos conceptuales) hasta modelos de incrustaciones contextuales [864-879].
* **Fenotipado Clínico No Supervisado**: Métodos como SEDFE combinan incrustaciones Word2Vec de literatura biomédica con ontologías UMLS para seleccionar características clínicas sin requerir datos de historias clínicas privadas [890-896].

---

## 6. Matriz Comparativa Sintética de los Documentos Fuentes

| Fuente / Trabajo | Tema Principal | Arquitectura / Enfoque | Hallazgo / Contribución Clave |
| :--- | :--- | :--- | :--- |
| **Vaswani et al. (2017)** | Arquitectura Transformer | Encoder-Decoder con Self-Attention | Elimina RNNs/CNNs; introduce Scaled Dot-Product y Multi-Head Attention [204, 216-220]. |
| **Devlin et al. (2019)** | Representaciones bidireccionales (BERT) | Transformer Encoder | Preentrenamiento MLM y NSP; SOTA en 11 tareas mediante fine-tuning [321, 325, 340-342]. |
| **Brown et al. (2020)** | Aprendizaje pocos disparos (GPT-3) | Transformer Decoder autorregresivo (175B) | Demuestra el *In-Context Learning* (Zero, One, Few-shot) sin actualización de pesos [530, 542, 551-556]. |
| **Kaplan et al. (2020)** | Scaling Laws para LLMs | Transformer Decoder | Leyes de potencia empíricas para $N$, $D$ y $C_{	ext{min}}$; demuestra la eficiencia de muestra de modelos grandes [1002, 1008, 1015-1022]. |
| **Vashishth et al. (2019)** | Interpretabilidad de la atención | Single, Pair Sequence & NMT | En tareas de 1 secuencia la atención es solo compuerta; en tareas de 2 secuencias es vital e interpretable [155, 159, 171, 180]. |
| **Wiegreffe & Pinter (2019)** | Defensa de la atención como explicación | LSTM + Atención Aditiva | Rebuttal a Jain & Wallace; introduce tests de baseline uniforme, variancia de semillas y MLP guiado [263, 281-293]. |
| **Bastings & Filippova (2020)** | Atención vs. Saliencia | Métodos de Atribución / Saliencia | Los desarrolladores deben usar métodos de saliencia (gradiente, LRP, oclusión) en vez de atención [484, 487, 494-501]. |
| **Jesse Vig (2019)** | Visualización multiescala (BertViz) | BERT, GPT-2, DistilBERT | Herramienta interactiva con vistas de Cabeza, Modelo y Neurona para detectar sesgos y patrones [914, 917, 920-936]. |
| **Kalai et al. (2025)** | Origen de las alucinaciones en LLMs | Teoría del Aprendizaje Computacional | Alucinaciones surgen por pérdida de entropía cruzada (reducción IIV) y persisten por evaluación binaria 0-1 [1, 8, 11, 14, 53-57]. |
| **ITBA / GenAI Class (2026)** | Fundamentos, Tokenomics y Agentes | LLM, Tools, Gemini SDK | Clasificación de niveles (Chatbot vs. Agente), intuición de Transformer e ingeniería de costos/tokens [422-432, 448-456]. |
| **MIT 6.S897 (2019)** | NLP Clínico y Evolución de LMs | N-grams, LDA, SANTF, BERT | Evolución del procesamiento del lenguaje clínico y métodos de representación semántica [847, 864-879, 889-896]. |
| **tiktoken (OpenAI)** | Tokenizador BPE | Librería Python oficial | Herramienta para cálculo exacto de tokens e impacto en costos según idioma y prompt [1162, 1163]. |
