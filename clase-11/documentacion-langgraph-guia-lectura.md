<!-- Convertido desde: Documentacion_LangGraph_Guia_lectura.pdf (1 páginas) -->

DOCUMENTACIÓN OFICIAL 

# **LangGraph para Clase 11** 

Guía original de navegación y lectura. La documentación oficial está publicada en la web y puede actualizarse después de la cursada. 

## **Graph API** 

Definí StateGraph, schema del estado, nodos, edges y routing. 

<u>https://docs.langchain.com/oss/python/langgraph/graph-api</u> 

## **Persistence** 

Revisá los checkpoints, los snapshots y el papel de thread_id. 

<u>https://docs.langchain.com/oss/python/langgraph/persistence</u> 

## **Interrupts** 

Estudiá interrupt() y Command(resume=...), además de los reingresos en nodos. 

<u>https://docs.langchain.com/oss/python/langgraph/interrupts</u> 

## **Durable execution** 

Pensá en repetición de tareas, reanudación y efectos externos. 

<u>https://docs.langchain.com/oss/python/langgraph/durable-execution</u> 

## **Overview** 

Ubicá el runtime de LangGraph y sus responsabilidades. 

<u>https://docs.langchain.com/oss/python/langgraph/overview</u> 

## **Workflows and agents** 

Puente opcional hacia los patrones agénticos de la Clase 12. 

<u>https://docs.langchain.com/oss/python/langgraph/workflows-agents</u> 

## **Ejercicio integrador** 

Construí un flujo que prepare un correo, guarde checkpoint, pause para aprobación y retome con la misma thread_id. Simulá un reinicio y un approve duplicado. Justificá cómo evitás enviar el email dos veces. 

ITBA | AI Agent Developer | Clase 11 - Material complementario 

1 

