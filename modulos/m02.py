MODULE = {
    "num": "02",
    "title": "Diseñar el sistema",
    "sub": "Alcance, arquitectura y las decisiones que determinan el coste de cambiar",
    "lessons": [
        {
            "id": "agentm2l1",
            "lnum": 1,
            "title": "Del caso de uso al alcance",
            "minutes": 11,
            "lead": "La mayoría de los agentes que fracasan no fallan por el modelo, sino por un alcance mal definido. «Que gestione las incidencias» suena razonable hasta que hay que decidir qué es una incidencia, quién puede cerrarla y qué ocurre cuando la información no basta. Diseñar empieza por convertir esa frase en un problema observable.",
            "diagram": ("flow", ["Problema", "Actores", "Alcance", "Criterios", "Límites"]),
            "caption": "El alcance no es una lista de funciones: es un acuerdo sobre qué problema se resuelve, para quién y con qué límites.",
            "sections": [
                {
                    "h": "Entender el contexto y los actores",
                    "p": [
                        "Antes de escribir un prompt conviene responder dónde ocurre la tarea, quién la ejecuta hoy y qué herramientas usa. El contexto incluye los sistemas disponibles, los datos que llegan y las restricciones del entorno: horarios, idiomas, normativa, permisos. Un agente que desconoce esas condiciones tomará decisiones válidas en abstracto e inviables en la práctica.",
                        "Los actores no son solo los usuarios finales. Están quienes aprueban, quienes corrigen, quienes reciben las acciones del agente y quienes asumen el riesgo. Cada uno tiene expectativas distintas: el usuario quiere rapidez, el responsable de cumplimiento quiere trazabilidad, el equipo de operaciones quiere menos interrupciones. Un buen alcance nombra a esos actores y explicita qué necesita cada uno.",
                        "También hay que distinguir entre el solicitante y el beneficiario. Quien pide el agente puede ser un directivo que quiere reducir costes; quien lo usa puede ser un empleado que teme perder control. Ignorar esa diferencia produce sistemas técnicamente correctos y socialmente rechazados.",
                    ],
                },
                {
                    "h": "Definir el objetivo y los criterios de éxito",
                    "p": [
                        "Un objetivo útil se puede observar. «Mejorar el soporte» no lo es; «responder el 60 % de las consultas de facturación sin escalar y con una precisión verificada del 90 %» sí. La segunda formulación define el alcance, la métrica y el nivel de autonomía. También permite saber cuándo el proyecto ha terminado o debe cancelarse.",
                        "Los criterios deben cubrir más de una dimensión. Está la calidad de la tarea, pero también el tiempo de respuesta, el coste por caso, la satisfacción del usuario y la seguridad. Un agente que acierta mucho pero tarda cinco minutos puede ser inútil en un chat. Uno que responde rápido pero inventa datos puede ser peor que no tener agente.",
                        "Conviene escribir además los criterios de fracaso. ¿Qué resultado haría abandonar el proyecto? Tenerlos desde el principio evita racionalizar malos resultados y ayuda a distinguir un problema de diseño de un problema de expectativas.",
                    ],
                },
                {
                    "h": "Acotar el alcance y los límites",
                    "p": [
                        "El alcance define qué entra y qué queda fuera. Un agente de facturación puede responder preguntas sobre importes y plazos, pero no modificar datos bancarios ni emitir reembolsos. Esa frontera no es una limitación técnica: es una decisión de producto que protege al usuario y al negocio. Cuanto más clara sea, más fácil será diseñar herramientas, permisos y pruebas.",
                        "Los límites incluyen también el volumen y la calidad de los datos. Si el agente solo puede consultar documentos desactualizados, su alcance real es menor de lo que parece. Si la API tarda ocho segundos, la experiencia cambia. Diseñar sin medir esas restricciones lleva a prometer capacidades que el sistema no puede sostener.",
                        "Por último, hay límites organizativos: quién mantiene el agente, quién revisa sus fallos, quién actualiza las políticas y quién responde cuando algo sale mal. Un alcance sin dueño es un proyecto sin final. La claridad sobre esas responsabilidades es parte del diseño, no un trámite posterior.",
                    ],
                },
            ],
            "brief": [
                "El contexto incluye sistemas, datos, permisos y restricciones del entorno real",
                "Los actores tienen necesidades distintas: usuario, operaciones, cumplimiento y negocio",
                "Un objetivo observable incluye métrica, umbral y nivel de autonomía",
                "El alcance define qué queda fuera y quién asume cada responsabilidad",
            ],
            "keys": [
                "Convierte el objetivo en una frase que se pueda medir y verificar.",
                "Nombra a todos los actores, incluidos los que reciben las acciones del agente.",
                "Escribe criterios de éxito y de fracaso antes de construir.",
                "Define explícitamente qué queda fuera del alcance.",
                "Asigna dueño, presupuesto y proceso de revisión desde el primer día.",
            ],
            "example": "Un equipo quiere un agente que «resuelva incidencias de TI». Al acotar, descubre que el 70 % son solicitudes de acceso que siguen un flujo fijo y el 30 % requieren diagnosticar fallos. Definen dos alcances: automatización para las solicitudes y un agente de diagnóstico que solo sugiere pasos, sin ejecutar cambios. El objetivo se vuelve medible: reducir el tiempo de primera respuesta sin aumentar los accesos concedidos por error.",
            "caution": "Un alcance que crece durante el proyecto es la forma más común de arruinar un agente. Cada nueva capacidad añade herramientas, permisos, pruebas y modos de fallo; trátala como un cambio de producto, no como un detalle de implementación.",
            "search": "alcance caso de uso contexto actores objetivo criterios éxito límites responsabilidad incidencias TI permisos",
        },
        {
            "id": "agentm2l2",
            "lnum": 2,
            "title": "Arquitectura de un sistema agéntico",
            "minutes": 12,
            "lead": "Un agente no es un prompt gigante. Es una arquitectura con una interfaz, un orquestador, un conjunto de habilidades, memoria, acceso a conocimiento y mecanismos de control. Separar esas piezas permite razonar sobre fallos, sustituir componentes y probar cada capa sin reconstruir todo el sistema.",
            "diagram": ("stack", ["Interfaz", "Orquestador", "Habilidades", "Conocimiento", "Memoria", "Controles"]),
            "caption": "Cada capa tiene una responsabilidad distinta. Mezclarlas en un único prompt hace imposible saber dónde corregir un fallo.",
            "sections": [
                {
                    "h": "Las capas del sistema",
                    "p": [
                        "La interfaz recibe la petición y muestra el resultado. Puede ser un chat, un formulario, una llamada de voz o una API. Su trabajo no es solo estético: define qué información llega al agente, qué confirmaciones pide y cómo se presenta la incertidumbre. Una interfaz que oculta los pasos del agente dificulta la confianza; una que los muestra todos puede abrumar.",
                        "El orquestador decide qué hacer a continuación. Recibe el objetivo, consulta el estado, elige una habilidad y evalúa el resultado. Es el componente que implementa el bucle. Las habilidades encapsulan capacidades concretas: consultar un pedido, redactar un correo, calcular un descuento. El conocimiento aporta datos externos mediante búsqueda o recuperación. La memoria conserva lo relevante entre pasos y sesiones.",
                        "Los controles atraviesan todas las capas: validación de argumentos, permisos, límites de pasos, presupuestos, guardrails de contenido y registro de trazas. No son un módulo al final del diagrama; son una propiedad del sistema. Un agente sin controles es una demostración, no un producto.",
                    ],
                },
                {
                    "h": "Patrones de organización",
                    "p": [
                        "El patrón más simple es un agente único con un conjunto pequeño de herramientas. Funciona bien cuando la tarea es acotada y el catálogo de acciones cabe en la ventana de contexto. Su ventaja es la trazabilidad: hay un solo hilo de decisión. Su límite es la complejidad: a medida que crecen las herramientas y las reglas, el modelo confunde opciones y pierde precisión.",
                        "El siguiente patrón es el flujo con etapas: una secuencia de pasos donde algunas etapas usan un modelo y otras son deterministas. Es más fácil de probar y de auditar que un agente libre, y suele ser la elección correcta para procesos regulados. La autonomía se concentra en las etapas ambiguas y el resto se ejecuta con código.",
                        "Cuando la tarea se divide en roles claros aparece el patrón multiagente: un coordinador reparte trabajo entre especialistas. Puede mejorar la calidad en problemas amplios, pero añade coste, latencia y nuevas formas de fallo. Antes de adoptarlo conviene agotar las opciones más simples; muchos sistemas multiagente son un flujo con etapas disfrazado.",
                    ],
                },
                {
                    "h": "Qué debe ser explícito",
                    "p": [
                        "Toda arquitectura agéntica necesita un estado explícito. Qué sabe el sistema, qué ha intentado, qué queda pendiente y qué decisiones se tomaron. Ese estado permite reanudar una tarea, depurar un fallo y evitar repetir acciones. Si el estado vive solo en el historial de mensajes, cualquier resumen o truncamiento lo destruye.",
                        "También deben ser explícitos los contratos entre capas. La interfaz sabe qué formato espera el orquestador; el orquestador sabe qué entradas y salidas tiene cada habilidad; la memoria sabe qué se guarda y durante cuánto tiempo. Los contratos implícitos funcionan en la demo y fallan en producción, cuando un componente cambia sin que los demás lo sepan.",
                        "Y debe ser explícito el modelo de fallo. Qué ocurre si la herramienta tarda, si devuelve un error, si el modelo alucina o si el usuario cambia de objetivo. La arquitectura no es un dibujo para la presentación: es la lista de decisiones que permiten saber dónde mirar cuando algo se rompe.",
                    ],
                },
            ],
            "brief": [
                "Interfaz, orquestador, habilidades, conocimiento, memoria y controles son capas distintas",
                "El orquestador implementa el bucle; las habilidades encapsulan acciones concretas",
                "Los patrones van de agente único a flujo por etapas y multiagente",
                "Estado, contratos y modos de fallo deben ser explícitos, no implícitos en el prompt",
            ],
            "keys": [
                "Dibuja la arquitectura antes de escribir instrucciones y nombra cada responsabilidad.",
                "Empieza por el patrón más simple que resuelva el problema.",
                "Mantén el estado fuera del historial de mensajes para poder reanudar y auditar.",
                "Define contratos de entrada y salida entre capas.",
                "Trata los controles como una propiedad transversal, no como un añadido final.",
            ],
            "example": "Un agente de compras revisa solicitudes, consulta presupuesto y prepara órdenes. La primera versión mete todo en un prompt: políticas, catálogo, historial y formato de salida. Cuando falla una orden, nadie sabe si el problema fue la política, el dato del proveedor o el formato. La segunda versión separa orquestador, habilidad de consulta, habilidad de presupuesto y validador de importes. El fallo se localiza en minutos.",
            "caution": "Un diagrama con muchas cajas no es una arquitectura. Si no puedes explicar qué entra y qué sale de cada caja, y qué ocurre cuando falla, el dibujo solo está escondiendo complejidad.",
            "search": "arquitectura agente interfaz orquestador habilidades conocimiento memoria controles patrón agente único flujo etapas multiagente estado contratos",
        },
        {
            "id": "agentm2l3",
            "lnum": 3,
            "title": "Decisiones y compensaciones",
            "minutes": 11,
            "lead": "No existe un diseño de agente que sea mejor en todo. Cada decisión mejora una dimensión y empeora otra: velocidad frente a precisión, autonomía frente a control, modelo grande frente a coste. La madurez de un equipo se nota en que puede nombrar la compensación que está aceptando y justificarla con datos.",
            "diagram": ("matrix", {"rows": ["Velocidad", "Precisión", "Autonomía", "Coste"], "cols": ["Ganancia", "Pérdida", "Mitigación"], "mark": 0}),
            "caption": "Cada fila es una tensión real. La columna de mitigación es la que convierte una preferencia en una decisión de ingeniería.",
            "sections": [
                {
                    "h": "Construir, comprar o componer",
                    "p": [
                        "La primera decisión es de origen. Construir da control sobre el comportamiento, los datos y la integración, pero exige equipo, mantenimiento y tiempo. Comprar acelera el arranque, pero impone límites en personalización, precios y privacidad. Componer —usar modelos y plataformas para las piezas genéricas y desarrollar solo lo diferencial— suele ser el equilibrio más frecuente.",
                        "La elección depende de dónde está la ventaja competitiva. Si la calidad del agente depende de un conocimiento propietario, conviene controlar esa capa. Si depende de infraestructura genérica, construirla desde cero es una distracción. También importa el coste de salida: un proveedor barato hoy puede ser caro mañana si migrar requiere reescribir herramientas y prompts.",
                        "En la práctica, la pregunta útil es qué parte del sistema cambiará más. Esa parte debe ser fácil de sustituir. La arquitectura con contratos claros permite cambiar el modelo o el proveedor sin tocar la lógica de negocio. La que mezcla todo en un prompt acopla el producto a una decisión técnica.",
                    ],
                },
                {
                    "h": "Velocidad, precisión y coste",
                    "p": [
                        "Los modelos grandes suelen ser más capaces y más lentos y caros. Los pequeños responden antes y cuestan menos, pero fallan más en tareas que requieren razonamiento complejo. La solución rara vez es elegir uno para todo: un patrón de cascada usa un modelo barato para clasificar o resolver lo fácil y escala al caro solo cuando la confianza es baja.",
                        "La latencia también se combate con diseño. Paralelizar consultas independientes, cachear resultados estables, transmitir la respuesta por partes y evitar pasos que no aportan. Un agente que hace cinco llamadas secuenciales de un segundo se percibe como lento aunque cada llamada sea rápida. Medir el recorrido completo, no solo el modelo, es imprescindible.",
                        "El coste debe medirse por tarea completada, no por token. Un agente barato que necesita tres intentos puede salir más caro que uno preciso que acierta a la primera. Y el coste incluye la revisión humana de los fallos: si el agente genera trabajo de corrección, el ahorro es ficticio.",
                    ],
                },
                {
                    "h": "Autonomía, control y escalabilidad",
                    "p": [
                        "Más autonomía permite resolver más casos sin intervención, pero reduce la capacidad de anticipar errores. El control se recupera con aprobaciones, límites de acción, entornos de prueba y posibilidad de deshacer. La clave es graduar: autonomía total para acciones reversibles y de bajo riesgo; confirmación para acciones costosas; prohibición para lo irreversible.",
                        "La escalabilidad no es solo técnica. Un agente que funciona con diez usuarios puede colapsar con mil porque las herramientas tienen límites de tasa, porque el coste se multiplica o porque el equipo no puede revisar los fallos. Diseñar para escala implica presupuestos, colas, prioridades y una estrategia de degradación cuando el sistema está saturado.",
                        "Ninguna de estas decisiones es definitiva. Se revisan con datos de producción: latencia real, tasa de acierto por segmento, coste por tarea, incidentes. La arquitectura sana no es la que acierta a la primera, sino la que permite cambiar de opinión sin empezar de cero.",
                    ],
                },
            ],
            "brief": [
                "Construir da control; comprar acelera; componer suele ser el equilibrio práctico",
                "La cascada de modelos resuelve la tensión entre coste, latencia y precisión",
                "La autonomía se gradúa según el riesgo y la reversibilidad de cada acción",
                "La escalabilidad incluye límites de herramientas, coste y capacidad de revisión",
            ],
            "keys": [
                "Nombra la compensación que estás aceptando y el dato que la justifica.",
                "Diseña contratos que permitan cambiar de modelo o proveedor sin reescribir el producto.",
                "Mide latencia y coste de la tarea completa, no solo de una llamada.",
                "Reserva la máxima autonomía para acciones reversibles y de bajo riesgo.",
                "Revisa las decisiones con datos de producción; un diseño sin revisión se fosiliza.",
            ],
            "example": "Un asistente jurídico necesita precisión alta y no puede permitirse inventar cláusulas. El equipo elige un modelo grande para redactar, pero añade un paso de recuperación y un validador que exige citas. Para clasificar consultas simples usa un modelo pequeño. La cascada reduce el coste un 40 % sin bajar la precisión del borrador final, y la latencia se mantiene aceptable porque la clasificación ocurre en paralelo.",
            "caution": "Optimizar solo el coste por token puede aumentar el coste total. Un modelo barato que falla más genera reintentos, revisiones y clientes insatisfechos; mide siempre el coste por resultado aceptado.",
            "search": "decisiones compensaciones construir comprar componer velocidad precisión coste latencia autonomía control escalabilidad cascada modelos",
        },
    ],
    "quiz": {
        "id": "agentm2q",
        "title": "Cierre del módulo 02",
        "summary": [
            "El alcance convierte una idea vaga en un problema observable con actores, métricas y límites.",
            "La arquitectura separa interfaz, orquestación, habilidades, conocimiento, memoria y controles.",
            "Los patrones van de agente único a flujo por etapas y multiagente; empieza por el más simple.",
            "Cada decisión de diseño acepta una compensación entre velocidad, precisión, autonomía, coste y control.",
        ],
        "questions": [
            {
                "q": "¿Cuál es un objetivo bien formulado para un agente?",
                "options": [
                    "Mejorar la experiencia del cliente",
                    "Responder el 60 % de consultas de facturación sin escalar y con 90 % de precisión verificada",
                    "Usar el modelo más avanzado del mercado",
                    "Automatizar todo el departamento",
                ],
                "answer": 1,
                "why": "El objetivo incluye alcance, métrica y umbral; las otras opciones no permiten saber si el sistema funciona.",
            },
            {
                "q": "¿Qué componente implementa el bucle de decisión?",
                "options": [
                    "La interfaz",
                    "El orquestador",
                    "La memoria de largo plazo",
                    "El proveedor del modelo",
                ],
                "answer": 1,
                "why": "El orquestador recibe el objetivo, consulta el estado, elige habilidades y decide si el bucle continúa.",
            },
            {
                "q": "¿Cuándo conviene empezar con un flujo por etapas en lugar de un agente libre?",
                "options": [
                    "Cuando el proceso tiene pasos claros y partes reguladas que deben auditarse",
                    "Cuando el usuario quiere la máxima creatividad",
                    "Cuando no hay herramientas disponibles",
                    "Cuando el equipo quiere impresionar con una demo",
                ],
                "answer": 0,
                "why": "El flujo por etapas concentra la autonomía en lo ambiguo y deja el resto determinista, lo que facilita pruebas y auditoría.",
            },
            {
                "q": "¿Por qué el coste por token no basta para decidir?",
                "options": [
                    "Porque los tokens no se pueden medir",
                    "Porque un agente barato puede necesitar reintentos y revisión humana",
                    "Porque el precio lo fija el usuario",
                    "Porque solo importa la latencia",
                ],
                "answer": 1,
                "why": "El coste relevante es el de una tarea completada y aceptada, incluidos reintentos, herramientas y corrección de fallos.",
            },
        ],
        "exercises": [
            "Escribe el alcance de un agente para tu equipo en una frase con métrica, umbral y exclusión explícita.",
            "Dibuja las capas de ese sistema y asigna a cada una una responsabilidad y un modo de fallo.",
            "Elige una compensación —velocidad, precisión, coste o autonomía— y escribe qué dato necesitarías para revisarla en producción.",
        ],
        "search": "cierre módulo 02 alcance arquitectura capas orquestador habilidades multiagente compensaciones coste latencia autonomía",
    },
}
