# Resumen Analítico de Arquitectura de Software, Protocolos Web y Contenedores

Este compendio reúne y sintetiza el contenido integral de los doce documentos técnicos incluidos en el cuaderno de trabajo. El material abarca desde los fundamentos de la semántica del protocolo HTTP y la estandarización de respuestas de error, hasta patrones de arquitectura avanzada como la arquitectura hexagonal, agentes de inteligencia artificial basados en grafos, microservicios híbridos para IA, frameworks de desarrollo web en Python, contenedores con Docker y Conda, y la seguridad defensiva en APIs según OWASP.

---

## 1. Estándares y Protocolos Fundamentales de la Web

### 1.1 RFC 9110: Semántica de HTTP
El documento *RFC 9110* constituye la especificación estándar fundamental de la IETF sobre la semántica del protocolo de transferencia de hipertexto (HTTP), consolidando y reemplazando especificaciones previas como RFC 7231, RFC 7232, RFC 7233 y RFC 7235. 

*   **Arquitectura y Conceptos Clave:** HTTP se define como un protocolo genérico de nivel de aplicación, sin estado, basado en el modelo cliente-servidor. Su propósito primordial es ofrecer una interfaz uniforme para interactuar con recursos mediante la transferencia e interpretación de representaciones.
*   **Intermediarios:** La arquitectura abarca componentes intermedios como *proxies* (agentes de reenvío elegidos por el cliente), *gateways* o proxies inversos (intermediarios que actúan como servidores de origen para el cliente) y *túneles* (pasarelas ciegas que retransmiten tráfico TCP cifrado).
*   **Métodos HTTP:** La especificación clasifica los métodos en *seguros* (aquellos que no alteran el estado del recurso, como `GET`, `HEAD`, `OPTIONS`, `TRACE`) e *idempotentes* (aquellos donde múltiples solicitudes idénticas producen el mismo efecto secundario en el servidor, como `GET`, `HEAD`, `PUT`, `DELETE`, `OPTIONS`, `TRACE`). `POST` y `CONNECT` no son idempotentes.
*   **Códigos de Estado:**
    *   `1xx` (Informacionales): Respuestas provisionales (`100 Continue`, `101 Switching Protocols`).
    *   `2xx` (Éxito): Procesamiento correcto (`200 OK`, `201 Created`, `204 No Content`, `206 Partial Content`).
    *   `3xx` (Redirección): Acción adicional requerida (`301 Moved Permanently`, `304 Not Modified`, `307 Temporary Redirect`, `308 Permanent Redirect`).
    *   `4xx` (Error del Cliente): Solicitudes malformadas o no autorizadas (`400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `405 Method Not Allowed`, `409 Conflict`, `422 Unprocessable Content`).
    *   `5xx` (Error del Servidor): Fallos internos o de pasarela (`500 Internal Server Error`, `501 Not Implemented`, `502 Bad Gateway`, `503 Service Unavailable`, `504 Gateway Timeout`).
*   **Mecanismos Adicionales:** Establece las reglas de negociación de contenido (*proactiva*, *reactiva* y *de contenido de solicitud*), validadores de recursos (`ETag` y `Last-Modified`), solicitudes condicionales y transferencia parcial mediante rangos.

### 1.2 RFC 9457: Detalles de Problemas para APIs HTTP
El estándar *RFC 9457* (que deja obsoleto al RFC 7807) define un formato de documento estandarizado y legible por máquinas para transmitir detalles de errores en respuestas HTTP de APIs, evitando la necesidad de inventar estructuras propietarias para cada servicio.

*   **Formato de Objeto JSON/XML:** Define el tipo de contenido primario `application/problem+json` (y alternativamente `application/problem+xml`).
*   **Miembros Principales:**
    *   `type` (URI): Identificador primario del tipo de problema (por defecto `about:blank` cuando no posee semántica adicional al código de estado).
    *   `title` (string): Resumen breve y legible por humanos del tipo de problema.
    *   `status` (número): Código de estado HTTP generado para la ocurrencia del problema (debe coincidir con el código HTTP real).
    *   `detail` (string): Explicación detallada orientada a ayudar al cliente a corregir la falla en esa ocurrencia específica.
    *   `instance` (URI): Identificador único de la ocurrencia concreta del problema.
*   **Extensiones:** Permite incluir miembros adicionales específicos del dominio (por ejemplo, saldos de cuenta o arreglos con detalles de errores de validación de campos), exigiendo que los clientes ignoren las extensiones no reconocidas.

---

## 2. Arquitectura de Software y Patrones Modernos

### 2.1 Building Hexagonal Architectures on AWS
El documento *Building Hexagonal Architectures on AWS* de AWS Prescriptive Guidance profundiza en la adopción del patrón de Arquitectura Hexagonal (también conocido como *Puertos y Adaptadores*) combinado con *Domain-Driven Design* (DDD) para el desarrollo de aplicaciones mantenibles y escalables en la nube.

*   **Principios Fundamentales:** Desacopla el núcleo del dominio de negocio de los detalles técnicos de infraestructura (bases de datos, interfaces web, APIs de terceros). El dominio define *puertos* (interfaces abstractas) que son implementados por *adaptadores*.
*   **Clasificación de Adaptadores:**
    *   *Adaptadores Primarios (Entrada):* Puntos de entrada invocados por actores externos (por ejemplo, handlers de AWS Lambda, controladores REST de API Gateway).
    *   *Adaptadores Secundarios (Salida):* Clientes de bibliotecas externas gestionados por el dominio (por ejemplo, clientes DynamoDB, clientes RDS, conectores SQS).
*   **Beneficios Operativos:** Permite ejecutar pruebas unitarias locales en segundos sin depender de despliegues en la nube, habilita el desarrollo en paralelo y facilita la evolución tecnológica sustituyendo adaptadores sin modificar la lógica del dominio.
*   **Patrones Complementarios:** Recomienda el uso del patrón *Command* y *Command Handlers* para encapsular operaciones, así como *CQRS* (Command Query Responsibility Segregation) para separar operaciones de lectura (consultas) y escritura (comandos) en aplicaciones de escala masiva.
*   **Estructura de Proyecto Recomendada:** Separa el código en `app/entrypoints/` (adaptadores primarios), `app/domain/` (modelos, comandos, eventos, excepciones y puertos) y `app/adapters/` (adaptadores secundarios), manteniendo el código de infraestructura (IaC) dentro del mismo repositorio (`infra/`).

### 2.2 Una Arquitectura Híbrida Extensible para Sistemas IA-Ready
El trabajo de Chayle y Tommasel propone una arquitectura híbrida desacoplada para integrar capacidades de Inteligencia Artificial en entornos heterogéneos y distribuidos.

*   **Pilares Arquitectónicos:** Combina microservicios desacoplados, ejecución paralela y procesamiento en el borde (*edge computing*).
*   **Componentes Principales:**
    *   *Orchestration Service:* Implementado en NestJS, gestiona la lógica del dominio, expone las APIs principales y contiene un orquestador dinámico de modelos.
    *   *AI Service:* Microservicio independiente en FastAPI especializado en inferencia, pre/postprocesamiento y validación de esquemas.
    *   *Edge Agent (Opcional):* Agente ligero para ejecutar inferencias locales en escenarios de baja latencia o conectividad limitada.
*   **Orquestación Dinámica y Seguridad:** El orquestador selecciona dinámicamente si la inferencia se ejecuta localmente en el *edge* o en el *cloud* evaluando la latencia y disponibilidad. Implementa controles estrictos basados en *Zero Trust AI* y mecanismos para reentrenamiento autónomo.

### 2.3 Graph-Based Agentic AI with LangGraph
El estudio de Pearson et al. analiza *LangGraph* como un marco de orquestación de bajo nivel para agentes de IA con estado y procesos de negocio de larga duración.

*   **Primitivas de Control:** Ofrece estado compartido tipado (*TypedState*), nodos de cómputo, bordes condicionales, *checkpointers* para persistencia duradera y capacidades de interrupción/reanudación (*interrupt/resume*).
*   **Tres Recetas Ejecutables:**
    *   *SQL Analytics Repair Loop:* Flujo cíclico de generación de SQL, validación y ejecución con rutas explícitas de reintento/reparación ante errores sintácticos o de ejecución.
    *   *Agentic RAG Evidence Loop:* Bucle de recuperación donde la evaluación de la calidad de la evidencia (*evidence grade*) y la verificación de citas determinan si se genera respuesta, se reintenta la búsqueda o se rechaza responder.
    *   *HITL Policy Review:* Bucle de revisión humana con interrupción duradera y *checkpointer* en decisiones de alto riesgo, pausando el grafo para capturar la aprobación y retroalimentación del revisor antes de finalizar la decisión.
*   **Criterio de Selección:** LangGraph no busca hacer "más inteligente" al modelo, sino hacer explícito, auditable y gobernable el flujo de control cuando existen ramificaciones, pausas duraderas o rutas de recuperación.

---

## 3. Desarrollo de APIs y Frameworks Web

### 3.1 FastAPI: Unleashing the Force of APIs
El curso de Cherifa-Luron abarca el desarrollo de APIs de alto rendimiento con FastAPI en Python.

*   **Características Principales:** Basado en sugerencias de tipos nativas de Python (*type hints*), brinda validación de datos automática con Pydantic, documentación interactiva autogenerada (Swagger UI / ReDoc) y rendimiento asíncrono con `async/await` sobre ASGI.
*   **Programación Asíncrona:** Diferencia la ejecución síncrona de la asíncrona, utilizando el *Event Loop* para optimizar operaciones I/O-bound (llamadas a APIs externas, lectura de archivos, consultas a base de datos).
*   **Arquitectura y Herramientas:** Uso de `APIRouter` para modularización de rutas, integración con ORMs mediante SQLAlchemy y SQLModel, gestión de migraciones con Alembic, inyección de dependencias (`Depends`), seguridad con JWT y tareas en segundo plano.

### 3.2 Learn Streamlit
El tutorial de Nick Antonaccio demuestra el uso de *Streamlit* para crear rápidamente aplicaciones web e interfaces interactivas orientadas a datos y herramientas internas en Python puro.

*   **Flujo de Ejecución:** Cada interacción del usuario con un widget reevalúa y ejecuta el script completo de arriba a abajo de forma reactiva.
*   **Componentes e Integración:** Soporta componentes de entrada y salida (`st.button`, `st.text_input`, `st.selectbox`, `st.dataframe`), diseño multicolumna y formularios (`st.form` y `st.form_submit_button`) para evitar reejecuciones intermedias.
*   **Patrones CRUD:** Muestra cómo conectar aplicaciones Streamlit con bases de datos SQLite para realizar operaciones de creación, lectura, actualización y eliminación de registros, así como su integración con FastAPI.

### 3.3 Lecture 04 - TDDD97: Web Programming
La presentación de Sadjadee (Universidad de Linköping) aborda las técnicas de comunicación cliente-servidor en el desarrollo web moderno.

*   **Mecanismos de Comunicación:** Revisa la evolución desde la carga tradicional de páginas HTML hacia solicitudes asíncronas con AJAX (`XMLHttpRequest`), sondeo periódico (*interval polling*) y comunicación dúplex en tiempo real mediante *WebSockets* (sobre un único puerto TCP).
*   **Conceptos Clave:** Cubre la serialización de datos con JSON, arquitecturas de Aplicación de Una Sola Página (SPA), enrutamiento en el cliente con la History API y autenticación de terceros mediante OpenID y OAuth 2.0.

---

## 4. Contenedores, Entornos y Despliegue

### 4.1 Deployment with Docker (Universidad Técnica de Cluj-Napoca)
Presenta los conceptos clave de la virtualización a nivel de sistema operativo frente a máquinas virtuales tradicionales.

*   **Diferencias VM vs. Contenedor:** Las VMs emulan hardware y ejecutan un SO completo (alto consumo de recursos, inicio lento), mientras que los contenedores aíslan procesos en el espacio de usuario compartiendo el kernel del SO anfitrión (ligeros, ejecución rápida).
*   **Componentes Docker:** Explica el ciclo de vida del contenedor, el archivo de definición `Dockerfile` (`FROM`, `WORKDIR`, `COPY`, `RUN`, `CMD`, `EXPOSE`), la gestión de persistencia con volúmenes, la comunicación en red y la orquestación multicontenedor con `docker-compose.yml`.

### 4.2 Docker Cheat Sheet (Andy Pearce)
Hoja de referencia técnica sobre la arquitectura interna y comandos de Docker.

*   **Arquitectura e Infraestructura:** Describe el Daemon de Docker, el cliente, las imágenes, los contenedores, los registros y los controladores de almacenamiento con Copy-on-Write (`overlay2`, `btrfs`, `zfs`).
*   **Diferencias de Formato:** Explica la diferencia entre *Shell Form* (`RUN command`) que invoca un shell (`/bin/sh -c`) y *Exec Form* (`RUN ["command", "arg"]`) que ejecuta directamente el binario.
*   **Construcción Multietapa:** Detalla los *multi-stage builds* para generar imágenes finales reducidas copiando artefactos desde etapas previas, soporte de motor `buildx` / `BuildKit` y sintaxis avanzada de Docker Compose.

### 4.3 Entornos y Contenedores (UOC)
Mapea la importancia de la reproducibilidad científica y los principios FAIR en el ciclo de vida de los datos mediante entornos Conda y contenedores Docker.

*   **Gestión de Entornos con Conda:** Explicación de paquetes, canales (`conda-forge`, `bioconda`), creación, activación, exportación e importación de entornos mediante archivos `environment.yml`.
*   **Uso de Docker para Reproducibilidad:** Creación de imágenes con Dockerfile, ejecución interactiva (`docker run -it`), montaje de volúmenes de enlace (`--mount type=bind`) para ejecutar scripts locales dentro de contenedores de forma aislada.

---

## 5. Seguridad en APIs: OWASP API Security Top 10 2023

El documento de F5 sobre la actualización **OWASP API Security Top 10 (2023)** detalla los diez riesgos de seguridad más críticos en interfaces de programación de aplicaciones:

1.  **API1:2023 - Broken Object Level Authorization (BOLA):** Los endpoints no validan adecuadamente si el usuario autenticado tiene permiso para acceder al identificador de objeto solicitado.
2.  **API2:2023 - Broken Authentication:** Fallos en la verificación de identidad, tokens JWT débiles o sin expiración, o mecanismos de autenticación vulnerables a fuerza bruta.
3.  **API3:2023 - Broken Object Property Level Authorization:** Exposición excesiva de propiedades del objeto o asignación masiva (*Mass Assignment*) permitiendo modificar campos no autorizados.
4.  **API4:2023 - Unrestricted Resource Consumption:** Falta de límites en tasa de solicitudes (*rate limiting*), tamaño de carga útil o consumo de recursos computacionales.
5.  **API5:2023 - Broken Function Level Authorization:** Falta de controles de acceso a nivel de funciones administrativas o métodos HTTP sensibles.
6.  **API6:2023 - Unrestricted Access to Sensitive Business Flows:** Exposición de flujos de negocio automáticos (como compras masivas o reservas) susceptibles al abuso por bots.
7.  **API7:2023 - Server-Side Request Forgery (SSRF):** La API procesa URLs proporcionadas por el usuario sin validación, permitiendo al atacante realizar peticiones internas.
8.  **API8:2023 - Security Misconfiguration:** Configuraciones inseguras, cabeceras CORS permisivas (uso de comodines `*`), especificaciones TLS antiguas o mensajes de error detallados expuestos.
9.  **API9:2023 - Improper Inventory Management:** Exposición de APIs antiguas, versiones sin parchear o *Shadow APIs* no documentadas.
10. **API10:2023 - Unsafe Consumption of APIs:** Confianza ciega en datos provenientes de APIs de terceros sin desinfección ni validación de esquema, lo que puede introducir inyecciones SQL o redirecciones maliciosas.

*   **Modelo de Madurez de Seguridad de APIs:** Clasifica la protección desde el Nivel 0 (sin conciencia) hasta el Nivel 5 (Seguridad Predictiva impulsada por IA/ML, comportamiento anómalo e inspección continua de tráfico).

---

## 6. Cuadro Comparativo de los 12 Documentos

| Documento | Dominio Principal | Tema Central | Herramientas / Estándares Clave |
| :--- | :--- | :--- | :--- |
| **RFC 9110** | Protocolos Web | Semántica estándar del protocolo HTTP | Métodos, Códigos de Estado, Cabeceras, Content Negotiation |
| **RFC 9457** | APIs HTTP | Estandarización de respuestas de error | `application/problem+json`, propiedades `type`, `title`, `status` |
| **Building Hexagonal Architectures on AWS** | Arquitectura | Arquitectura Hexagonal y DDD en la nube | Puertos y Adaptadores, AWS Lambda, DynamoDB, CQRS |
| **Una arquitectura híbrida para IA-Ready** | Arquitectura / IA | Microservicios híbridos e IA distribuida | NestJS, FastAPI, Edge Agent, Zero Trust AI |
| **LangGraph Agentic AI** | Agentes IA | Orquestación de grafos con estado | LangGraph, `TypedState`, `checkpointer`, `interrupt` |
| **FastAPI: Unleashing the Force of APIs** | Desarrollo Web | Desarrollo de APIs asíncronas en Python | FastAPI, Pydantic, `async/await`, SQLModel, JWT |
| **Learn Streamlit** | Desarrollo Web | Aplicaciones web e interfaces de datos | Streamlit, SQLite, Python, Widgets interactivos |
| **Lecture04 - TDDD97** | Programación Web | Comunicación cliente-servidor y SPAs | AJAX, WebSockets, JSON, OAuth 2.0 |
| **Deployment with Docker** | Infraestructura | Virtualización por contenedores | Docker, Dockerfile, `docker-compose`, Volúmenes |
| **Docker Cheat Sheet** | Infraestructura | Guía de referencia y comandos Docker | Docker CLI, BuildKit, Multi-stage builds, Composability |
| **Entornos y Contenedores** | Entornos / Ciencia de Datos | Reproducibilidad científica | Conda, `environment.yml`, Docker, Bind Mounts |
| **OWASP API Security Top 10 (2023)** | Ciberseguridad | Riesgos y mitigación en APIs | OWASP Top 10, CORS, TLS, WAF, Modelo de Madurez |

---
*Este documento resume y sintetiza de manera integral los doce textos técnicos del cuaderno, proporcionando un marco analítico y estructurado para su consulta.*
