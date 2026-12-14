<!-- Convertido desde: Una arquitectura híbrida extensible para sistemas IA-Ready.pdf (10 páginas) -->

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

# **Una Arquitectura Híbrida Extensible para Sistemas IA-Ready** 

Facundo Leonardo Chayle<sup>1</sup> and Antonela Tommasel<sup>2</sup> 

1 1 Universidad Abierta Interamericana. Facultad de Tecnología Informática. Centro de Altos Estudios en Tecnología Informática. Buenos Aires. Argentina 

2 2 Universidad Nacional del Centro de la Provincia de Buenos Aires (UNICEN). ISISTAN-CONICET. Tandil. Argentina `flchayle@outlook.com,antonela.tommasel@isistan.unicen.edu.ar` 

**Abstract.** La creciente integración de inteligencia artificial en sistemas de software exige arquitecturas mucho más flexibles, escalables y adaptables al contexto. Este trabajo propone una arquitectura híbrida extensible que combina principios de microservicios, ejecución paralela y edge computing, permitiendo una incorporación efectiva de capacidades de IA en distintos dominios. La solución se complementa con mecanismos innovadores como orquestación dinámica, seguridad Zero Trust AI y aprendizaje autónomo, orientados a resolver limitaciones presentes en enfoques tradicionales. Para validar su aplicabilidad, se presenta un scaffolding funcional implementado en FastAPI y NestJS, demostrando su carácter modular y agnóstico al lenguaje. Esta propuesta busca facilitar el diseño de sistemas IA-ready robustos, seguros y sostenibles, ofreciendo una alternativa viable para entornos complejos y heterogéneos. 

**Keywords:** Arquitectura híbrida extensible, Inteligencia artificial, Microservicios, Edge computing, Zero Trust AI, Aprendizaje autónomo 

## **1 Introducción y Motivación** 

La creciente integración de capacidades de inteligencia artificial (IA) en sistemas de software modernos ha dado lugar a un cambio de paradigma en el diseño de arquitecturas tecnológicas. Desde sistemas de recomendación hasta asistentes conversacionales, pasando por modelos generativos y clasificadores en tiempo real, los componentes de IA se han convertido en piezas centrales de muchas soluciones digitales actuales. Sin embargo, su adopción masiva también ha evidenciado desafíos estructurales relevantes: falta de modularidad, dificultades de escalabilidad, rigidez ante contextos dinámicos, problemas de gobernanza sobre los modelos desplegados y limitaciones en la interoperabilidad entre componentes inteligentes y lógicos [1, 2]. 

Para comprender en profundidad estas limitaciones, se llevó a cabo un Mapeo Sistemático de la Literatura [3], el cual permitió analizar más de 80 trabajos científicos publicados en los últimos cinco años. A partir de este análisis, se identificó una escasa presencia de soluciones arquitectónicas que contemplen de 

808 

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

forma integral aspectos como: separación entre lógica de negocio e inteligencia artificial, soporte para ejecución en entornos distribuidos (incluido _edge computing_ ), y mecanismos de gobernanza adaptativa. La mayoría de las propuestas se enfocaban en soluciones verticales y altamente acopladas a dominios específicos, sin ofrecer lineamientos reutilizables o adaptables para contextos diversos. 

Frente a este panorama, surge la necesidad de diseñar una arquitectura genérica, adaptable y modular que permita integrar IA de forma escalable, segura y mantenible. Se requiere una propuesta que supere los enfoques tradicionales, permitiendo una separación de preocupaciones entre los modelos inteligentes y los servicios de negocio, y que al mismo tiempo facilite su ejecución tanto en la nube como en entornos periféricos. 

Este trabajo propone una arquitectura híbrida extensible, que combina principios de microservicios, ejecución paralela y _edge computing_ . La propuesta incorpora mecanismos innovadores de orquestación dinámica, aprendizaje autónomo y seguridad mediante _Zero Trust AI_ . Para validar la viabilidad técnica del enfoque, se desarrolló un _scaffolding_ funcional implementado en dos tecnologías (FastAPI y NestJS), demostrando su carácter agnóstico al lenguaje y su aplicabilidad en contextos reales. 

### **Objetivos** 

Los objetivos de este trabajo son los siguientes: 

- Diseñar una arquitectura extensible para la integración de IA en sistemas de software, con foco en modularidad, adaptabilidad y gobernabilidad. 

- Incorporar mecanismos de orquestación dinámica, seguridad proactiva y aprendizaje autónomo como innovaciones diferenciales. 

- Validar la propuesta mediante un _scaffolding_ funcional implementado en dos tecnologías distintas (FastAPI y NestJS). 

- Contribuir al debate académico y técnico sobre arquitecturas IA-ready, ofreciendo una base sólida para futuras investigaciones y desarrollos. 

## **2 Estado del Arte** 

La integración de inteligencia artificial (IA) en arquitecturas de software ha evolucionado aceleradamente, impulsada por la necesidad de escalar soluciones inteligentes en sectores como la salud, manufactura, educación y servicios digitales. Los enfoques predominantes han girado en torno a arquitecturas de microservicios, _pipelines_ secuenciales de inferencia, y despliegues _serverless_ , en un intento por mejorar la mantenibilidad, escalabilidad y flexibilidad de los sistemas. 

Kumar et al. [4] examinan la combinación de arquitecturas _serverless_ con modelos de aprendizaje automático como una estrategia emergente para despliegue escalable con baja complejidad operativa. Aunque identifican ventajas como el autoescalado y la reducción de costos, también destacan desafíos como la latencia de _cold start_ y la falta de estado persistente en las funciones. Por 

809 

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

su parte, Song et al. [5] realizan un relevamiento exhaustivo sobre la inferencia de modelos en entornos _serverless_ , discutiendo limitaciones asociadas al rendimiento, uso de GPU y tiempos de respuesta. 

En relación con MLOps, el trabajo de Nguyen-Duy et al. [6] presenta una visión general de la operación de modelos de aprendizaje automático, abordando aspectos como automatización del ciclo de vida, monitoreo y gobernanza. No obstante, estos enfoques suelen estar acotados a la nube y no consideran ejecución en el borde ni mecanismos de orquestación adaptativa en función del contexto. 

A pesar de estos avances, persisten vacíos críticos que limitan la aplicabilidad general de estas arquitecturas: 

- **Modularidad e independencia del dominio:** la mayoría de las soluciones siguen siendo específicas de dominio, sin ofrecer lineamientos reutilizables [7]. 

- **– Ejecución híbrida** **_cloud-edge_ :** el _edge computing_ ha sido explorado en contextos aislados, pero sin mecanismos estandarizados para su integración con la nube [8]. 

- **Orquestación dinámica de modelos IA:** son escasas las propuestas que implementan selección adaptativa de modelos según contexto o carga del sistema [9]. 

- **Seguridad centrada en IA:** no se evidencian marcos de control de datos específicos para flujos inteligentes ni validaciones contextuales [10]. 

- **Aprendizaje autónomo y autosustentable:** pocas arquitecturas contemplan mecanismos de reentrenamiento o adaptación automática a nuevos datos. 

Un Mapeo Sistemático de la Literatura (MSL) reciente [3], que analizó más de 80 trabajos publicados entre 2018 y 2024, confirmó la escasez de propuestas que integren estos aspectos de forma holística. En consecuencia, resulta necesaria una arquitectura genérica, adaptable y extensible que permita integrar IA en distintos contextos sin comprometer la gobernabilidad, la seguridad ni la escalabilidad del sistema. 

## **3 Propuesta Arquitectónica** 

Este trabajo propone una **arquitectura híbrida extensible** para la integración de capacidades de inteligencia artificial en sistemas de software. La propuesta se apoya en tres pilares fundamentales: separación de responsabilidades entre IA y lógica de negocio, soporte para ejecución híbrida (cloud y edge), y modularidad para facilitar su adaptación a distintos dominios. 

La arquitectura está compuesta por los siguientes bloques principales: 

- **Orchestration Service** : servicio principal que centraliza la lógica de negocio y la coordinación general del sistema. Implementado en NestJS, este componente expone los endpoints del dominio, invoca al servicio de IA cuando es necesario, y contiene un orquestador dinámico capaz de seleccionar modelos según el contexto. 

810 

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

- **AI Service** : microservicio especializado en procesamiento inteligente, implementado en FastAPI. Contiene la lógica de inferencia, validación de entradas, preprocesamiento y postprocesamiento. Es independiente del dominio y fácilmente intercambiable o escalable. 

- **Edge Agent (opcional)** : componente ligero que permite ejecutar inferencias localmente en entornos con restricciones de conectividad o latencia. Es configurable y puede adaptarse a diferentes escenarios de borde. 

- **Canal de comunicación** : el sistema puede operar tanto mediante HTTP REST como a través de eventos asincrónicos (por ejemplo, usando WebSockets o colas de mensajes), permitiendo flexibilidad en la forma de interacción. 

A nivel de arquitectura, la lógica del orquestador permite seleccionar el motor de inferencia más adecuado en función del contexto operativo. Este mecanismo considera factores como la latencia, la disponibilidad del entorno edge y la carga del sistema para decidir dinámicamente si delegar la inferencia localmente o a través del servicio de IA remoto. 

La Figura 1 muestra una vista esquemática de esta propuesta. 



**Fig. 1.** Arquitectura híbrida extensible propuesta. 

Este enfoque permite una incorporación progresiva de capacidades de IA sin comprometer la mantenibilidad del sistema base. Además, sienta las bases para futuras extensiones como selección dinámica de modelos, aprendizaje continuo y validación basada en principios Zero Trust AI. 

811 

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

## **4 Scaffolding y Diseño de Implementación** 

Con el objetivo de validar la viabilidad técnica de la propuesta, se desarrolló un _scaffolding_ funcional compuesto por dos servicios independientes: un microservicio de inferencia en FastAPI (Python) y un servicio de orquestación en NestJS. Esta elección tecnológica busca demostrar la independencia del enfoque y su aplicabilidad en entornos heterogéneos. 

El microservicio de IA se organiza en capas claras: lógica de predicción, pre/post-procesamiento, esquemas de E/S y endpoints REST. El servicio de orquestación, por su parte, gestiona solicitudes del dominio, integra lógica de negocio, un cliente HTTP para invocar el microservicio de IA y un módulo de orquestación dinámica que selecciona modelos según el contexto. También incorpora eventos asíncronos, facilitando extensiones hacia arquitecturas reactivas. 

Ambos servicios se comunican actualmente vía HTTP, aunque el diseño permite adoptar patrones asíncronos (eventos o colas) sin modificar la estructura base, reforzando así la flexibilidad del sistema. 

### **Estructura del proyecto** 

|`pro`|`je`|`ct_root/`||
|---|---|---|---|
|`|- `|`ai`|`_service/`|`# Servicio de IA (FastAPI)`|
|`|`|`|- `|`app/`||
|`|`|`|`|`|- main.py`|`# Punto de entrada`<br>`FastAPI`|
|`|`|`|`|`|- inference/`|`# Logica de inferencia`|
|`|`|`|`|`|- api/`|`# Rutas`<br>`REST`|
|`|`|`|`|`|- schemas/`|`# Validacion de datos`|
|`|`|`|`|`|- utils/`|`# Pre y post`<br>`procesamiento`|
|`|`|`|- `|`requirements.txt`|`# Dependencias`<br>`Python`|
|`|- `|`or`|`chestration_service /`|`# Orquestacion (NestJS)`|
|`|`|`|- `|`src/`||
|`|`||`|- main.ts`|`# Entrada`<br>`NestJS`|
|`|`||`|- app.module.ts`|`# Modulo`<br>`raiz`|
|`|`||`|- controllers/`|`# Endpoints`<br>`del`<br>`dominio`|
|`|`||`|- services/`|`# Logica de negocio`|
|`|`||`|- ai -client/`|`# HTTPClient`<br>`hacia`<br>`FastAPI`|
|`|`||`|- events/`|`# Gestion de Asincronismo`|
|`|`||`|- config/`|`# Configuracion`|
|`|`|`|- `|`package.json`|`# Dependencias`|
|`|- `|`ed`|`ge_agent/`|`# Edge`<br>`Agent (Opt.)`|
|`|`|`|- `|`agent.py`|`# Inferencias`<br>`Locales`|
|`|`|`|- `|`config.json`|`# Configuracion`|
|`|- `|`do`|`cker -compose.yml`|`# Docker`|
|`|- `|`RE`|`ADME.md`|`# Descripcion`<br>`general`|



**Listing 1.1.** Estructura general del proyecto 

812 

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

### **Pseudocódigo de la interacción** 

A continuación, se presenta un fragmento de pseudocódigo que describe la lógica simplificada del orquestador dinámico: 

```
def seleccionar_motor_ia (entrada , contexto):
    if contexto["latencia"] < 100 and contexto["
        edge_disponible"]:
        return EdgeAgent.inferir(entrada)
    else:
        return AIService. remoto_inferir (entrada)
def manejar_solicitud (dato_usuario):
    contexto = obtener_contexto ()
    resultado = seleccionar_motor_ia (dato_usuario , contexto)
    return aplicar_reglas_de_negocio (resultado)
```

**Listing 1.2.** Seleccion de motor IA segun contexto 

El proyecto esta estructurado para facilitar la adopción progresiva de la arquitectura en sistemas existentes. Cada componente puede evolucionar de forma independiente, permitiendo extender funcionalidades o reemplazar modulos sin afectar al resto del sistema. Esta modularidad tambien facilita la experimentación y evaluación comparativa de distintos modelos IA o estrategias de orquestación. 

## **5 Discusión y Comparación** 

En esta sección se analizan las decisiones de diseño adoptadas y se comparan con enfoques existentes, destacando fortalezas, debilidades y aportes diferenciadores de nuestra propuesta. 

### **5.1 Comparación con arquitecturas existentes** 

Las arquitecturas tradicionales basadas en microservicios, _serverless_ y _pipelines_ de IA han ofrecido soluciones modulares y escalables, pero presentan limitaciones claras: 

- Las propuestas de MLOps en la nube, como la de Nguyen-Duy et al. [6], automatizan el ciclo de vida de los modelos, pero no contemplan procesamiento distribuido _cloud-edge_ ni orquestación basada en contexto. 

- Soluciones _serverless_ , como las de Kumar et al. [4] y Song et al. [5], priorizan la elasticidad de recursos, pero presentan escasa interoperabilidad con la lógica de negocio. 

- Propuestas híbridas _cloud-edge_ , como las de Liu et al. [11] y Morabito [12], introducen ejecución local, pero sin patrones estandarizados de orquestación dinámica ni capacidades de aprendizaje continuo. 

813 

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

Nuestra arquitectura propone una evolución de estos enfoques, integrando: 

- Microservicios desacoplados para modularidad y mantenibilidad. 

- Ejecución híbrida con orquestación contextual basada en latencia, disponibilidad o privacidad. 

- Validación proactiva con principios de _Zero Trust AI_ . 

- Capacidades de autoaprendizaje y reentrenamiento autónomo. 

### **5.2 Innovaciones en el diseño** 

Dos aspectos clave distinguen nuestra propuesta: 

**Orquestación dinámica:** a diferencia de muchas arquitecturas tradicionales, esta propuesta incorpora un módulo central (en NestJS) que adapta dinámicamente la selección del modelo de IA en función del contexto operativo. Este enfoque se alinea con trabajos como Karimi _et al._ (2023), que introducen patrones de orquestación por BPMN para microservicios IA [13], y Deng _et al._ (2024), quienes proponen workflows orquestados eficientes en arquitecturas distribuidas con ejecución dinámica [9]. 

**Seguridad Zero Trust AI y autoaprendizaje:** mientras que gran parte de las arquitecturas existentes no contempla validación específica en flujos IA, nuestra solución implementa controles rigurosos de entrada/salida y pipelines para reentrenamiento autónomo basado en desempeño. Esto se encuentra en línea con estudios en privacidad-preservada y gobernanza de datos IA, como el de Huang _et al._ (2022) [14]. 

### **5.3 Reflexión sobre decisiones de diseño** 

- **Elección tecnológica:** FastAPI y NestJS permiten demostrar independencia de lenguajes y facilitar adopción en entornos heterogéneos. 

- **Separación de responsabilidades:** la separación entre servicios de IA y de negocio mejora escalabilidad y mantenibilidad. 

- **Agente opcional en** **_edge_ :** permite ejecución local sin comprometer el diseño general. 

- **Escalabilidad futura:** la arquitectura puede expandirse con tecnologías como Kubernetes, colas de eventos (Kafka, RabbitMQ) y monitoreo (Prometheus). 

### **5.4 Adopción en contextos regionales** 

En entornos regionales, especialmente en América Latina, aún persisten barreras significativas para la adopción de arquitecturas modernas centradas en IA. Estas incluyen brechas en infraestructura digital, recursos limitados para la experimentación, falta de lineamientos técnicos claros y escasa transferencia desde el ámbito académico al productivo [15]. En ese sentido, el diseño modular y el _scaffolding_ replicable que proponemos pueden servir como punto de partida accesible para equipos de desarrollo locales que deseen implementar soluciones _IA-ready_ sin depender de plataformas complejas o costosas. 

814 

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

Este aspecto cobra especial relevancia considerando que la apropiación tecnológica en contextos con recursos limitados requiere enfoques escalables, desacoplados y comprensibles, principios que la presente arquitectura busca reflejar. 

### **5.5 Conclusión comparativa** 

Nuestra arquitectura supera las limitaciones identificadas en el estado del arte al ofrecer una solución integral, flexible y escalable, con capacidad para operar en entornos heterogéneos e incorporar múltiples mecanismos de gobernanza, seguridad y adaptabilidad. 

## **6 Conclusiones** 

La creciente complejidad de los sistemas que integran inteligencia artificial ha puesto de manifiesto la necesidad de arquitecturas más flexibles, escalables y adaptables al contexto. En este trabajo se ha propuesto una **arquitectura híbrida extensible** que busca responder a dichas exigencias mediante una combinación de microservicios, ejecución paralela, procesamiento en el borde y mecanismos avanzados de gobernanza de modelos. 

A diferencia de muchas soluciones analizadas en la literatura, esta propuesta introduce componentes innovadores como un _orquestador dinámico_ , capaz de seleccionar en tiempo de ejecución el modelo de IA más adecuado, y mecanismos de _seguridad Zero Trust AI_ , que garantizan un flujo de datos validado y controlado de extremo a extremo. Asimismo, se incorpora la capacidad de _autoaprendizaje y reentrenamiento autónomo_ , permitiendo una adaptación continua ante cambios en los datos o el contexto operativo. 

La implementación de un scaffolding funcional, basado en tecnologías ampliamente adoptadas como FastAPI y NestJS, demuestra la viabilidad técnica del enfoque y su carácter agnóstico al lenguaje. Este scaffolding no solo refleja los principios arquitectónicos propuestos, sino que también proporciona una base replicable para futuros desarrollos y adaptaciones. 

Desde una perspectiva comparativa, la arquitectura desarrollada logra abordar de forma integral muchas de las limitaciones señaladas en el estado del arte, consolidando una propuesta robusta para el diseño de sistemas _IA-ready_ . En este sentido, el trabajo no solo ofrece una contribución conceptual, sino también una herramienta práctica para equipos de desarrollo, investigadores y arquitectos de software que buscan incorporar inteligencia artificial de forma controlada, escalable y gobernable. 

## **7 Trabajos Futuros** 

Si bien la arquitectura híbrida extensible presentada en este trabajo aborda múltiples desafíos de integración de IA, existen líneas de desarrollo complementarias que podrían enriquecerla aún más. 

815 

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

Una dirección relevante es el fortalecimiento de mecanismos de evaluación continua del rendimiento de modelos en producción. Si bien se incorpora un componente de autoaprendizaje, futuras versiones podrían integrar sistemas de auditoría basados en métricas de confianza, sesgo y deriva de datos, permitiendo reentrenamientos más precisos y explicables. 

Otro aspecto a explorar es la integración de modelos generativos y multimodales en el flujo arquitectónico. Esto requeriría nuevas estrategias para la gestión de cómputo, validación y monitoreo, particularmente en entornos donde el contexto de ejecución cambia dinámicamente (por ejemplo, edge o dispositivos móviles). 

Desde una perspectiva técnica, sería interesante incorporar mecanismos de descubrimiento automático de modelos y despliegue federado, facilitando la evolución de la arquitectura hacia entornos descentralizados y cooperativos. Asimismo, el diseño de interfaces gráficas para la configuración dinámica del orquestador y la visualización del ciclo de vida de los modelos permitiría mejorar la adopción por parte de usuarios no técnicos. 

Otra línea de desarrollo relevante implica la exploración de arquitecturas centradas en agentes inteligentes autónomos, los cuales pueden integrarse con nuestro enfoque para extender las capacidades de decisión distribuida, especialmente en entornos edge o colaborativos [16]. Asimismo, se podrían incorporar mecanismos de razonamiento simbólico y explicabilidad (XAI) para mejorar la interpretación de decisiones basadas en IA, lo cual resulta clave en dominios sensibles como el legal o el educativo [17]. 

Finalmente, se contempla como próximo paso el desarrollo de casos de uso reales (por ejemplo, en el sector salud o educativo) donde la arquitectura pueda validarse en contextos productivos, permitiendo ajustar su diseño a partir de retroalimentación empírica. 

## **Anexo: Repositorio del Scaffolding** 

El scaffolding funcional de la arquitectura propuesta se encuentra disponible públicamente en el siguiente repositorio de GitHub: 

```
https://github.com/Facfac5000-git/hybrid-ai-architecture
```

Este repositorio incluye una implementación de referencia en dos tecnologías (FastAPI y NestJS), junto con instrucciones para su despliegue, ejemplos de endpoints, y comentarios explicativos sobre la estructura modular y los flujos de orquestación. 

## **References** 

1. Amershi, S., Begel, A., Bird, C., DeLine, R., Gall, H., Kamar, E., Nagappan, N., Nushi, B., Zimmermann, T.: Software Engineering for Machine Learning: A Case Study. In: _Proc. of ICSE-SEIP_ , pp. 291–300. IEEE (2019) 

816 

XXXI Congreso Argentino de Ciencias de la Computación 

Viedma, 6 al 10 de octubre de 2025 

2. Schlegel, M., Sattler, K.-U.: Management of Machine Learning Lifecycle Artifacts: A Survey. _SIGMOD Record_ , **51** (3), 32–38 (2022) 

3. Chayle, F. L., & Tommasel, A. (2024). Arquitecturas para Aplicaciones con Inteligencia Artificial: un Mapeo Sistemático de la Literatura. JAIIO, Jornadas Argentinas De Informática, 10(2), 28-41. https://revistas.unlp.edu.ar/JAIIO/article/view/17933 

4. Kumar, S., Bhardwaj, P., Goel, A., et al.: Serverless AI: Deploying Machine Learning Models in Cloud Functions. _International Journal of Advanced Computer Science and Applications_ , **15** (2), 2024. 

5. Song, J., Zhao, Y., Liu, C., Wang, J.: A Survey of Serverless Machine Learning Model Inference. _arXiv preprint_ arXiv:2311.13587 (2023). 

6. Nguyen-Duy, T., Al-Fuqaha, A., Guizani, M., et al.: Machine Learning Operations (MLOps): Overview, Definition, and Architecture. _arXiv preprint_ arXiv:2205.02302 (2022). 

7. Arora, S., Das, R., Sharma, A.: Modular Machine Learning: An Architectural View on Software Reuse. _SoftwareX_ , **18** , 101059 (2022) 

8. Satyanarayanan, M.: The Emergence of Edge Computing. _Computer_ , **50** (1), 30–39 (2017) 

9. Deng, Z., Wu, L., Liu, Y., Zhang, Y.: Orchestrated AI: A Survey on Adaptive and Context-Aware Model Selection in AI Systems. _arXiv preprint_ arXiv:2402.00556 (2024) 

10. Yang, Z., Qian, Y., Liu, X.: Zero Trust Architecture for AI-Driven Systems: Challenges and Opportunities. _IEEE Communications Magazine_ , **61** (7), 34–40 (2023) 

11. Liu, X., Xu, J., Chen, M., Zhang, Y.: Edge-Cloud Collaborative Computing for Real-Time AI: Architecture and Future Directions. _IEEE Internet of Things Journal_ , **9** (12), 9104–9117 (2022) 

12. Morabito, R., Petrolo, R., Loscrì, V., Mitton, N.: Foggy: A framework for continuous deployment and orchestration of applications on fog computing infrastructure. In: _Proc. of IEEE International Conference on Fog Computing (ICFC)_ , pp. 1–10 (2018) 

13. Karimi, M., Abdollahzadeh Barforoush, A.: Proposing a Dynamic Executive Microservices Architecture Model for AI Systems. _arXiv preprint_ arXiv:2308.05833 (2023) 

14. Huang, Y., Liu, X., Wang, L.: Privacy-Preserving Machine Learning Architectures: A Survey. _ACM Computing Surveys_ , **55** (3), 1–33 (2022) 

15. Campos, R., Rodríguez, L.: Artificial Intelligence in Latin America: Toward a Regional Agenda for AI Policy. _AI & Society_ , **38** (1), 123–135 (2023) 

16. Wooldridge, M.: An Introduction to MultiAgent Systems. _John Wiley & Sons_ , 2nd edition (2009) 

17. Arrieta, A.B., Díaz-Rodríguez, N., Ser, J.D., et al.: Explainable Artificial Intelligence (XAI): Concepts, Taxonomies, Opportunities and Challenges toward Responsible AI. _Information Fusion_ , **58** , 82–115 (2020) 

817 

