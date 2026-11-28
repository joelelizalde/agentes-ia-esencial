MODULE = {
    "num": "05",
    "title": "Orquestación",
    "sub": "Planificar, enrutar y mantener el control cuando el camino no está escrito",
    "lessons": [
        {
            "id": "agentm5l1",
            "lnum": 1,
            "title": "Planificar y descomponer",
            "minutes": 12,
            "lead": "Orquestar es decidir qué pasa ahora, qué puede esperar y cuándo el plan ha dejado de servir. Un agente sin planificación reacciona al último estímulo; uno con planificación excesiva se aferra a un guion que la realidad ya invalidó. El equilibrio está en planes pequeños, verificables y revisables.",
            "diagram": ("flow", ["Objetivo", "Plan", "Paso", "Verificación", "Replan"]),
            "caption": "El plan no es una promesa: es una hipótesis que se actualiza después de cada paso.",
            "sections": [
                {
                    "h": "Descomponer sin perder el objetivo",
                    "p": [
                        "Descomponer es dividir un objetivo en pasos que se puedan ejecutar y verificar por separado. «Investiga el proveedor» es demasiado amplio; «consulta el registro mercantil», «busca noticias de los últimos dos años» y «resume riesgos con fuentes» son pasos manejables. Cada paso debe tener una salida observable y un criterio para saber si se completó.",
                        "La descomposición útil conserva la relación con el objetivo. Si los pasos se multiplican sin que ninguno acerque al resultado, el agente está haciendo actividad, no progreso. Una buena práctica es escribir para cada paso qué evidencia produce y cómo contribuye a la decisión final. Los pasos que no aportan evidencia son candidatos a eliminarse.",
                        "También hay que decidir el nivel de granularidad. Pasos muy grandes esconden fallos; pasos muy pequeños generan coste y latencia. El nivel adecuado suele ser el de una acción que un humano podría revisar y aprobar sin pedir más contexto.",
                    ],
                },
                {
                    "h": "Planificar antes o durante",
                    "p": [
                        "La planificación previa funciona cuando el entorno es estable y la información inicial es suficiente. La planificación durante la ejecución funciona cuando cada paso revela algo nuevo. Muchos agentes combinan ambas: hacen un plan inicial aproximado y lo ajustan después de cada observación. Esa combinación se conoce como plan-and-execute con replanificación.",
                        "El plan inicial no necesita ser perfecto; necesita ser útil. Un esquema de tres o cuatro pasos con dependencias claras suele bastar. Lo importante es que el agente sepa qué paso sigue, qué necesita para ejecutarlo y qué hará si falla. El detalle excesivo se vuelve obsoleto en cuanto llega el primer dato inesperado.",
                        "La replanificación debe tener un disparador. Un error, un resultado vacío, una contradicción entre fuentes o un cambio del usuario. Sin disparador, el agente sigue el plan original aunque la realidad lo haya invalidado. Con demasiados disparadores, cambia de estrategia en cada paso y nunca termina. El arte está en distinguir la señal del ruido.",
                    ],
                },
                {
                    "h": "Límites, prioridades y presupuesto",
                    "p": [
                        "Todo plan necesita un límite de pasos. No solo por coste: también por calidad. Un agente que puede iterar indefinidamente tiende a acumular intentos, repetir consultas y perder de vista el objetivo. El límite lo obliga a priorizar y a declarar cuándo no puede continuar.",
                        "Las prioridades ayudan a decidir qué hacer cuando el presupuesto se agota. ¿Es más importante completar todos los pasos o entregar un resultado parcial? ¿Se prefiere una respuesta rápida con menos fuentes o una respuesta lenta y exhaustiva? Esa jerarquía debe estar en el diseño, no improvisarse en el último paso.",
                        "El presupuesto incluye tiempo, tokens, llamadas y dinero. También incluye la paciencia del usuario. Un agente que tarda diez minutos en una tarea interactiva puede ser técnicamente correcto y funcionalmente inútil. Medir el coste por paso y por tarea permite ajustar el plan a la experiencia real.",
                    ],
                },
            ],
            "brief": [
                "Descomponer produce pasos verificables que acercan al objetivo",
                "El plan es una hipótesis; se replanifica cuando la evidencia lo contradice",
                "La granularidad adecuada es la de una acción revisable por una persona",
                "Límites y presupuesto obligan a priorizar y a declarar cuándo no se puede continuar",
            ],
            "keys": [
                "Cada paso debe producir evidencia y tener un criterio de éxito observable.",
                "Empieza con un plan aproximado y ajústalo con lo que aprendas.",
                "Define disparadores de replanificación, no replanifiques por reflejo.",
                "Fija un límite de pasos y un presupuesto desde el primer diseño.",
                "Decide de antemano qué es más importante: completar o entregar un parcial útil.",
            ],
            "example": "Un agente de investigación recibe «evalúa si este proveedor es viable». Su plan inicial: consultar registro, revisar noticias, comprobar referencias y resumir. Al consultar el registro descubre que la empresa se disolvió hace un año. Replanifica: en lugar de seguir buscando noticias, verifica la disolución y prepara un informe con la evidencia. El plan cambió porque la primera observación invalidó la premisa.",
            "caution": "Un plan detallado de veinte pasos antes de tener datos suele ser teatro de planificación. La realidad cambia en el paso dos; un plan que no puede actualizarse se convierte en una fuente de errores.",
            "search": "planificación descomposición objetivo pasos evidencia replanificación límite presupuesto prioridades granularidad plan and execute",
        },
        {
            "id": "agentm5l2",
            "lnum": 2,
            "title": "Enrutar y controlar el flujo",
            "minutes": 11,
            "lead": "Entre el prompt libre y el diagrama rígido hay un espacio enorme de control. Los grafos de estados, el enrutamiento por intención y los traspasos entre agentes permiten que el sistema sea flexible sin quedar a merced de cada ocurrencia del modelo.",
            "diagram": ("matrix", {"rows": ["Secuencial", "Paralelo", "Condicional", "Traspaso"], "cols": ["Uso", "Riesgo", "Control"], "mark": 0}),
            "caption": "Cada patrón de flujo resuelve un problema y crea uno nuevo. La columna de control indica qué debe quedar fuera del modelo.",
            "sections": [
                {
                    "h": "Grafos de estados y transiciones explícitas",
                    "p": [
                        "Un grafo de estados representa el flujo como nodos y transiciones. Cada nodo hace una cosa —clasificar, consultar, redactar, validar— y cada transición tiene una condición. Esa estructura hace visible el camino y permite probar cada arista. También limita la libertad del modelo: en lugar de decidir cualquier cosa, elige entre las transiciones permitidas desde el estado actual.",
                        "La ventaja principal es la depuración. Si un agente falla, se puede saber en qué nodo estaba y por qué tomó una transición. La segunda es la seguridad: las acciones peligrosas solo son alcanzables desde estados concretos y con permisos concretos. La tercera es la reanudación: el estado guardado permite continuar exactamente donde se quedó.",
                        "El coste es la rigidez. Un grafo mal diseñado obliga a añadir nodos para cada excepción y acaba pareciendo un diagrama de flujo interminable. La solución no es eliminar el grafo, sino dejar nodos de decisión con autonomía acotada y un nodo de escape para lo imprevisto.",
                    ],
                },
                {
                    "h": "Enrutamiento por intención y por riesgo",
                    "p": [
                        "Enrutar es elegir el camino antes de ejecutarlo. Un clasificador puede decidir si la petición es una pregunta factual, una solicitud de acción o una queja. Cada ruta usa herramientas, modelos y controles distintos. El enrutamiento reduce el catálogo visible para el agente y mejora la precisión de la selección.",
                        "También se puede enrutar por riesgo. Las acciones de lectura van por un camino rápido; las de escritura pasan por validación y confirmación; las irreversibles pasan por aprobación humana. Esa separación evita que un agente conversacional tenga acceso directo a operaciones críticas solo porque el prompt lo permite.",
                        "El enrutamiento debe tener una ruta de fallback. Si el clasificador no está seguro, no conviene forzar una categoría: es mejor enviar a un agente general, pedir aclaración o escalar. Una clasificación errónea al principio contamina todo el resto del flujo.",
                    ],
                },
                {
                    "h": "Paralelismo, traspasos y coordinación",
                    "p": [
                        "Cuando dos pasos son independientes, ejecutarlos en paralelo reduce la latencia. Consultar tres fuentes a la vez es más rápido que hacerlo en secuencia. Pero el paralelismo complica la agregación: hay que decidir qué hacer si una fuente falla, si los resultados se contradicen o si una tarda mucho más que las demás.",
                        "Los traspasos entre agentes permiten especialización. Un agente de triaje recibe la petición y la pasa a un especialista en facturación o en soporte técnico. El traspaso debe incluir el contexto necesario y una expectativa clara de qué debe devolver el especialista. Sin eso, el usuario repite la información y los agentes se pasan la pelota.",
                        "La coordinación necesita un responsable. En un sistema multiagente, alguien debe decidir cuándo se ha terminado, cómo se resuelven los desacuerdos y quién tiene la última palabra. Si todos pueden hablar y ninguno decide, el sistema produce conversación en lugar de resultado.",
                    ],
                },
            ],
            "brief": [
                "Los grafos de estados hacen visibles nodos, condiciones y acciones alcanzables",
                "El enrutamiento por intención o riesgo reduce opciones y aplica controles adecuados",
                "El paralelismo ahorra latencia pero exige reglas de agregación y fallo",
                "Los traspasos necesitan contexto y un responsable de la decisión final",
            ],
            "keys": [
                "Usa un grafo cuando necesites auditar el camino y limitar acciones por estado.",
                "Deja nodos de decisión acotados y una ruta de escape para lo imprevisto.",
                "Enruta por intención y por riesgo; no mezcles lectura y escritura en el mismo camino.",
                "Define qué hacer cuando una rama paralela falla o llega tarde.",
                "Todo traspaso debe llevar contexto y una expectativa de retorno.",
            ],
            "example": "Un agente de atención al cliente recibe tres tipos de mensajes: preguntas, cambios de pedido y reclamaciones. El equipo construye un grafo con tres rutas. Las preguntas usan búsqueda y responden; los cambios pasan por validación y confirmación; las reclamaciones se derivan a un especialista con el historial adjunto. La autonomía se concentra donde aporta valor y las acciones sensibles quedan detrás de controles.",
            "caution": "Un grafo con demasiadas transiciones se vuelve tan difícil de mantener como un prompt gigante. Si cada excepción añade una arista, probablemente falta un nodo de decisión con autonomía acotada.",
            "search": "enrutamiento routing grafo estados transiciones intención riesgo paralelo traspaso handoff coordinación fallback",
        },
        {
            "id": "agentm5l3",
            "lnum": 3,
            "title": "Robustez, coste y latencia",
            "minutes": 11,
            "lead": "Un agente que funciona cuando todo va bien es una demo. Un agente que sigue siendo útil cuando una API tarda, un modelo falla o el presupuesto se agota es un sistema. La robustez se diseña con reintentos, tiempos límite, idempotencia y una idea clara de cuándo detenerse.",
            "diagram": ("curve", {"x": "pasos", "y": "coste acumulado", "a": "sin límite", "b": "con presupuesto"}),
            "caption": "Sin presupuesto, el coste crece con cada intento; con un límite, el sistema puede detenerse y entregar lo que tenga.",
            "sections": [
                {
                    "h": "Reintentos, tiempos límite y circuitos",
                    "p": [
                        "No todos los fallos merecen un reintento. Un error de red puede resolverse con espera; un argumento inválido no. El agente debe clasificar el error antes de decidir. Los reintentos necesitan retroceso exponencial, un número máximo y una comprobación de estado para no duplicar efectos. Reintentar a ciegas es una forma de amplificar el fallo.",
                        "Los tiempos límite evitan que una llamada lenta bloquee todo el flujo. Deben aplicarse por herramienta y por tarea completa. Un timeout de treinta segundos en una API puede ser razonable; treinta segundos en un chat interactivo, no. La diferencia entre ambos debe estar en el diseño, no en la paciencia del usuario.",
                        "Los circuitos protegen al sistema cuando una dependencia falla de forma sostenida. Tras varios errores, el agente deja de intentar durante un tiempo y usa una alternativa o devuelve un resultado parcial. Eso evita martillear un servicio caído y permite que el resto del sistema siga funcionando.",
                    ],
                },
                {
                    "h": "Idempotencia y estado consistente",
                    "p": [
                        "La idempotencia es la propiedad que permite repetir una operación sin duplicar su efecto. Se implementa con claves únicas, comprobaciones de estado o escrituras condicionales. Es imprescindible en cualquier acción que mueva dinero, cree recursos o envíe mensajes. Sin ella, un reintento puede convertir un fallo temporal en un incidente real.",
                        "El estado también debe ser consistente entre pasos. Si el agente cree que un pedido está cancelado pero el sistema dice que sigue activo, la siguiente acción será incorrecta. Antes de actuar, conviene releer el estado relevante; después de actuar, confirmarlo. Esa doble comprobación cuesta poco y evita muchos errores en cadena.",
                        "La consistencia incluye el orden. Dos acciones pueden ser válidas por separado y destructivas en cierto orden. Reservar un vuelo y pagarlo no es lo mismo que pagarlo y descubrir que ya no hay plaza. El plan debe declarar dependencias y el sistema debe impedir ejecuciones fuera de orden.",
                    ],
                },
                {
                    "h": "Presupuesto, degradación y observabilidad",
                    "p": [
                        "Cada tarea necesita un presupuesto de pasos, tiempo y coste. Cuando se agota, el agente debe detenerse y reportar lo que logró, no seguir intentando. Esa disciplina protege la economía del producto y también la calidad: un agente que lleva veinte pasos suele estar perdido, no siendo exhaustivo.",
                        "La degradación permite entregar valor parcial. Si no se puede completar la tarea, se puede ofrecer un borrador, un resumen de lo encontrado o una lista de lo que falta. La degradación debe ser honesta: el usuario tiene que saber qué se completó y qué no. Un parcial presentado como completo es peor que un fallo claro.",
                        "La observabilidad es la base de todo lo anterior. Sin trazas de duración, errores, coste y decisiones, no se puede saber si un reintento ayudó, si un timeout fue razonable o si el presupuesto se agotó por un bucle. Medir el sistema es lo que permite mejorarlo sin adivinar.",
                    ],
                },
            ],
            "brief": [
                "Reintentar solo fallos transitorios, con espera, límite y comprobación de estado",
                "Tiempos límite y circuitos evitan que una dependencia lenta bloquee todo",
                "La idempotencia y la relectura de estado protegen acciones con efectos",
                "Presupuesto y degradación honesta permiten detenerse sin perder el valor parcial",
            ],
            "keys": [
                "Clasifica el error antes de reintentar; no todos los fallos son transitorios.",
                "Aplica timeouts por herramienta y por tarea, no uno global.",
                "Usa claves de idempotencia en toda acción que mueva dinero o cree recursos.",
                "Relee el estado antes de actuar y confírmalo después.",
                "Cuando se agote el presupuesto, detente y reporta lo logrado.",
            ],
            "example": "Un agente de reservas intenta pagar un hotel y recibe un timeout. Reintenta y el usuario acaba con dos reservas. El equipo añade una clave de idempotencia por intento, una consulta de estado antes de reintentar y un límite de dos intentos. El siguiente timeout se resuelve consultando si la reserva existe, sin volver a pagar.",
            "caution": "Un timeout no significa que la operación no ocurrió. Puede haber llegado al servidor y haberse ejecutado. Antes de reintentar, comprueba el estado; la ausencia de respuesta no es prueba de ausencia de efecto.",
            "search": "robustez reintentos timeout circuitos idempotencia estado consistencia presupuesto degradación observabilidad coste latencia",
        },
    ],
    "quiz": {
        "id": "agentm5q",
        "title": "Cierre del módulo 05",
        "summary": [
            "Planificar es descomponer en pasos verificables y revisar el plan cuando la evidencia lo contradice.",
            "Los grafos de estados y el enrutamiento hacen explícitos caminos, condiciones y controles.",
            "El paralelismo y los traspasos ahorran tiempo, pero exigen reglas de agregación y responsabilidad.",
            "La robustez combina reintentos selectivos, idempotencia, presupuesto y degradación honesta.",
        ],
        "questions": [
            {
                "q": "¿Cuándo debe replanificar un agente?",
                "options": [
                    "En cada paso, para demostrar flexibilidad",
                    "Cuando un error, un resultado vacío o una contradicción invalidan el plan",
                    "Solo cuando el usuario lo pide",
                    "Nunca: el plan inicial es sagrado",
                ],
                "answer": 1,
                "why": "La replanificación se dispara con evidencia nueva que invalida la hipótesis, no por reflejo ni por rigidez.",
            },
            {
                "q": "¿Qué ventaja principal ofrece un grafo de estados?",
                "options": [
                    "Más creatividad en las respuestas",
                    "Caminos y acciones alcanzables explícitos, lo que facilita auditar y limitar",
                    "Eliminar la necesidad de herramientas",
                    "Reducir el número de modelos",
                ],
                "answer": 1,
                "why": "El grafo hace visible qué nodos existen, qué condiciones permiten avanzar y qué acciones son alcanzables desde cada estado.",
            },
            {
                "q": "¿Qué debe hacer el agente tras un timeout en una operación con efectos?",
                "options": [
                    "Reintentar inmediatamente",
                    "Comprobar el estado real antes de decidir si reintenta",
                    "Ignorar el fallo y continuar",
                    "Culpar a la herramienta",
                ],
                "answer": 1,
                "why": "El timeout no garantiza que la operación no se ejecutara; hay que verificar el estado para evitar duplicados.",
            },
            {
                "q": "¿Qué es una degradación honesta?",
                "options": [
                    "Entregar un resultado parcial explicando qué falta",
                    "Ocultar el fallo para que el usuario no se preocupe",
                    "Reintentar hasta que el presupuesto se agote",
                    "Responder con una plantilla genérica",
                ],
                "answer": 0,
                "why": "La degradación mantiene el valor parcial y declara explícitamente qué se completó y qué no.",
            },
        ],
        "exercises": [
            "Escribe el plan de un agente para una tarea de tres pasos e identifica qué observación te haría replanificar.",
            "Dibuja un grafo con dos rutas —lectura y escritura— y marca dónde van los permisos y las confirmaciones.",
            "Define el presupuesto de una tarea y el mensaje que daría el agente al agotarlo.",
        ],
        "search": "cierre módulo 05 planificación descomposición grafos enrutamiento paralelo traspasos reintentos idempotencia presupuesto degradación",
    },
}
