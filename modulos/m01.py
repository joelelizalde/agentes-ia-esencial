MODULE = {
    "num": "01",
    "title": "Qué es un agente",
    "sub": "Autonomía, bucle de decisión y el momento en que un agente es la herramienta correcta",
    "lessons": [
        {
            "id": "agentm1l1",
            "lnum": 1,
            "title": "Del programa al agente",
            "minutes": 11,
            "lead": "Un programa ejecuta instrucciones; un agente interpreta un objetivo y decide cómo alcanzarlo. Esa diferencia parece pequeña hasta que el entorno cambia, la tarea tiene varios pasos o el usuario no sabe exactamente qué pedir. Entonces la autonomía se convierte en la característica central y, también, en la principal fuente de riesgo.",
            "diagram": ("flow", ["Objetivo", "Contexto", "Decisión", "Acción", "Resultado"]),
            "caption": "El agente no recibe solo datos: recibe una meta y construye el camino. Cada flecha es una oportunidad de acertar o de desviarse.",
            "sections": [
                {
                    "h": "Qué cambia cuando hay autonomía",
                    "p": [
                        "En un programa tradicional, el orden de las operaciones está escrito de antemano. Si el usuario introduce un dato, el programa sabe qué hacer con él porque alguien previó ese caso. El agente funciona de otra manera: recibe un objetivo, observa la situación y elige el siguiente paso entre varias opciones posibles. Esa elección puede repetirse muchas veces, con información que cambia entre una iteración y la siguiente.",
                        "La autonomía no es un interruptor. Hay agentes que solo sugieren una respuesta y agentes que ejecutan acciones durante horas. Entre ambos existe un espectro: proponer, pedir confirmación, actuar con límites, actuar y reportar. Cuanto más arriba se sube en ese espectro, más valor se puede entregar y más grave es el coste de un error. Diseñar un agente empieza por decidir en qué punto del espectro debe vivir cada tarea.",
                        "También cambia la relación con el tiempo. Un programa responde a una petición y termina; un agente puede quedar a la espera de un correo, una aprobación o un resultado externo. Esa continuidad exige estado, memoria y una forma de retomar el trabajo sin perder el hilo. El agente deja de ser una función y se convierte en un proceso con historia.",
                    ],
                },
                {
                    "h": "La diferencia con el machine learning clásico",
                    "p": [
                        "Un modelo de machine learning aprende una función: dada una entrada, produce una predicción. Puede ser excelente estimando la probabilidad de abandono de un cliente o la etiqueta de una imagen, pero no decide qué hacer después con esa estimación. El agente usa modelos, a menudo de lenguaje, como una pieza dentro de un sistema que interpreta, planifica y actúa.",
                        "Esa diferencia tiene consecuencias prácticas. Evaluar un clasificador consiste en comparar predicciones con etiquetas; evaluar un agente exige mirar la trayectoria completa: qué información consultó, qué herramientas eligió, en qué orden y con qué consecuencias. Dos agentes pueden llegar al mismo resultado y uno haberlo hecho con tres pasos razonables mientras el otro encadena veinte llamadas caras y frágiles.",
                        "El machine learning tiende a operar sobre problemas acotados y repetibles. El agente brilla cuando la entrada es texto libre, el camino no está definido y hace falta combinar información de varias fuentes. No sustituye al modelo predictivo: lo envuelve y lo pone a trabajar dentro de un flujo con objetivos, herramientas y controles.",
                    ],
                },
                {
                    "h": "La diferencia con la automatización",
                    "p": [
                        "La automatización clásica también ejecuta pasos sin intervención humana, pero los pasos están fijados. Un flujo de trabajo que crea una factura cuando llega un pedido es automatización: fiable, barata y fácil de auditar. Un agente añade la capacidad de decidir qué pasos hacen falta y en qué orden, lo que resulta útil cuando la variedad de casos desborda cualquier diagrama predefinido.",
                        "El precio de esa flexibilidad es la imprevisibilidad. Una automatización falla de forma conocida; un agente puede fallar de formas nuevas porque combinó herramientas de una manera que nadie probó. Por eso muchos sistemas maduros mezclan ambos enfoques: usan automatización para lo determinista y reservan la autonomía para los tramos ambiguos, donde una regla fija sería demasiado rígida.",
                        "La pregunta correcta no es «¿puedo hacer esto con un agente?», sino «¿qué parte de este proceso necesita juicio y qué parte solo necesita ejecución?». Separar ambas cosas reduce el coste, facilita las pruebas y deja la autonomía donde realmente aporta valor.",
                    ],
                },
            ],
            "brief": [
                "Un agente recibe un objetivo y decide pasos, no solo ejecuta instrucciones",
                "La autonomía es un espectro: sugerir, confirmar, actuar con límites o actuar y reportar",
                "El machine learning predice; el agente interpreta, planifica y actúa con herramientas",
                "La automatización fija es más fiable; la autonomía se reserva para lo ambiguo",
            ],
            "keys": [
                "Define en qué punto del espectro de autonomía debe operar cada tarea.",
                "No confundas un modelo que predice con un sistema que decide y ejecuta.",
                "Usa automatización para lo determinista y agentes para lo que exige juicio.",
                "Piensa en el agente como un proceso con estado, no como una función sin memoria.",
                "Cada grado de autonomía que añades debe venir con un control proporcionado.",
            ],
            "example": "Una aseguradora recibe reclamaciones por correo. La primera versión del sistema usa reglas: extrae el número de póliza y crea un expediente. Funciona hasta que llegan mensajes con fotos, varios siniestros en un mismo correo o documentación incompleta. El equipo añade un agente que interpreta el mensaje, decide qué documentos faltan y redacta una respuesta, pero mantiene la creación del expediente como automatización fija. La autonomía se concentra en la parte ambigua.",
            "caution": "Llamar «agente» a un flujo fijo con un paso de LLM genera expectativas falsas. Si el camino no cambia nunca, probablemente tienes una automatización con un modelo dentro, y conviene diseñarla y probarla como tal.",
            "search": "agente autonomía programa machine learning automatización objetivo decisión acción estado espectro confirmación",
        },
        {
            "id": "agentm1l2",
            "lnum": 2,
            "title": "El bucle del agente",
            "minutes": 11,
            "lead": "Casi todos los agentes, desde un asistente de correo hasta un sistema que investiga durante horas, comparten un mismo esqueleto: observar, decidir, actuar y comprobar. La calidad del sistema depende menos de la sofisticación del modelo que de cómo se implementa cada una de esas cuatro fases y de qué ocurre cuando una falla.",
            "diagram": ("loop", ["Observar", "Planificar", "Actuar", "Comprobar"]),
            "caption": "El bucle no termina cuando el modelo deja de escribir: termina cuando el objetivo se cumple, se agota el presupuesto o una persona decide detenerlo.",
            "sections": [
                {
                    "h": "Observar y construir contexto",
                    "p": [
                        "El agente solo puede decidir con la información que tiene delante. Observar significa reunir la petición del usuario, el estado de la tarea, los resultados de pasos anteriores y los datos externos relevantes. Esa mezcla es el contexto, y su calidad determina la calidad de la decisión. Un agente brillante con contexto pobre tomará decisiones plausibles pero equivocadas.",
                        "Construir contexto no es volcar todo lo disponible. La ventana del modelo es finita y la información irrelevante compite con la útil. Un buen agente selecciona, resume y ordena: qué instrucciones son prioritarias, qué resultados de herramientas merecen conservarse y qué parte del historial puede comprimirse sin perder significado. También marca la procedencia de cada dato para poder citarlo después.",
                        "La observación incluye el entorno, no solo el texto. Si el agente opera sobre un CRM, necesita saber qué registro está abierto; si trabaja con archivos, qué versión es la vigente; si espera una aprobación, quién la otorgó. Ignorar el estado externo produce acciones correctas en el papel pero desastrosas en la práctica, como enviar un correo a la persona equivocada porque el contexto decía «el último contacto».",
                    ],
                },
                {
                    "h": "Decidir y planificar",
                    "p": [
                        "Decidir es elegir el siguiente paso. A veces basta con seleccionar una herramienta; otras veces hace falta un plan de varios movimientos. Los agentes modernos combinan ambas cosas: construyen un plan aproximado y lo ajustan después de cada acción. Esa mezcla de planificación y reacción es lo que les permite operar en entornos donde la información llega por etapas.",
                        "La decisión tiene tres ingredientes: el objetivo, las opciones disponibles y los criterios de parada. Sin un objetivo observable, el agente no sabe cuándo ha terminado. Sin un catálogo claro de opciones, inventa herramientas o usa la que tiene más a mano. Sin criterios de parada, puede repetir pasos indefinidamente o detenerse demasiado pronto. Escribir esos tres elementos es más útil que añadir páginas de instrucciones.",
                        "El razonamiento del modelo no es una garantía de corrección. Puede justificar una acción equivocada con una explicación impecable. Por eso la decisión debe contrastarse con reglas externas: ¿la herramienta existe?, ¿los argumentos son válidos?, ¿la acción está permitida para este usuario? El agente propone; el sistema verifica. Esa separación entre propuesta y permiso es una de las defensas más eficaces.",
                    ],
                },
                {
                    "h": "Actuar, comprobar y volver a empezar",
                    "p": [
                        "Actuar es donde el agente deja de ser texto y produce efectos. Una acción puede ser una consulta sin consecuencias o una escritura irreversible. La diferencia importa: leer un pedido es barato y reversible; cancelarlo, no. El diseño debe clasificar las acciones por riesgo y aplicar controles distintos a cada clase, desde ejecución directa hasta confirmación explícita o prohibición.",
                        "Después de actuar hay que comprobar. La comprobación puede ser automática —validar que la API devolvió 200, que el importe coincide, que el archivo existe— o semántica —verificar que la respuesta satisface la petición—. Sin esta fase, el agente encadena acciones sobre suposiciones y propaga un error inicial hasta el final. Un bucle que no comprueba no es autónomo: es imprudente.",
                        "El ciclo se repite hasta que se cumple una condición de salida. Esas condiciones deben ser explícitas: objetivo alcanzado, presupuesto agotado, error irrecuperable, aprobación pendiente o intervención humana. Un agente sin condiciones de salida claras no es más inteligente: es más difícil de detener, de auditar y de costear.",
                    ],
                },
            ],
            "brief": [
                "Observar es seleccionar y ordenar contexto, no volcar todo lo disponible",
                "Decidir exige objetivo observable, opciones claras y criterios de parada",
                "La propuesta del modelo se separa del permiso que concede el sistema",
                "Actuar incluye comprobar el efecto y decidir si el bucle continúa",
            ],
            "keys": [
                "Diseña el contexto como una selección editorial, no como un vertedero de datos.",
                "Define el objetivo en términos observables y el criterio de parada antes de escribir el prompt.",
                "Clasifica las acciones por riesgo y aplica controles proporcionales.",
                "Comprueba el efecto de cada acción; no asumas que la llamada salió bien.",
                "Todo bucle necesita un límite de pasos, tiempo o coste.",
            ],
            "example": "Un agente de soporte recibe un ticket, consulta el historial del cliente, busca la política de devoluciones y redacta una respuesta. En la primera versión, el bucle termina cuando el modelo deja de generar texto. Un cliente recibe una promesa de reembolso que la política no permite. El equipo añade una comprobación: antes de enviar, el agente debe citar la cláusula exacta y un validador verifica que la cita existe. El bucle ahora termina con evidencia, no con una impresión.",
            "caution": "Más iteraciones no significan mejor resultado. Un agente que repite la misma consulta con palabras distintas está gastando presupuesto sin aprender nada; detecta la repetición y cambia de estrategia o detente.",
            "search": "bucle agente observar contexto planificar decidir actuar comprobar criterio parada riesgo acción presupuesto",
        },
        {
            "id": "agentm1l3",
            "lnum": 3,
            "title": "Cuándo merece la pena un agente",
            "minutes": 11,
            "lead": "La autonomía es cara: consume tokens, introduce latencia, complica las pruebas y crea riesgos nuevos. Se justifica cuando el problema es abierto, la información está en texto no estructurado y el camino no puede fijarse de antemano. Fuera de esas condiciones, una regla, un clasificador o una persona suelen ser mejores opciones.",
            "diagram": ("matrix", {"rows": ["Abierta", "Repetitiva", "Alto riesgo", "Bajo riesgo"], "cols": ["Agente", "Regla", "Humano"], "mark": 0}),
            "caption": "No hay una columna ganadora. La tarea abierta y de bajo riesgo favorece al agente; la repetitiva favorece a la regla; la de alto riesgo exige supervisión humana.",
            "sections": [
                {
                    "h": "Las señales a favor",
                    "p": [
                        "La primera señal es la variedad de entradas. Si los usuarios escriben en lenguaje natural, adjuntan documentos distintos o piden cosas que no encajan en un formulario, un agente puede interpretar esa diversidad mejor que una lista de casos. La segunda es la necesidad de combinar fuentes: consultar un CRM, leer un contrato y revisar un correo son pasos que un agente puede encadenar sin que alguien programe cada combinación.",
                        "La tercera señal es la ambigüedad del camino. Cuando el orden de los pasos depende de lo que se descubre, un flujo fijo se vuelve enorme y frágil. El agente puede decidir sobre la marcha qué hacer después. La cuarta es la tolerancia al error: si un fallo se detecta y se corrige sin daño grave, la autonomía tiene espacio para equivocarse y aprender.",
                        "También ayuda que el resultado sea fácil de verificar. Un agente que redacta un borrador para revisión humana es mucho más seguro que uno que envía el correo definitivo. Cuanto más barata sea la comprobación y más reversible la acción, más sentido tiene delegar en un agente.",
                    ],
                },
                {
                    "h": "Las señales en contra",
                    "p": [
                        "Si la tarea es estable y repetitiva, una regla es más rápida, barata y predecible. Si el problema es una predicción acotada —riesgo, categoría, prioridad—, un modelo supervisado suele bastar. Si el coste de un error es irreparable —una transferencia, un diagnóstico, un despido—, la autonomía debe reducirse o eliminarse. Y si no hay forma de saber si el resultado es correcto, el agente no puede mejorar ni demostrar que funciona.",
                        "La falta de datos también es una señal de alarma. Un agente sin acceso a las fuentes relevantes inventará o responderá de forma genérica. La falta de herramientas es otra: si no puede consultar el pedido ni modificar el estado, su autonomía es decorativa. Y la falta de volumen puede hacer que el coste de construir y mantener el sistema supere el ahorro.",
                        "Por último, hay tareas que la organización no está preparada para delegar. Un agente que decide sobre personas, contratos o sanciones necesita políticas, auditoría y responsabilidad claras. Si esas piezas no existen, el problema no es técnico y ningún modelo lo resuelve.",
                    ],
                },
                {
                    "h": "El coste total de la autonomía",
                    "p": [
                        "El coste de un agente no es solo el precio por token. Incluye la latencia que añaden las llamadas, el coste de las herramientas, el tiempo de ingeniería para definir herramientas y controles, la infraestructura de trazas y el esfuerzo de revisar fallos. También incluye el coste de oportunidad: cada hora dedicada a un agente que no era necesario es una hora que no se dedica a un problema real.",
                        "A ese coste hay que sumarle el riesgo residual. Un agente que acierta el 95 % de las veces sigue fallando una de cada veinte. Si esos fallos recaen sobre clientes, la cuenta no se cierra con el ahorro de tokens. La decisión debe comparar el coste del agente con el coste actual del proceso, incluidos los errores humanos que sustituye y los nuevos errores que introduce.",
                        "La conclusión práctica es empezar pequeño y medir. Elige una tarea acotada, con verificación barata y consecuencias reversibles. Si el agente demuestra valor ahí, amplía el alcance. Si no, habrás aprendido algo útil con un riesgo controlado. La autonomía se gana con evidencia, no se concede por entusiasmo.",
                    ],
                },
            ],
            "brief": [
                "El agente encaja en entradas diversas, fuentes múltiples y caminos ambiguos",
                "La tolerancia al error y la verificación barata hacen viable la autonomía",
                "Reglas, clasificadores o personas ganan cuando la tarea es fija o el riesgo alto",
                "El coste incluye tokens, latencia, ingeniería, supervisión y errores residuales",
            ],
            "keys": [
                "Elige el agente por la forma del problema, no por la moda tecnológica.",
                "Si el camino no cambia nunca, una regla suele ser mejor.",
                "Prefiere tareas con verificación barata y acciones reversibles.",
                "Calcula el coste total, incluidos los fallos que el agente introduce.",
                "Empieza con un alcance pequeño y amplía solo con evidencia.",
            ],
            "example": "Un equipo de operaciones quiere un agente para gestionar incidencias. Al analizar el proceso descubre que el 80 % de los casos sigue un flujo idéntico: crear ticket, asignar cola y notificar. Solo el 20 % requiere interpretar descripciones ambiguas y decidir a quién escalar. Construyen automatización para el 80 % y un agente para el 20 %. El resultado es más barato, más rápido y más fácil de auditar que un agente único para todo.",
            "caution": "Un agente que funciona en una demo con veinte casos no demuestra que el problema necesite un agente. Antes de construir, cuenta cuántos casos siguen un camino fijo y cuántos realmente exigen juicio.",
            "search": "cuándo usar agente señales variedad fuentes ambigüedad tolerancia error verificación coste total riesgo regla clasificador humano alcance",
        },
    ],
    "quiz": {
        "id": "agentm1q",
        "title": "Cierre del módulo 01",
        "summary": [
            "Un agente interpreta un objetivo y decide pasos; un programa ejecuta instrucciones y un modelo predice.",
            "La autonomía es un espectro y cada nivel exige controles proporcionales al riesgo.",
            "El bucle observar-decidir-actuar-comprobar necesita contexto seleccionado, criterios de parada y verificación.",
            "Un agente se justifica por la forma del problema: variedad, ambigüedad, fuentes múltiples y errores tolerables.",
        ],
        "questions": [
            {
                "q": "¿Qué distingue a un agente de un modelo de machine learning clásico?",
                "options": [
                    "Que siempre usa un modelo más grande",
                    "Que interpreta un objetivo, decide pasos y actúa con herramientas",
                    "Que no necesita datos para funcionar",
                    "Que nunca se equivoca",
                ],
                "answer": 1,
                "why": "El modelo predice una salida; el agente envuelve modelos y decide una secuencia de acciones para cumplir un objetivo.",
            },
            {
                "q": "¿Cuál de estas condiciones hace menos recomendable usar un agente?",
                "options": [
                    "Entradas en lenguaje natural muy variadas",
                    "Necesidad de combinar varias fuentes de datos",
                    "Tarea fija, repetitiva y con un camino siempre idéntico",
                    "Errores fáciles de detectar y revertir",
                ],
                "answer": 2,
                "why": "Si el camino no cambia, una regla o automatización es más barata, rápida y predecible que un agente.",
            },
            {
                "q": "¿Para qué sirve separar la propuesta del modelo del permiso del sistema?",
                "options": [
                    "Para que el modelo responda más rápido",
                    "Para validar que la acción existe, es válida y está autorizada antes de ejecutarla",
                    "Para eliminar la necesidad de probar el agente",
                    "Para que el agente pueda actuar sin límites",
                ],
                "answer": 1,
                "why": "El modelo propone una acción; el sistema comprueba argumentos, permisos y riesgo. Esa separación evita que una alucinación se convierta en un efecto real.",
            },
            {
                "q": "¿Qué debe incluir siempre el bucle de un agente?",
                "options": [
                    "Una condición de salida por objetivo, presupuesto o error",
                    "Al menos diez iteraciones",
                    "Un modelo distinto en cada paso",
                    "Una respuesta en menos de un segundo",
                ],
                "answer": 0,
                "why": "Sin condiciones de salida explícitas el agente puede repetir pasos, gastar sin control o no detenerse ante un fallo.",
            },
        ],
        "exercises": [
            "Elige un proceso de tu trabajo y marca qué partes son fijas y qué partes exigen juicio. ¿Dónde colocarías un agente y dónde una regla?",
            "Dibuja el bucle observar-decidir-actuar-comprobar de un agente para una tarea concreta e identifica una condición de parada para cada fase.",
            "Escribe tres señales a favor y tres en contra de usar un agente en ese proceso, y una decisión que tomarías con esa evidencia.",
        ],
        "search": "cierre módulo 01 agente autonomía machine learning automatización bucle observar decidir actuar comprobar coste riesgo cuándo usar",
    },
}
