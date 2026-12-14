La aplicación Doce-Factor img{ max-width: 100%; }

La aplicación Doce-Factor
# La aplicación Doce-Factor

## Adam Wiggins

Introducción
# Introducción

En la era moderna, el software se entrega comúnmente como un servicio: llamadas aplicaciones web, o software como servicio. La aplicación de doce factores es una metodología para crear aplicaciones de software como servicio que:

- Utilizar formatos declarativos para la automatización de la configuración, minimizar el tiempo y el costo para los nuevos desarrolladores que se unen al proyecto;
- Tener un contrato limpio con el sistema operativo subyacente, ofreciendo la máxima portabilidad entre entornos de ejecución;
- Son adecuados para el despliegue en plataformas modernas de nube, evitando la necesidad de servidores y administración de sistemas;
- Minimizar la divergencia entre desarrollo y producción, permitiendo el despliegue continuo para la máxima agilidad;
- Y puede escalar sin cambios significativos en las prácticas de herramientas, arquitectura o desarrollo.

La metodología de doce factores se puede aplicar a las aplicaciones escritas en cualquier lenguaje de programación, y que utilizan cualquier combinación de servicios de respaldo (base de datos, cola, caché de memoria, etc.).

## Antecedentes

Los contribuyentes a este documento han participado directamente en el desarrollo y despliegue de cientos de aplicaciones, y han sido testigos indirectamente del desarrollo, operación y escalado de cientos de miles de aplicaciones a través de nuestro trabajo en la plataforma Heroku.

Este documento sintetiza toda nuestra experiencia y observaciones sobre una amplia variedad de aplicaciones de software como servicio en la naturaleza. Es una triangulación sobre el desarrollo de aplicaciones prácticas ideales, prestando especial atención a la dinámica del crecimiento orgánico de una aplicación con el tiempo, la dinámica de colaboración entre los desarrolladores que trabajan en la base de código de la aplicación, y evitando el costo de la erosión del software.

Nuestra motivación es crear conciencia de algunos problemas sistémicos que hemos visto en el desarrollo de aplicaciones modernas, proporcionar un vocabulario compartido para discutir esos problemas, y ofrecer un conjunto de soluciones conceptuales amplias a esos problemas con la terminología acompañante. El formato está inspirado en los libros de Martin Fowler Patrones de Enterprise Application Architecture y Refactoring.

## ¿Quién debería leer este documento?

Cualquier aplicación de construcción de desarrolladores que funcione como servicio. Ops engineers who deployed or manage such applications.

I. Codebase
# I. Codebase

## Una base de código rastreada en el control de revisión, muchos despliegues

Una aplicación de doce factores siempre se rastrea en un sistema de control de versiones, como Git, Mercurial o Subversion. Una copia de la base de datos de seguimiento de revisiones se conoce como un repositorio de código, a menudo acortado a repo de código o simplemente repo.

Una base de código es cualquier reposo único (en un sistema centralizado de control de revisiones como Subversion), o cualquier conjunto de repos que compartan un root commit (en un sistema de control de revisión descentralizado como Git).

Un mapa de base de código para muchos despliegues

Siempre hay una correlación entre la base de código y la aplicación:

- Si hay múltiples bases de código, no es una aplicación -- es un sistema distribuido. Cada componente en un sistema distribuido es una aplicación, y cada uno puede cumplir individualmente con doce factores.
- Múltiples aplicaciones que comparten el mismo código son una violación de doce factores. La solución aquí es tener en cuenta el código compartido en bibliotecas que pueden incluirse a través del administrador de dependencia.

Sólo hay una base de código por aplicación, pero habrá muchos despliegues de la aplicación. Un despliegue es una instancia de ejecución de la aplicación. Esto es típicamente un sitio de producción, y uno o más sitios de estadificación. Además, cada desarrollador tiene una copia de la aplicación que se ejecuta en su entorno de desarrollo local, cada una de las cuales también califica como un despliegue.

La base de código es la misma en todos los despliegues, aunque diferentes versiones pueden estar activas en cada despliegue. Por ejemplo, un desarrollador tiene algunos compromisos que aún no se han desplegado para el estancamiento; el estancamiento tiene algunos compromisos que aún no se han desplegado en la producción. Pero todos comparten la misma base de código, lo que los hace identificables como diferentes despliegues de la misma aplicación.

II. Dependencias
# II. Dependencias

## Declarar y aislar dependencias

La mayoría de los idiomas de programación ofrecen un sistema de embalaje para distribuir bibliotecas de soporte, como CPAN para Perl o Rubygems para Ruby. Las bibliotecas instaladas a través de un sistema de embalaje pueden instalarse a nivel de todo el sistema (conocidas como "paquetes de sitio") o en el directorio que contiene la aplicación (conocida como "vendoring" o "bundling").

Una aplicación de doce factores nunca se basa en la existencia implícita de paquetes en todo el sistema. Declara todas las dependencias, por completo y exactamente, mediante una declaración de dependencia manifiesta. Además, utiliza una herramienta de aislamiento de dependencia durante la ejecución para asegurar que ninguna dependencia implícita "deje de" en el sistema circundante. La especificación de dependencia plena y explícita se aplica uniformemente a la producción y al desarrollo.

Por ejemplo, Gem Bundler for Ruby ofrece el formato manifiesto `Gemfile` para la declaración de dependencia y `exec abundante &apos; para el aislamiento de dependencia. En Python hay dos herramientas separadas para estos pasos: Pip se utiliza para la declaración y Virtualenv para el aislamiento. Incluso C tiene Autoconf para declaración de dependencia, y la vinculación estática puede proporcionar aislamiento de dependencia. No importa lo que la cadena de herramientas, la declaración de dependencia y el aislamiento deben ser utilizados siempre juntos - sólo uno o el otro no es suficiente para satisfacer doce factores.

Un beneficio de la declaración explícita de dependencia es que simplifica la configuración de los desarrolladores nuevos en la aplicación. El nuevo desarrollador puede comprobar la base de código de la aplicación en su máquina de desarrollo, requiriendo sólo el administrador de tiempo de funcionamiento y dependencia del lenguaje instalado como requisitos previos. Podrán configurar todo lo necesario para ejecutar el código de la aplicación con un comando determinista de construcción. Por ejemplo, el comando de construcción para Ruby/Bundler es `instalación abundante &apos; , mientras que para Clojure/Leiningen es `despimientos de color .

Las aplicaciones de 12 factores también no dependen de la existencia implícita de ninguna herramienta del sistema. Ejemplos incluyen el bombardeo hacia ImageMagick o `curl`. Si bien estas herramientas pueden existir en muchos o incluso en la mayoría de los sistemas, no hay garantía de que existan en todos los sistemas donde la aplicación pueda funcionar en el futuro, o si la versión encontrada en un sistema futuro será compatible con la aplicación. Si la aplicación necesita bombardear una herramienta del sistema, esa herramienta debe ser comercializada en la aplicación.

III. Config
# III. Config

## Almacenar config en el medio ambiente

El config de una aplicación es todo lo que es probable que varíe entre los despliegues (estancia, producción, entornos de desarrolladores, etc.). Esto incluye:

- Mangos de recursos a la base de datos, Memcached y otros servicios de apoyo
- Credenciales de servicios externos como Amazon S3 o Twitter
- Valores por despliegue, como el nombre de host canónico para el despliegue

Las aplicaciones a veces almacenan config como constantes en el código. Esto es una violación de doce factores, que requiere una separación estricta de los config del código. Config varía sustancialmente a través de implementos, el código no.

Una prueba de litmus para si una aplicación ha determinado correctamente que el código es si la base de código puede ser hecha de código abierto en cualquier momento, sin comprometer ninguna credenciales.

Tenga en cuenta que esta definición de "config" no incluye el config de aplicación interna, como 'config/routes.rb` en Rails, o cómo los módulos de código están conectados en primavera. Este tipo de configuración no varía entre los implementos, y así se hace mejor en el código.

Otro acercamiento al config es el uso de archivos de configuración que no se verifican en el control de revisión, como `config/database.yml` en Rails. Esta es una mejora enorme sobre el uso de constantes que se verifican en el repo de código, pero todavía tiene debilidades: es fácil comprobar erróneamente en un archivo de config al repo; hay una tendencia a que los archivos de config sean dispersos en diferentes lugares y diferentes formatos, lo que hace difícil ver y gestionar todo el configuración en un solo lugar. Además, estos formatos tienden a ser específicos para el lenguaje o el marco.

La aplicación de doce factores almacena config en variables ambientales (a menudo acortadas a env vars o env). Env vars son fáciles de cambiar entre los despliegues sin cambiar ningún código; a diferencia de los archivos de configuración, hay pocas posibilidades de que se verifiquen en el código repo accidentalmente; y a diferencia de archivos de configuración personalizados, u otros mecanismos de configuración como Java System Properties, son un estándar de lenguaje y OS-agnóstico.

Otro aspecto de la gestión de config es la agrupación. A veces, las aplicaciones se limitan a grupos nombrados (a menudo llamados "ambientes") nombrados por despliegues específicos, como el "desarrollo", "prueba" y entornos de producción en Rails. Este método no se escala de forma limpia: a medida que se crean más despliegues de la aplicación, se necesitan nuevos nombres de entorno, tales como `estancia &apos; o `qa &apos; . A medida que el proyecto crece aún más, los desarrolladores pueden agregar sus propios entornos especiales como 'joes-staging', dando como resultado una explosión combinatorial de config que hace que la gestión de los despliegues de la aplicación sea muy frágil.

En una aplicación de doce factores, los vars env son controles granulares, cada uno completamente ortogonal a otros vars env. Nunca se agrupan como "ambientes", sino que se gestionan independientemente para cada despliegue. Este es un modelo que se escala suavemente a medida que la aplicación se expande naturalmente en más despliegues durante su vida útil.

IV. Servicios de respaldo
# IV. Servicios de respaldo

## Treat backing services as attached resources

Un servicio de respaldo es cualquier servicio que la aplicación consume sobre la red como parte de su operación normal. Ejemplos incluyen datastores (como MySQL o CouchDB), sistemas de mensajería/aprendizaje (como RabbitMQ o Beanstalkd), servicios SMTP para correo electrónico de salida (como Postfix) y sistemas de caché (como Memcached).

Los servicios de respaldo como la base de datos son gestionados tradicionalmente por los mismos administradores de sistemas que el tiempo de ejecución de la aplicación. Además de estos servicios gestionados localmente, la aplicación también puede tener servicios proporcionados y gestionados por terceros. Ejemplos incluyen servicios SMTP (como Postmark), servicios de recolección de métricas (como New Relic o Loggly), servicios de activos binarios (como Amazon S3) e incluso servicios de consumo accesibles por API (como Twitter, Google Maps o Last.fm).

El código para una aplicación de doce factores no distingue entre los servicios locales y de terceros. A la aplicación, ambos son recursos adjuntos, accedidos a través de una URL u otro localizador/credenciales almacenados en el config. Un despliegue de la aplicación de doce factores debe ser capaz de cambiar una base de datos local MySQL con una administrada por un tercero (como Amazon RDS) sin ningún cambio en el código de la aplicación. Asimismo, un servidor SMTP local podría cambiarse con un servicio SMTP de terceros (como Postmark) sin cambios de código. En ambos casos, sólo el mango de recursos en el config necesita cambiar.

Cada servicio de respaldo es un recurso. Por ejemplo, una base de datos MySQL es un recurso; dos bases de datos MySQL (utilizadas para recortar en la capa de aplicación) califican como dos recursos distintos. La aplicación de doce factores trata estas bases de datos como recursos adjuntos, lo que indica su acoplamiento suelto al despliegue al que se adjuntan.

Los recursos se pueden adjuntar y desvincular a los despliegues a voluntad. Por ejemplo, si la base de datos de la aplicación se está comportando mal debido a un problema de hardware, el administrador de la aplicación podría crear un nuevo servidor de bases de datos restaurado de una copia de seguridad reciente. La base de datos de producción actual podría desvincularse, y la nueva base de datos adjunta, todo sin ningún cambio de código.

V. Construir, soltar, correr
# V. Construir, soltar, correr

## Etapas de construcción y ejecución rigurosamente separadas

Una base de código se transforma en un despliegue (no-desarrollo) a través de tres etapas:

- La etapa de construcción es una transformación que convierte un código repo en un paquete ejecutable conocido como una construcción. Utilizando una versión del código en un commit especificado por el proceso de despliegue, las dependencias de fetches de fase de construcción y proveedores y compila binarios y activos.
- La etapa de lanzamiento lleva la construcción producida por la etapa de construcción y la combina con el configuración actual del despliegue. La liberación resultante contiene tanto la construcción como el config y está listo para la ejecución inmediata en el entorno de ejecución.
- La etapa de ejecución (también conocida como "tiempo de ejecución") dirige la aplicación en el entorno de ejecución, lanzando algunos de los procesos de la aplicación contra una versión seleccionada.

El código se convierte en una construcción, que se combina con config para crear una liberación.

La aplicación de doce factores utiliza una separación estricta entre las etapas de construcción, liberación y ejecución. Por ejemplo, es imposible hacer cambios en el código en tiempo de ejecución, ya que no hay manera de propagar esos cambios de nuevo a la etapa de construcción.

Las herramientas de despliegue suelen ofrecer herramientas de gestión de la liberación, sobre todo la capacidad de volver a una versión anterior. Por ejemplo, la herramienta de implementación de Capistrano almacena versiones en un subdirectorio llamado `releases`, donde la versión actual es un enlace al directorio de lanzamiento actual. Su comando 'rollback' hace que sea fácil volver rápidamente a una versión anterior.

Cada lanzamiento debe tener siempre un ID de liberación único, como un timetamp de la liberación (como `2011-04-06-20:32:17`) o un número de aumento (como `v100`). Las versiones son sólo un libro de apéndice y una liberación no puede ser mutada una vez que se crea. Cualquier cambio debe crear una nueva versión.

Los desarrolladores de la aplicación inician los constructos cuando se implementa el nuevo código. La ejecución del tiempo de ejecución, por contraste, puede ocurrir automáticamente en casos como un reinicio del servidor, o un proceso bloqueado siendo reiniciado por el administrador del proceso. Por lo tanto, la etapa de ejecución debe mantenerse a tan pocas partes móviles como sea posible, ya que los problemas que impiden que una aplicación funcione pueden hacer que se rompa en mitad de la noche cuando no hay desarrolladores a mano. La etapa de construcción puede ser más compleja, ya que los errores siempre están en primer plano para un desarrollador que está impulsando el despliegue.

VI. Procesos
# VI. Procesos

## Ejecutar la aplicación como uno o más procesos apátridas

La aplicación se ejecuta en el entorno de ejecución como uno o más procesos.

En el caso más simple, el código es un script independiente, el entorno de ejecución es un ordenador portátil local del desarrollador con un tiempo de ejecución de lenguaje instalado, y el proceso se lanza a través de la línea de comandos (por ejemplo, 'python my script.py'). En el otro extremo del espectro, un despliegue de producción de una aplicación sofisticada puede utilizar muchos tipos de procesos, instantáneamente en cero o más procesos de funcionamiento.

Los procesos de doce factores son apátridas y no comparten nada. Cualquier dato que tenga que persistir debe ser almacenado en un servicio de respaldo estatal, típicamente una base de datos.

El espacio de memoria o sistema de archivos del proceso se puede utilizar como un caché breve, de una sola transacción. Por ejemplo, descargando un archivo grande, operando en él, y almacenando los resultados de la operación en la base de datos. La aplicación de doce factores nunca supone que nada caché en la memoria o en el disco estará disponible en una solicitud o trabajo futuro - con muchos procesos de cada tipo de funcionamiento, las posibilidades son altas que una solicitud futura será servida por un proceso diferente. Incluso cuando se ejecute sólo un proceso, un reinicio (triggered by code deployment, config change, or the execution environment relocating the process to a different physical location) generalmente borrará todo el estado local (por ejemplo, memoria y sistema de archivos).

Los empaquetadores de activos (como Jammit o django-assetpackager) utilizan el sistema de archivos como caché para los activos compilados. Una aplicación de doce factores prefiere hacer esta compilación durante la etapa de construcción, como el oleoducto de activos Rails, en lugar de correr.

Algunos sistemas web dependen de "sesiones pegajosas" -- es decir, datos de sesión de usuario en memoria del proceso de la aplicación y esperando que las futuras solicitudes del mismo visitante sean enrutadas al mismo proceso. Las sesiones pegajosas son una violación de doce factores y nunca deben usarse ni basarse en ellas. Los datos del estado de sesión son un buen candidato para una tienda de datos que ofrece tiempo de expansión, como Memcached o Redis.

VII. Port binding
# VII. Port binding

## Export services via port binding

Las aplicaciones web se ejecutan a veces dentro de un contenedor webserver. Por ejemplo, las aplicaciones PHP podrían funcionar como un módulo dentro de Apache HTTPD, o las aplicaciones Java podrían funcionar dentro de Tomcat.

La aplicación de doce factores es completamente autocontenida y no depende de la inyección de tiempo de ejecución de un servidor web en el entorno de ejecución para crear un servicio de localización web. La aplicación web exporta HTTP como un servicio vinculante para un puerto, y escuchando solicitudes que entran en ese puerto.

In a local development environment, the developer visits a service URL like `http://localhost:5000/` to access the service exported by their app. En el despliegue, una capa de enrutamiento maneja las solicitudes de enrutamiento de un nombre de host público a los procesos web con destino al puerto.

Esto se aplica normalmente mediante la declaración de dependencia para agregar una biblioteca de servidores web a la aplicación, como Tornado para Python, Thin para Ruby, o Jetty para Java y otros idiomas basados en JVM. Esto sucede completamente en el espacio de usuario, es decir, dentro del código de la aplicación. El contrato con el entorno de ejecución es vinculante para un puerto para atender solicitudes.

HTTP no es el único servicio que se puede exportar por unión de puerto. Casi cualquier tipo de software del servidor se puede ejecutar a través de un proceso vinculante para un puerto y esperando solicitudes entrantes. Ejemplos incluyen eyabberd (hablando XMPP), y Redis (hablando el protocolo Redis).

Tenga en cuenta también que el enfoque de unión de puertos significa que una aplicación puede convertirse en el servicio de respaldo para otra aplicación, proporcionando la URL a la aplicación de respaldo como un mango de recursos en el config para la aplicación que consume.

VIII. Concurrencia
# VIII. Concurrencia

## Escala a través del modelo de proceso

Cualquier programa informático, una vez ejecutado, está representado por uno o más procesos. Las aplicaciones web han tomado una variedad de formas de ejecución de procesos. Por ejemplo, los procesos PHP se ejecutan como procesos infantiles de Apache, iniciados bajo demanda según sea necesario por volumen de solicitud. Los procesos de Java toman el enfoque opuesto, ya que el JVM proporciona un uso masivo que reserva un gran bloque de recursos del sistema (CPU y memoria) en la puesta en marcha, concurrencia gestionada internamente a través de hilos. En ambos casos, el proceso de ejecución (es) sólo es mínimamente visible para los desarrolladores de la aplicación.

La escala se expresa como procesos de ejecución, la diversidad de la carga de trabajo se expresa como tipos de procesos.

En la aplicación de doce factores, los procesos son un ciudadano de primera clase. Los procesos en la aplicación de doce factores toman cues fuertes del modelo de proceso unix para ejecutar los daemons de servicio. Utilizando este modelo, el desarrollador puede diseñar su aplicación para manejar diversas cargas de trabajo asignando cada tipo de trabajo a un tipo de proceso. Por ejemplo, las solicitudes de HTTP pueden ser manejadas por un proceso web, y las tareas de fondo de larga duración manejadas por un proceso de trabajo.

Esto no excluye los procesos individuales del manejo de su propia multiplexación interna, a través de hilos dentro del tiempo de ejecución VM, o el modelo asinc/evented encontrado en herramientas tales como EventMachine, Twisted, o Node.js. Pero un VM individual sólo puede crecer tan grande (escala vertical), por lo que la aplicación también debe ser capaz de abarcar múltiples procesos que se ejecutan en múltiples máquinas físicas.

El modelo de proceso realmente brilla cuando llega el momento de escalar. La naturaleza de los procesos de aplicación de doce factores, horizontalmente partícipes, significa que añadir más concurrencia es una operación sencilla y fiable. El conjunto de tipos de procesos y el número de procesos de cada tipo se conoce como la formación de procesos.

Los procesos de aplicación de 12 factores nunca deben desmonizar o escribir archivos PID. En su lugar, confíe en el gestor de procesos del sistema operativo (como Upstart, un administrador de procesos distribuidos en una plataforma de nube, o una herramienta como Foreman en desarrollo) para gestionar flujos de salida, responder a procesos desplomados, y manejar reiniciamientos y cierres iniciados por el usuario.

IX. Desechabilidad
# IX. Desechabilidad

## Maximizar la robustez con arranque rápido y cierre elegante

Los procesos de la aplicación de doce factores son desechables, lo que significa que pueden iniciarse o detenerse un momento de aviso. Esto facilita el rápido escalado elástico, el rápido despliegue de cambios de código o de configuración, y la robustez de la producción se despliega.

Los procesos deben esforzarse para minimizar el tiempo de inicio. Idealmente, un proceso toma unos segundos desde el momento en que el comando de lanzamiento se ejecuta hasta que el proceso esté listo y listo para recibir solicitudes o trabajos. El tiempo de inicio pequeño proporciona más agilidad para el proceso de liberación y escalar hacia arriba; y ayuda a la robustez, porque el gestor de procesos puede mover más fácilmente procesos a nuevas máquinas físicas cuando se justifica.

Los procesos se apagan con gracia cuando reciben una señal SIGTERM del administrador del proceso. Para un proceso web, se logra un cierre agraciado cesando a escuchar en el puerto de servicio (rehusando cualquier nueva solicitud), permitiendo que cualquier solicitud actual termine y luego salga. Implícito en este modelo es que las solicitudes de HTTP son cortas (no más de unos segundos), o en el caso de una larga votación, el cliente debe intentar perfectamente reconectarse cuando se pierda la conexión.

Para un proceso obrero, se logra un cierre agraciado al devolver el trabajo actual a la cola de trabajo. Por ejemplo, en RabbitMQ el trabajador puede enviar un `NACK`; en Beanstalkd, el trabajo es devuelto a la cola automáticamente cuando un trabajador se desconecta. Los sistemas basados en bloqueos como Delayed Job necesitan estar seguros de liberar su bloqueo en el registro de trabajo. Implícito en este modelo es que todos los empleos son reentrant, que normalmente se logra envolviendo los resultados en una transacción, o haciendo la operación idempotente.

Los procesos también deben ser robustos contra la muerte repentina, en el caso de un fracaso en el hardware subyacente. Si bien esto es una ocurrencia mucho menos común que un apasionado cierre con `SIGTERM`, todavía puede suceder. Un enfoque recomendado es el uso de un backend de cola robusta, como Beanstalkd, que devuelve empleo a la cola cuando los clientes se desconectan o se desconectan. De cualquier manera, una aplicación de doce factores se arquitecto para manejar interrupciones inesperadas y no graciosas. El diseño sólo de Crash lleva este concepto a su conclusión lógica.

X. paridad Dev/prod
# X. paridad Dev/prod

## Mantener el desarrollo, el estancamiento y la producción lo más parecido posible

Históricamente, ha habido importantes lagunas entre el desarrollo (un desarrollador que hace ediciones en vivo a un despliegue local de la aplicación) y la producción (un despliegue continuo de la aplicación a la que acceden los usuarios finales). Estas lagunas se manifiestan en tres esferas:

- El intervalo de tiempo: Un desarrollador puede trabajar en código que lleva días, semanas o incluso meses para entrar en producción.
- La brecha de personal: Los desarrolladores escriben código, los ingenieros de operaciones lo despliegan.
- La brecha de herramientas: Los desarrolladores pueden estar usando una pila como Nginx, SQLite y OS X, mientras que la producción implementada utiliza Apache, MySQL y Linux.

La aplicación de doce factores está diseñada para el despliegue continuo manteniendo la brecha entre desarrollo y producción pequeña. Viendo las tres lagunas descritas anteriormente:

- Haga la brecha de tiempo pequeña: un desarrollador puede escribir código y tenerlo desplegado horas o incluso minutos después.
- Hacer que la brecha de personal sea pequeña: los desarrolladores que escribieron código están íntimamente involucrados en el despliegue y observar su comportamiento en la producción.
- Hacer que las herramientas se desaparezcan: mantener el desarrollo y la producción lo más similar posible.

Sumar la anterior en una tabla:

Aplicación tradicionalTwelve-factor appTiempo entre implementosWeeksHoursProfesionales vs code deploymentersDifferent peopleSame peopleDev vs production environmentsDivergentAs similar as possible
Los servicios de respaldo, como la base de datos de la aplicación, el sistema de colas o caché, es un área donde la paridad dev/prod es importante. Muchos idiomas ofrecen bibliotecas que simplifican el acceso al servicio de respaldo, incluyendo adaptadores a diferentes tipos de servicios. Algunos ejemplos figuran en el cuadro que figura a continuación.

TipoIdiomaLibraryAdaptersDatabaseRuby/RailsActiveRecordMySQL, PostgreSQL, SQLiteQueuePython/DjangoCeleryRabbitMQ, Beanstalkd, RedisCacheRuby/RailsActiveSupport::CacheMemory, filesystem, Memcached
Los desarrolladores a veces encuentran un gran atractivo en el uso de un servicio de respaldo ligero en sus entornos locales, mientras que un servicio de respaldo más serio y robusto será utilizado en la producción. Por ejemplo, usando SQLite localmente y PostgreSQL en producción; o memoria de proceso local para caché en desarrollo y Memcached en producción.

El desarrollador de doce factores resiste el impulso de utilizar diferentes servicios de respaldo entre desarrollo y producción, incluso cuando los adaptadores teóricamente abstraen cualquier diferencia en los servicios de apoyo. Diferencias entre los servicios de apoyo significan que las pequeñas incompatibilidades crecen, causando un código que funcionó y pasó pruebas en el desarrollo o estadificación para fracasar en la producción. Estos tipos de errores crean fricción que desincentiva el despliegue continuo. El costo de esta fricción y el consiguiente amortiguamiento del despliegue continuo es extremadamente alto cuando se considera en conjunto durante toda la vida de una aplicación.

Los servicios locales ligeros son menos convincentes de lo que antes eran. Los servicios de respaldo modernos como Memcached, PostgreSQL y RabbitMQ no son difíciles de instalar y ejecutar gracias a los sistemas de embalaje modernos, como Homebrew y apt-get. El costo de instalación y utilización de estos es bajo en comparación con el beneficio de la paridad dev/prod y el despliegue continuo.

Los adaptadores a diferentes servicios de respaldo siguen siendo útiles, porque hacen que la porción a nuevos servicios de respaldo sea relativamente indolorosa. Pero todos los despliegues de la aplicación (ambientes de desarrollo, estadificación, producción) deberían usar el mismo tipo y versión de cada uno de los servicios de respaldo.

XI. Logs
# XI. Logs

## Treat logs as event streams

Los registros proporcionan visibilidad en el comportamiento de una aplicación en ejecución. En entornos basados en servidores se escriben comúnmente a un archivo en disco (un "logfile"); pero esto es sólo un formato de salida.

Los registros son la corriente de eventos agregados y ordenados por tiempo recogidos de las corrientes de salida de todos los procesos de funcionamiento y los servicios de respaldo. Los registros en su forma prima son típicamente un formato de texto con un evento por línea (aunque los retrocesos de excepciones pueden abarcar múltiples líneas). Los registros no tienen un comienzo o un fin fijos, pero fluyen continuamente mientras la aplicación esté operando.

Una aplicación de doce factores nunca se preocupa por el enrutamiento o almacenamiento de su flujo de salida. No debe intentar escribir o gestionar los archivos de registro. En su lugar, cada proceso de ejecución escribe su flujo de eventos, incomprensible, a `estdout`. Durante el desarrollo local, el desarrollador verá este flujo en primer plano de su terminal para observar el comportamiento de la aplicación.

En los despliegues de estadificación o producción, cada flujo de proceso será capturado por el entorno de ejecución, collado junto con todas las demás corrientes de la aplicación, y enrutándose a uno o más destinos finales para ver y archivar a largo plazo. Estos destinos de archivo no son visibles o configurables por la aplicación, y en cambio son gestionados completamente por el entorno de ejecución. Los routers de registro de código abierto (como Logplex y Fluent) están disponibles para este propósito.

El flujo de eventos para una aplicación se puede enrutar a un archivo, o observar a través de la cola en tiempo real en un terminal. Lo más importante, el flujo se puede enviar a un sistema de indexación y análisis de registros como Splunk, o un sistema de almacenamiento de datos de uso general como Hadoop/Hive. Estos sistemas permiten una gran potencia y flexibilidad para introducir el comportamiento de una aplicación con el tiempo, incluyendo:

- Encontrar eventos específicos en el pasado.
- Gráfico a gran escala de tendencias (como solicitudes por minuto).
- Alerta activa según heurística definida por el usuario (como una alerta cuando la cantidad de errores por minuto supera un determinado umbral).

XII. Procesos de cálculo
# XII. Procesos de cálculo

## Ejecutar tareas de administración/gestión como procesos únicos

La formación de procesos es el conjunto de procesos que se utilizan para hacer el negocio regular de la aplicación (como la tramitación de solicitudes web) mientras se ejecuta. Por separado, los desarrolladores a menudo desean realizar tareas administrativas o de mantenimiento únicas para la aplicación, tales como:

- Ejecutando las migraciones de bases de datos (por ejemplo, `manage.py syncdb` en Django, `rake db:migrate` en Rails).
- Dirigir una consola (también conocida como un shell REPL) para ejecutar código arbitrario o inspeccionar los modelos de la aplicación contra la base de datos en vivo. La mayoría de los idiomas proporcionan un REPL dirigiendo el intérprete sin ningún argumento (por ejemplo, `python &apos; o `erl &apos; ) o en algunos casos tienen un comando separado (por ejemplo, `irb &apos; para Ruby, `rails consola` para Rails).
- Ejecutar scripts de una sola vez comprometidos en el repo de la aplicación (por ejemplo, `php scripts/fix bad records.php`).

Los procesos de administración One-off deben ejecutarse en un entorno idéntico como los procesos regulares de largo plazo de la aplicación. Corren contra una liberación, usando el mismo código y config que cualquier proceso se ejecuta contra esa liberación. El código admin debe enviar con código de aplicación para evitar problemas de sincronización.

Las mismas técnicas de aislamiento de dependencia deben utilizarse en todos los tipos de procesos. Por ejemplo, si el proceso web de Ruby utiliza el comando `bundle exec thin start`, entonces una migración de la base de datos debe utilizar `bundle exec rake db:migrate`. Asimismo, un programa Python que utiliza Virtualenv debe utilizar el proveedor `bin/python` para ejecutar tanto el servidor web Tornado como cualquier `manage.py` procesos de administración.

Doce-factor favorece firmemente los lenguajes que proporcionan una cáscara REPL fuera de la caja, y que hace fácil ejecutar scripts one-off. En un despliegue local, los desarrolladores invocan procesos de administración one-off por un comando directo de shell dentro del directorio de verificación de la aplicación. En un despliegue de producción, los desarrolladores pueden utilizar ssh u otro mecanismo remoto de ejecución de comandos proporcionado por el entorno de ejecución de ese despliegue para ejecutar tal proceso.
