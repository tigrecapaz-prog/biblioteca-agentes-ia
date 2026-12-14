# [Documentación Oficial] asyncio - Asynchronous I/O

Fuente original:
https://docs.python.org/es/3.14/howto/a-conceptual-overview-of-asyncio.html#a-conceptual-overview-of-asyncio

## Propósito de este archivo
Este documento es una conversión larga, de estudio, del HOWTO conceptual de asyncio.

Objetivo:
- Mantener la estructura conceptual del texto original.
- Traducir ideas difíciles a un modelo mental operativo.
- Dar ejemplos adicionales para laboratorio y práctica.

No es una copia literal del HTML, sino una versión desarrollada para aprendizaje.

## Índice
1. Qué intenta enseñar el HOWTO
2. Parte 1 (high-level): event loop, coroutines, tasks, await
3. Parte 2 (nuts and bolts): send/yield/__await__, futures, async sleep casero
4. Riesgos comunes y anti-patrones
5. Patrones recomendados para proyectos reales
6. Mapa mental final de asyncio

---

## 1) Qué intenta enseñar el HOWTO

El artículo insiste en esto: para usar bien asyncio no alcanza con memorizar APIs.
Necesitás entender quién tiene el control en cada momento.

Preguntas eje:
- ¿Qué pasa realmente cuando escribo await?
- ¿Cómo decide asyncio qué correr y cuándo?
- ¿Cuál es la diferencia real entre coroutine, task y future?
- ¿Por qué algunas coroutines “bloquean” aunque usen await?

La idea central del texto es una sola:

asyncio es un sistema de concurrencia cooperativa manejado por un event loop.

---

## 2) Parte 1: visión de alto nivel

## 2.1 Event loop: el director de orquesta

El event loop:
- mantiene una lista de trabajos pendientes,
- da control a uno,
- recupera control cuando ese trabajo pausa o termina,
- y repite este ciclo.

Analogía útil:
el event loop no “hace” cada tarea; coordina cuándo cada tarea puede avanzar.

Puntos clave:
- Normalmente corre tareas de a una por vez en un mismo hilo.
- Si no hay trabajo, se duerme eficientemente.
- Si una tarea se vuelve codiciosa y no cede, el resto se queda esperando.

## 2.2 Función async vs objeto coroutine

Diferencia que suele confundir:

- Función coroutine: la definida con async def.
- Objeto coroutine: lo que obtenés al llamar esa función.

Ejemplo:

```python
async def loudmouth_penguin(magic_number: int):
    print(f"Lucky number: {magic_number}")

coro = loudmouth_penguin(3)
print(coro)  # <coroutine object ...>
```

Observación importante:
llamar la función async no ejecuta su cuerpo.
Solo crea un objeto “pausable/reanudable” que necesita ser conducido por await o por una task.

## 2.3 Relación con generators

El HOWTO conecta coroutines con generators para explicar la mecánica de pausa/reanudación.

Como en un generator:
- hay puntos de suspensión,
- y ejecución incremental.

Pero no son exactamente lo mismo.
Las coroutines de asyncio tienen reglas más estrictas para simplificar el modelo de uso.

## 2.4 Tasks: coroutines programadas en el loop

En términos prácticos:
una task es una coroutine vinculada al event loop y programada para ejecutarse.

API recomendada:

```python
task = asyncio.create_task(coroutine)
```

Puntos críticos:
- Crear una task la agenda automáticamente para ejecución.
- asyncio la asocia al loop activo sin que tengas que pasar loop manualmente.
- El loop agenda callbacks de la task; por eso perder la referencia de task puede ser peligroso.

## 2.5 Patrón de entrada recomendado

```python
import asyncio

async def main():
    ...

if __name__ == "__main__":
    asyncio.run(main())
```

Ventajas de asyncio.run:
- crea/cierra loop correctamente,
- ejecuta hasta que termine main,
- reduce errores de gestión manual del loop.

## 2.6 await: la parte más importante del HOWTO

El texto insiste: await no siempre se comporta igual.
Depende de qué objeto estás esperando.

### Caso A: await task

Cuando esperás una task:
- la coroutine actual cede control al event loop,
- el loop puede correr otros trabajos,
- cuando la task esperada termina, se agenda la continuación del awaiter.

Modelo mental válido para la mayoría de casos:
“esperar una task me saca del CPU actual y me deja volver más tarde”.

### Caso B: await coroutine (sin envolver en task)

El HOWTO remarca que esto puede sorprender:
- no tiene el mismo efecto de “ceder al loop” que await task.
- puede comportarse como una llamada encadenada más directa.

Consecuencia:
si abusás de await coroutine en loops internos, podés retrasar otras tareas ya agendadas.

### Ejemplo conceptual del artículo

Cuando hacés:

```python
await coro_a()
```

podés observar que se ejecutan varias coro_a seguidas antes de que otra task ya agendada (por ejemplo coro_b) reciba turno.

En cambio, usando:

```python
await asyncio.create_task(coro_a())
```

la cesión al loop es más explícita y suele mejorar la intercalación de trabajo.

### Debug recomendado

Para detectar monopolización del loop:

```python
asyncio.run(main(), debug=True)
```

El modo debug ayuda a identificar coroutines/tareas que retienen ejecución demasiado tiempo.

---

## 3) Parte 2: mecánica interna (nuts and bolts)

La segunda mitad del HOWTO explica cómo pasa el control por debajo de la sintaxis bonita.

## 3.1 coroutine.send(...)

send es el mecanismo de bajo nivel para arrancar o reanudar una coroutine.

Regla:
- primera reanudación: send(None)
- siguientes: send(valor) devuelve ese valor al punto suspendido

## 3.2 yield y propagación

En el modelo interno:
- yield pausa,
- devuelve control al caller,
- y cuando se reanuda, recibe un valor.

Con await ocurre una propagación de suspensiones por la cadena de llamadas.

## 3.3 __await__

await obj invoca obj.__await__().
Ese método retorna un iterador que puede yield.

Por eso, desde la mecánica del lenguaje, await está apoyado sobre el mismo tipo de protocolo de iteración/suspensión.

## 3.4 StopIteration.value como retorno final

Cuando una coroutine termina, internamente finaliza con StopIteration y el valor de retorno queda en StopIteration.value.

No lo usás directo en código normal async, pero entenderlo aclara por qué el sistema puede recuperar resultados al completar tareas.

## 3.5 Restricciones deliberadas

El HOWTO recuerda dos límites diseñados para simplicidad:
- yield from no está permitido dentro de coroutine común.
- usar yield dentro de async def convierte la función en async generator (otra categoría).

Estas restricciones evitan modelos mixtos confusos.

---

## 4) Futures

## 4.1 Qué representa un future

Un Future representa estado + eventual resultado de una operación.

Estados principales:
- pending
- cancelled
- done

Diferencia crítica:
- coroutine = la lógica de cómputo
- future = el “tablero de estado” de esa operación

## 4.2 Relación Task-Future

Task hereda de Future.
Por eso task tiene:
- estado,
- resultado/exception,
- callbacks al completar.

Esto explica muchas APIs de asyncio: tasks y futures comparten interfaz de espera/completitud.

## 4.3 Futures directos

También podés usar Future sin Task para construir tus propios mecanismos de coordinación:
- despertar cuando ocurra cierta condición,
- completar desde otra parte del sistema,
- crear “puntos de espera” custom.

---

## 5) Ejemplo largo: async sleep casero

El HOWTO construye una versión didáctica de asyncio.sleep para mostrar futures en acción.

## 5.1 Idea de diseño

Componentes:
- async_sleep crea un Future y espera ese Future.
- un watcher task revisa tiempo transcurrido.
- cuando toca despertar, watcher hace future.set_result(None).
- eso marca done y libera el await de async_sleep.

## 5.2 Implementación explicativa

```python
import asyncio
import time
import datetime

class YieldToEventLoop:
    def __await__(self):
        yield

async def _sleep_watcher(future: asyncio.Future, time_to_wake: float):
    while True:
        if time.time() >= time_to_wake:
            future.set_result(None)
            break
        await YieldToEventLoop()

async def async_sleep(seconds: float):
    future = asyncio.Future()
    time_to_wake = time.time() + seconds
    asyncio.create_task(_sleep_watcher(future, time_to_wake))
    await future

async def other_work():
    print("I like work. Work work.")

async def main():
    work_tasks = [
        asyncio.create_task(other_work()),
        asyncio.create_task(other_work()),
        asyncio.create_task(other_work()),
    ]

    print(
        "Beginning asynchronous sleep at time: "
        f"{datetime.datetime.now().strftime('%H:%M:%S')}"
    )
    await asyncio.create_task(async_sleep(3))
    print(
        "Done asynchronous sleep at time: "
        f"{datetime.datetime.now().strftime('%H:%M:%S')}"
    )

    await asyncio.gather(*work_tasks)

asyncio.run(main())
```

## 5.3 Qué enseña este ejemplo

- Un Future puede ser el “candado” que bloquea/libera una coroutine.
- La liberación no tiene que venir del mismo flujo.
- El loop sigue atendiendo otras tareas mientras el candado no se libera.

## 5.4 Precisión temporal

El sueño es de al menos N segundos, no exacto milimétricamente.

Razón:
la comprobación depende de los turnos del loop.
Esto también aplica conceptualmente a asyncio.sleep real.

## 5.5 Versión más simple sin Future

```python
async def simpler_async_sleep(seconds: float):
    time_to_wake = time.time() + seconds
    while True:
        if time.time() >= time_to_wake:
            return
        await YieldToEventLoop()
```

El HOWTO usa la versión con Future por valor pedagógico (mostrar versatilidad), no por ser la implementación mínima.

---

## 6) Riesgos comunes y anti-patrones

## 6.1 Monopolizar el loop

Si una coroutine tarda mucho sin ceder:
- aumenta latencia global,
- otras tareas “se congelan”.

Señales:
- salida en ráfagas de una sola tarea,
- timers imprecisos,
- respuestas tardías en red.

## 6.2 Crear task sin guardar referencia

Patrón peligroso:

```python
asyncio.create_task(do_work())
```

si no mantenés referencia y el flujo sale de scope, la task puede perderse antes de ejecutar/completar.

Mejor:

```python
t = asyncio.create_task(do_work())
await t
```

o registrar tasks en una colección controlada.

## 6.3 Confundir I/O-bound con CPU-bound

asyncio brilla en I/O-bound.
Trabajo CPU-bound pesado dentro del loop degrada todo el sistema.

Para CPU-bound:
- mover a ProcessPoolExecutor,
- o a workers/procesos separados.

## 6.4 Suponer que await siempre “cede igual”

No.
El artículo entero está construido para desmontar ese supuesto.

---

## 7) Patrones recomendados en proyectos reales

## 7.1 Estructura base

```python
import asyncio

async def main():
    ...

if __name__ == "__main__":
    asyncio.run(main())
```

## 7.2 Concurrencia explícita con create_task + gather

```python
tasks = [
    asyncio.create_task(job_1()),
    asyncio.create_task(job_2()),
    asyncio.create_task(job_3()),
]

results = await asyncio.gather(*tasks)
```

## 7.3 Supervisar errores de tasks

No ignores excepciones en tasks background.
Recuperarlas con gather, callbacks o manejo explícito.

## 7.4 Usar debug mode al desarrollar

```python
asyncio.run(main(), debug=True)
```

Especialmente útil para:
- detectar bloqueos largos,
- identificar awaits problemáticos,
- diagnosticar recursos no cerrados.

## 7.5 Diseñar puntos de cesión

En loops largos de lógica async:
- introducir awaits reales de I/O,
- o cesión explícita controlada.

Evitar funciones async “que en la práctica son síncronas largas”.

---

## 8) Mapa mental final

Resumen de alto valor:

1. async def crea funciones coroutine.
2. Llamarlas devuelve objetos coroutine.
3. El event loop coordina ejecución cooperativa.
4. create_task agenda coroutines como trabajos del loop.
5. await task suele ceder control al loop de forma clara.
6. await coroutine puede no intercalar como esperás.
7. Future representa estado/resultado; Task es un Future especializado.
8. La salud de un programa async depende de ceder control de manera frecuente y predecible.

---

## 9) Glosario rápido

- Event loop: coordinador de ejecución async.
- Coroutine function: función declarada con async def.
- Coroutine object: resultado de llamar una coroutine function.
- Task: coroutine agendada por el event loop.
- Future: objeto que modela estado y resultado de algo pendiente.
- Awaitable: objeto que puede esperarse con await.

---

## 10) Referencias relacionadas

- Asyncio (módulo): https://docs.python.org/es/3.14/library/asyncio.html
- Coroutines y Tasks: https://docs.python.org/es/3.14/library/asyncio-task.html
- Futures: https://docs.python.org/es/3.14/library/asyncio-future.html
- asyncio.run: https://docs.python.org/es/3.14/library/asyncio-runner.html#asyncio.run
- Debug mode: https://docs.python.org/es/3.14/library/asyncio-dev.html#asyncio-debug-mode
- HOWTO original: https://docs.python.org/es/3.14/howto/a-conceptual-overview-of-asyncio.html#a-conceptual-overview-of-asyncio
