# Certificación Profesional en Desarrollador de Agentes de IA
**ITBA Educación Ejecutiva | Escuela de Innovación — Cohorte 2026**

---

## ÍNDICE
1. [Resumen del Programa y Objetivos](#1-resumen-del-programa-y-objetivos)
2. [Estructura Curricular y Módulos](#2-estructura-curricular-y-módulos)
3. [Metodología de Cursada y Requisitos de Aprobación](#3-metodología-de-cursada-y-requisitos-de-aprobación)
4. [Trabajo Final Integrador (TFI) — Pautas y Consignas](#4-trabajo-final-integrador-tfi--pautas-y-consignas)
   - [Objetivo y Prioridades](#objetivo-y-prioridades)
   - [Componentes Obligatorios (8 Requisitos)](#componentes-obligatorios-8-requisitos)
   - [Arquitectura del Proyecto](#arquitectura-del-proyecto)
   - [Formato de Entrega y Estructura del Repositorio](#formato-de-entrega-y-estructura-del-repositorio)
   - [Secciones Obligatorias del README.md](#secciones-obligatorias-del-readmemd)
   - [Entregas Parciales Sugeridas](#entregas-parciales-sugeridas)
   - [Criterios de Evaluación y Rúbrica](#criterios-de-evaluación-y-rúbrica)
   - [Checklist de Verificación antes de Entregar](#checklist-de-verificación-antes-de-entregar)

---

## 1. Resumen del Programa y Objetivos

La **Certificación Profesional en Desarrollador de Agentes de IA** del ITBA está diseñada para formar profesionales capaces de diseñar, construir, gobernar y desplegar soluciones agénticas robustas, seguras y rentables en entornos productivos.

### Objetivos Principales:
* **Entender los Fundamentos:** Analizar la arquitectura Transformer, estrategias de Prompt Engineering y mecanismos de control para mitigar alucinaciones.
* **Recuperación Aumentada (RAG):** Construir sistemas de RAG con datos privados garantizando precisión y trazabilidad.
* **Agentes Autónomos:** Desarrollar agentes capaces de razonar, planificar y ejecutar herramientas externas mediante estándares como Model Context Protocol (MCP).
* **Criterio Técnico y Tokenomics:** Evaluar factibilidad, costos de tokens, seguridad y tiempos de implementación.
* **Despliegue End-to-End:** Construir e integrar aplicaciones agénticas utilizando frameworks modernos (LangChain, LlamaIndex, FastAPI, Streamlit).

---

## 2. Estructura Curricular y Módulos

El programa se divide en **8 módulos teórico-prácticos**:

### MÓDULO 1: Fundamentos de la IA Generativa y Tokenomics
* **Temas:** Evolución de RNN a Transformers; mecanismo de *Self-Attention*; ecosistema de modelos (OpenAI, Anthropic vs. Llama, Mistral); Tokenomics (algoritmo BPE, estimación de ROI); privacidad y gestión de riesgos corporativos.
* **Bibliografía clave:** Vaswani et al. (2017) *Attention Is All You Need*; Chip Huyen (2023) *AI Engineering*.

### MÓDULO 2: Prompt Engineering Avanzado y Seguridad
* **Temas:** Patrones de prompting (Zero-shot, Few-shot, Chain-of-Thought); Structured Output (JSON Mode, Pydantic); Seguridad ofensiva (Red Teaming, Prompt Injection, Jailbreaking); Seguridad defensiva (Guardrails, validación de inputs/outputs).

### MÓDULO 3: Python Aplicado a LLMs y APIs
* **Temas:** Entornos profesionales y credenciales (`.env`); consumo síncrono y asíncrono (`asyncio`); streaming de respuestas; Offline AI e instalación de Ollama para ejecución local de modelos on-premise.

### MÓDULO 4: Ingeniería de Embeddings y Vector Stores
* **Temas:** Espacios latentes y vectores semánticos; modelos de embeddings; estrategias de chunking (Recursive, Semantic, Fixed-size); bases de datos vectoriales (ChromaDB, FAISS); métricas de distancia (Coseno, Euclidiana).

### MÓDULO 5: RAG I — Arquitectura y Construcción Manual
* **Temas:** Arquitectura RAG (*Retrieval-Augmented Generation*); superación del *Knowledge Cutoff*; construcción de un pipeline RAG *bare metal* en Python puro sin frameworks (Ingesta → Vectorización → Recuperación KNN → Generación).

### MÓDULO 6: RAG II — Técnicas Avanzadas y Evaluación
* **Temas:** Búsqueda híbrida (Keywords BM25 + Vectores); Re-ranking con Cross-Encoders; evaluación con metodología *LLM-as-a-Judge*; métricas RAGAS (Fidelidad, Relevancia).

### MÓDULO 7: Orquestación, Agentes y Model Context Protocol (MCP)
* **Temas:** Estándar Model Context Protocol (MCP) como capa de interoperabilidad (Clients, Servers, Tools); integración de herramientas externas (APIs, bases de datos, web, Grafana); orquestación sobre LangChain y LlamaIndex.

### MÓDULO 8: Despliegue Productivo y Proyecto Final Integrador
* **Temas:** Arquitectura de microservicios con FastAPI; interfaces conversacionales y demos con Streamlit; gestión de sesiones, persistencia, trazabilidad y logging; taller y preparación del TFI.

---

## 3. Metodología de Cursada y Requisitos de Aprobación

* **Metodología:** *Learning by Doing* mediante encuentros sincrónicos teórico-prácticos, laboratorios incrementales en Python/VS Code y repositories de código en plataforma virtual.
* **Requisitos para la Certificación:**
  1. **Asistencia:** Igual o superior al **75%** de las clases sincrónicas.
  2. **Aprobación del TFI:** Desarrollo, entrega y defensa satisfactoria del Proyecto Final Integrador.

---

## 4. Trabajo Final Integrador (TFI) — Pautas y Consignas

### Objetivo y Prioridades
Desarrollar una aplicación de IA funcional que resuelva un caso de uso real o realista e integre los conceptos trabajados en la certificación.
> **PRINCIPIO FUNDAMENTAL:** Una solución acotada, estable y bien evaluada vale más que una arquitectura ambiciosa pero incompleta.

### Componentes Obligatorios (8 Requisitos)

| # | Requisito | Clase Ref. | Detalle / Especificaciones |
|---|---|---|---|
| **1** | **Capacidad agéntica** | C9 | Decisión dinámica de acciones para avanzar hacia un objetivo. Mínimo 2 *tools*, validación de entradas/salidas y manejo de errores. *(No alcanza con secuencias fijas)*. |
| **2** | **Skill reutilizable** | C10 | Al menos una *skill* especializada del dominio con instrucciones, conocimientos específicos, procedimientos o recursos. |
| **3** | **Estado y memoria** | C10-C11 | Mantener información durante la ejecución y persistencia básica (historial, *checkpoints* o estado entre sesiones). |
| **4** | **Human-in-the-Loop (HITL)** | C11 | Al menos una acción crítica debe poder pausarse para que el usuario la **apruebe, modifique o rechace** antes de ejecutar. |
| **5** | **Integración externa** | C9 / C13 | Interacción con un sistema externo real (API, base de datos, servidor MCP u otro servicio). |
| **6** | **Interfaz accesible** | C14 | Usable sin editar código (FastAPI, Streamlit, app web o interfaz conversacional). |
| **7** | **Ejecución reproducible** | C3 / C14 | Repositorio público/accesible con `README.md`, `.env.example`, dependencias y configuración Docker o guía paso a paso verificable. *(Sin credenciales reales)*. |
| **8** | **Evidencia de calidad** | C15 | *Tests* de *tools* y flujo principal, dataset mínimo de evaluación y trazabilidad (métricas de *task success*, latencia, costo y/o errores). |

---

### Arquitectura del Proyecto

El proyecto debe implementar y justificar una de las dos siguientes arquitecturas:

1. **Opción A — Agente único robusto [C9]:** Agente principal + Tools + Skill + HITL + Memoria/Estado + Integración externa + Evaluación.
2. **Opción B — Sistema multiagente [C12]:** Supervisor/Orquestador + al menos 2 agentes especializados + mecanismo de delegación + consolidación de resultados + trazabilidad.

> **Nota sobre RAG [C7/C8]:** El uso de RAG es **opcional**. Incorporarlo únicamente si aporta valor directo al caso de uso (ej. consulta sobre documentos o bases de conocimiento privadas).

---

### Formato de Entrega y Estructura del Repositorio

* **Fecha Límite Final:** **Domingo 8 de noviembre de 2026 — 23:59 h**.
* **Medio de Entrega:** Repositorio único de código (GitHub u homólogo). Se recomienda crear un Tag/Release (ej. `v1.0-tfi`).

#### Estructura Sugerida de Repositorio:
```text
proyecto/
├── README.md
├── .env.example
├── requirements.txt / pyproject.toml
├── docker-compose.yml
├── src/ (o app/)
│   ├── agents/
│   ├── tools/
│   ├── skills/
│   └── memory/
├── tests/
├── evals/
│   ├── dataset/
│   └── resultados/
└── docs/
    └── arquitectura/
```

---

### Secciones Obligatorias del README.md

El `README.md` es el documento principal y debe incluir las siguientes **13 secciones**:

1. **Nombre del proyecto:** Título claro.
2. **Integrantes:** Nombre y apellido de todos los miembros.
3. **Problema:** Qué problema busca resolver.
4. **Usuario / Destinatario:** Quién utilizaría la solución.
5. **Descripción:** Qué hace el sistema y flujo principal.
6. **Arquitectura:** Diagrama y explicación (LLM, tools, skill, memoria, HITL, integraciones).
7. **Decisiones técnicas:** Justificación de arquitectura, modelo, RAG/no-RAG, persistencia e HITL.
8. **Instalación:** Guía paso a paso para instalar dependencias.
9. **Configuración:** Variables de entorno y explicación de `.env.example`.
10. **Ejecución:** Comando exacto para iniciar la aplicación.
11. **Uso:** Ejemplo práctico para reproducir el recorrido principal.
12. **Evaluación:** Pruebas realizadas, dataset, métricas y resultados obtenidos.
13. **Limitaciones:** Aspectos fuera de alcance y limitaciones conocidas.

---

### Entregas Parciales Sugeridas

* **Parcial 1 (Sugerida post Clase 10):**
  * Definición de Nombre, Integrantes, Problema, Usuario, Caso de uso, Alcance, Solución propuesta, Arquitectura preliminar, Tools y Skill propuesta.
* **Parcial 2 (Sugerida post Clase 14):**
  * Agente funcional con Tools principales, Integración externa, Estado/Memoria, HITL, API/Interfaz y Demo funcional del flujo principal.

---

### Criterios de Evaluación y Rúbrica

| Criterio de Evaluación | Peso | Aspectos Clave a Evaluar |
|---|:---:|---|
| **Funcionamiento end-to-end** | **30%** | Solución estable, completa y que resuelva efectivamente el caso de uso. |
| **Diseño agéntico** | **25%** | Toma de decisiones autónomas, calidad de tools, skill reutilizable, HITL y memoria. |
| **Evaluación y trazabilidad** | **20%** | Tests, dataset de prueba, métricas cuantitativas y trazabilidad de ejecuciones. |
| **Arquitectura y decisiones técnicas** | **15%** | Justificación del diseño, estructura limpia de código y elección de herramientas. |
| **Presentación y documentación** | **10%** | Calidad del `README.md`, claridad de la demo y diagramas explicativos. |

---

### Checklist de Verificación antes de Entregar

- [ ] Repositorio público o accesible para el equipo docente con tag identificable (`v1.0-tfi`).
- [ ] `README.md` completo con las 13 secciones obligatorias.
- [ ] Archivo `.env.example` presente y **sin credenciales o API keys reales**.
- [ ] Al menos 2 tools y capacidad de decisión agéntica real.
- [ ] Al menos 1 skill reutilizable vinculada al dominio.
- [ ] Estado, memoria e interacción Human-in-the-Loop (HITL) funcionando.
- [ ] Integración externa con API, DB o servidor MCP implementada.
- [ ] Interfaz ejecutable (Streamlit/FastAPI/API) probada.
- [ ] Tests automáticos y dataset de evaluación ejecutados con resultados documentados.
- [ ] Diagrama de arquitectura actualizado que coincida con la implementación.
- [ ] Formulario de entrega enviado con repositorio, video de respaldo (3-5 min) y links correspondientes.

---
*Certificación Profesional en AI Agent Developer — ITBA Educación Ejecutiva (Cohorte 2026)*
