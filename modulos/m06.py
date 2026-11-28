MODULE = {
    "num": "06",
    "title": "Conocimiento y memoria",
    "sub": "Contexto útil, recuerdos selectivos y respuestas que se pueden verificar",
    "lessons": [
        {
            "id": "agentm6l1",
            "lnum": 1,
            "title": "Contexto y recuperación",
            "minutes": 11,
            "lead": "Un agente no sabe lo que no tiene delante. La recuperación aumenta su conocimiento con datos externos, pero también introduce ruido, citas falsas y fragmentos desactualizados. Diseñar el contexto es decidir qué merece entrar en la ventana y cómo demostrar que la respuesta se apoya en ello.",
            "diagram": ("flow", ["Pregunta", "Recuperación", "Contexto", "Respuesta", "Cita"]),
            "caption": "La recuperación no termina al encontrar un fragmento: termina cuando el agente puede usarlo y citarlo correctamente.",
            "sections": [
                {
                    "h": "Qué recuperar y cómo dividirlo",
                    "p": [
                        "La calidad de la recuperación empieza en la calidad de los documentos. Un PDF escaneado sin texto, una tabla partida o una política obsoleta producen respuestas malas aunque el modelo sea excelente. Antes de indexar conviene limpiar, normalizar y marcar la fecha y la fuente de cada documento.",
                        "El chunking divide el contenido en fragmentos manejables. Fragmentos demasiado pequeños pierden contexto; demasiado grandes diluyen la señal y consumen ventana. Un buen corte respeta la estructura: secciones, párrafos, tablas y encabezados. También conserva metadatos para poder filtrar por producto, versión o país.",
                        "No todo el conocimiento debe estar en un índice vectorial. Las reglas exactas, los importes y los estados se consultan mejor con una base de datos o una API. La recuperación semántica sirve para texto; los datos estructurados necesitan consultas estructuradas. Mezclar ambos sin criterio produce respuestas que suenan bien y cifras equivocadas.",
                    ],
                },
                {
                    "h": "Construir el contexto de la llamada",
                    "p": [
                        "El contexto de una llamada incluye instrucciones, pregunta, fragmentos recuperados, resultados de herramientas e historial relevante. Todo compite por espacio. La selección debe priorizar lo que responde a la pregunta actual y descartar lo que solo añade color. Un contexto largo no es más informativo; a menudo es más confuso.",
                        "El orden importa. Las instrucciones críticas deben estar claras y no quedar enterradas entre documentos. Los fragmentos deben presentarse con su fuente y, si es posible, con su fecha. Cuando dos fuentes se contradicen, el agente debe poder verlo y decidir, no recibir una mezcla indistinguible.",
                        "La ventana de contexto es un recurso, no un objetivo. Llenarla al máximo aumenta el coste y la latencia, y puede degradar la atención del modelo. Es mejor recuperar menos y mejor, y dejar espacio para la respuesta. La recuperación debe optimizar relevancia, no volumen.",
                    ],
                },
                {
                    "h": "Citas y fundamentación",
                    "p": [
                        "Una cita convierte una afirmación en algo verificable. No basta con decir «según la política»; hay que indicar qué documento, qué sección y, si es posible, qué fragmento. La cita permite al usuario comprobar y al equipo depurar. También disuade al modelo de inventar, porque la afirmación debe apoyarse en algo concreto.",
                        "La fundamentación tiene límites. Un agente puede citar un fragmento que no respalda su afirmación, o combinar dos fuentes hasta distorsionarlas. Por eso la comprobación no puede ser solo textual: hace falta evaluar si la cita implica la conclusión. En dominios regulados, esa verificación debe ser parte del flujo, no una revisión opcional.",
                        "Cuando no hay evidencia suficiente, la respuesta correcta es decirlo. «No encuentro esa información en los documentos disponibles» es más útil que una invención elegante. El agente debe tener permiso explícito para no responder y una ruta para escalar o pedir más contexto.",
                    ],
                },
            ],
            "brief": [
                "La calidad de la recuperación empieza en documentos limpios, fechados y estructurados",
                "El chunking debe respetar la estructura y conservar metadatos para filtrar",
                "Texto y datos estructurados requieren estrategias de consulta distintas",
                "Citar es verificar; si no hay evidencia, el agente debe decirlo",
            ],
            "keys": [
                "Limpia y fecha los documentos antes de indexarlos.",
                "Corta por estructura, no por longitud arbitraria.",
                "Usa búsqueda semántica para texto y consultas exactas para datos.",
                "Incluye fuente y fecha en el contexto de cada fragmento.",
                "Permite explícitamente la respuesta «no lo sé».",
            ],
            "example": "Un agente de soporte responde sobre garantías. Recupera un fragmento de la política de 2023 que dice «dos años» y otro de 2025 que dice «un año». Sin metadatos, mezcla ambas y responde «entre uno y dos años». Con fecha y versión en el contexto, el agente elige la política vigente y cita la sección exacta.",
            "caution": "Un índice vectorial no entiende de vigencias. Si no filtras por fecha, producto o país, recuperará el fragmento más parecido aunque esté obsoleto o pertenezca a otro mercado.",
            "search": "contexto recuperación RAG chunking embeddings documentos metadatos citas fundamentación ventana evidencia",
        },
        {
            "id": "agentm6l2",
            "lnum": 2,
            "title": "Memoria de trabajo y de largo plazo",
            "minutes": 11,
            "lead": "La memoria permite que un agente deje de empezar de cero en cada turno. Pero recordar tiene un coste: ocupa contexto, puede quedar obsoleto y plantea problemas de privacidad. La memoria útil es selectiva, visible y gobernable; la memoria total es un pasivo.",
            "diagram": ("stack", ["Sesión actual", "Estado de tarea", "Preferencias", "Archivo histórico"]),
            "caption": "Cada nivel de memoria tiene una vida distinta. Confundirlos hace que una preferencia temporal se trate como un hecho permanente.",
            "sections": [
                {
                    "h": "Memoria de trabajo",
                    "p": [
                        "La memoria de trabajo sostiene la tarea actual: qué se ha intentado, qué se ha descubierto, qué queda pendiente. Es temporal y debe ser precisa. Si el agente olvida un paso, repite acciones; si arrastra un error, lo propaga. Un estado estructurado —no solo el historial de mensajes— es la forma más fiable de mantenerla.",
                        "El historial de conversación es una memoria cómoda pero frágil. Crece sin control, contiene ruido y se trunca cuando llega al límite. Resumir ayuda, pero un resumen puede perder el dato exacto que hacía falta. Lo mejor es combinar un estado explícito con un resumen de lo conversado y acceso a los detalles cuando se necesiten.",
                        "La memoria de trabajo también debe saber qué ya se hizo. Registrar acciones ejecutadas evita duplicados y permite reanudar. Ese registro es la base de la idempotencia conversacional: el agente no vuelve a enviar un correo porque no recuerda haberlo enviado.",
                    ],
                },
                {
                    "h": "Memoria de largo plazo",
                    "p": [
                        "La memoria de largo plazo conserva información entre sesiones: preferencias, historial de decisiones, hechos estables sobre el usuario o la cuenta. Debe ser pequeña, estructurada y con fecha. No es un archivo de todo lo dicho; es un conjunto de datos que mejora decisiones futuras.",
                        "Hay que distinguir entre hechos y suposiciones. «El usuario pidió informes en PDF» es un hecho si lo dijo; «prefiere informes en PDF» es una inferencia. Guardar inferencias como hechos produce un agente que insiste en un formato que el usuario ya no quiere. Cada entrada debería tener origen, fecha y nivel de confianza.",
                        "La memoria también necesita caducidad. Una preferencia de hace dos años puede seguir siendo válida o no. Una dirección antigua es un riesgo. Revisar, actualizar y eliminar forman parte del ciclo de vida. Sin mantenimiento, la memoria se convierte en una fuente de errores invisibles.",
                    ],
                },
                {
                    "h": "Privacidad, olvido y control",
                    "p": [
                        "No todo lo que el agente ve debe recordarse. Datos sensibles, conversaciones ajenas y detalles irrelevantes no pertenecen a la memoria persistente. La minimización —guardar solo lo necesario— reduce el riesgo y mejora la calidad. También facilita cumplir con solicitudes de acceso, corrección y borrado.",
                        "El usuario debe poder ver y borrar lo que el agente recuerda. Una pantalla de memoria, una opción de «olvidar esto» y una política clara de retención convierten la memoria en una función del producto, no en una caja negra. La transparencia aquí no es un extra: es una condición para confiar.",
                        "El olvido también es una técnica. Eliminar información obsoleta o contradictoria mejora las respuestas. Un agente que recuerda dos versiones de la misma preferencia puede oscilar entre ambas. La memoria sana tiene más de poda que de acumulación.",
                    ],
                },
            ],
            "brief": [
                "La memoria de trabajo sostiene la tarea y debe ser un estado explícito, no solo historial",
                "La memoria de largo plazo guarda hechos estables con origen, fecha y confianza",
                "Las inferencias no son hechos; tratarlas como tales produce insistencia y errores",
                "Privacidad, caducidad y borrado son parte del diseño de la memoria",
            ],
            "keys": [
                "Mantén un estado estructurado de la tarea, además del historial.",
                "Guarda en largo plazo solo lo necesario, con origen y fecha.",
                "Distingue hechos declarados de inferencias.",
                "Define caducidad y revisión para cada tipo de recuerdo.",
                "Ofrece al usuario visibilidad y control sobre lo que se recuerda.",
            ],
            "example": "Un asistente de compras recuerda que el usuario prefiere entregas los viernes. En diciembre, el usuario pide una entrega urgente para un martes. El agente, en lugar de aplicar la preferencia a ciegas, la menciona y pregunta si quiere mantenerla para esta compra. La memoria ayuda, pero no secuestra la decisión.",
            "caution": "Guardar todo el historial «por si acaso» aumenta el coste, filtra datos personales y hace que el agente mezcle contextos. La memoria sin política es un riesgo de privacidad y de calidad.",
            "search": "memoria trabajo largo plazo estado historial preferencias hechos inferencias caducidad privacidad olvido retención",
        },
        {
            "id": "agentm6l3",
            "lnum": 3,
            "title": "Conocimiento fiable",
            "minutes": 11,
            "lead": "El conocimiento de un agente envejece. Las políticas cambian, los precios se actualizan, los documentos se contradicen y los permisos varían por usuario. Mantenerlo fiable exige fuentes, versiones, validación y una idea clara de qué hacer cuando la evidencia no alcanza.",
            "diagram": ("matrix", {"rows": ["Fuente", "Versión", "Conflicto", "Permiso"], "cols": ["Riesgo", "Control", "Señal"], "mark": 0}),
            "caption": "Cada riesgo del conocimiento tiene un control y una señal. Sin señal, el control se degrada sin que nadie lo note.",
            "sections": [
                {
                    "h": "Fuentes, versiones y conflictos",
                    "p": [
                        "Una fuente fiable tiene autor, fecha, ámbito y responsable. El agente debe saber si consulta la política global o la de un país, la versión vigente o un borrador. Sin esos metadatos, la recuperación trata como equivalentes documentos que no lo son. La fuente no es un detalle de procedencia: es parte del significado.",
                        "Las versiones deben poder compararse. Cuando llega una política nueva, conviene marcar la anterior como obsoleta y mantenerla solo para auditoría. Si ambas siguen indexadas, el agente puede recuperar la vieja y responder con seguridad sobre algo que ya no rige. El filtro por vigencia es tan importante como la búsqueda por similitud.",
                        "Los conflictos son inevitables. Dos documentos pueden discrepar porque uno es más específico, más reciente o más autoritativo. El agente debe tener una jerarquía: normativa legal por encima de política interna, documento firmado por encima de borrador, versión vigente por encima de histórica. Cuando la jerarquía no resuelve, debe declarar el conflicto y escalar.",
                    ],
                },
                {
                    "h": "Permisos y conocimiento por usuario",
                    "p": [
                        "El mismo agente puede responder de forma distinta según quién pregunta. Un empleado de recursos humanos ve políticas salariales; otro no. La recuperación debe aplicar permisos antes de construir el contexto, no después de generar la respuesta. Filtrar al final es una fuga de información esperando a ocurrir.",
                        "Eso implica que el índice tenga metadatos de acceso y que la consulta incluya la identidad del usuario. También implica que la memoria no mezcle datos de cuentas distintas. Un agente que recuerda «la última factura» puede mostrar la de otro cliente si el contexto no está aislado.",
                        "La seguridad del conocimiento es tan importante como la de las acciones. Una respuesta filtrada puede ser tan dañina como un borrado. El diseño debe tratar la lectura como una operación con permisos, no como una consulta inocente.",
                    ],
                },
                {
                    "h": "Verificar antes de afirmar",
                    "p": [
                        "La verificación puede ser automática o humana. Automática: comprobar que la cita existe, que la fecha es vigente, que el importe coincide con la base de datos. Humana: revisar casos ambiguos o de alto impacto. Lo que no funciona es confiar en que el modelo «sonará convincente».",
                        "Cuando la evidencia es insuficiente, el agente debe degradar la respuesta: decir qué sabe, qué no y qué haría falta. Esa honestidad es especialmente importante en dominios donde una respuesta incorrecta tiene consecuencias legales, médicas o financieras. La confianza del usuario se construye más con límites claros que con seguridad fingida.",
                        "Por último, el conocimiento debe actualizarse con un proceso. Quién detecta un documento nuevo, quién lo aprueba, cuándo se reindexa y cómo se prueba que el cambio no rompió respuestas existentes. La fiabilidad no es un estado que se alcanza, sino una operación que se mantiene.",
                    ],
                },
            ],
            "brief": [
                "Cada fuente necesita autor, fecha, ámbito y responsable",
                "Las versiones obsoletas deben marcarse y excluirse de la recuperación normal",
                "Los permisos se aplican antes de construir el contexto, no después de responder",
                "La verificación comprueba citas, vigencias y datos; si falta evidencia, se declara",
            ],
            "keys": [
                "Indexa metadatos de fuente, fecha y ámbito junto al contenido.",
                "Excluye versiones obsoletas del índice activo y conserva su historial.",
                "Define una jerarquía para resolver conflictos entre documentos.",
                "Filtra por permisos antes de recuperar; nunca después de generar.",
                "Actualiza y prueba el conocimiento con un proceso con dueño.",
            ],
            "example": "Un agente de recursos humanos responde sobre vacaciones. Un empleado pregunta por el permiso parental y el agente recupera un documento de 2022. La política vigente de 2025 amplió las semanas. El equipo añade vigencia a los metadatos, excluye el documento antiguo y crea una prueba de regresión con la pregunta exacta. La respuesta cambia y queda citada.",
            "caution": "Una respuesta con cita no es automáticamente correcta. El modelo puede citar un fragmento que no respalda su conclusión. Verifica la relación entre cita y afirmación, no solo la existencia de la cita.",
            "search": "conocimiento fiable fuentes versiones conflictos permisos vigencia verificación citas actualización indexación",
        },
    ],
    "quiz": {
        "id": "agentm6q",
        "title": "Cierre del módulo 06",
        "summary": [
            "La recuperación depende de documentos limpios, chunking estructural y metadatos de vigencia.",
            "El contexto debe seleccionar evidencia relevante y dejar espacio para la respuesta.",
            "La memoria de trabajo sostiene la tarea; la de largo plazo guarda hechos estables con control del usuario.",
            "El conocimiento fiable exige fuentes, versiones, permisos y verificación antes de afirmar.",
        ],
        "questions": [
            {
                "q": "¿Por qué no conviene llenar toda la ventana de contexto?",
                "options": [
                    "Porque el modelo se niega a responder",
                    "Porque aumenta coste y latencia y puede diluir la atención sobre lo relevante",
                    "Porque las citas dejan de funcionar",
                    "Porque impide usar herramientas",
                ],
                "answer": 1,
                "why": "Más contexto no es más información útil; el ruido compite con la evidencia y encarece cada llamada.",
            },
            {
                "q": "¿Qué diferencia hay entre memoria de trabajo y de largo plazo?",
                "options": [
                    "La de trabajo es temporal y sostiene la tarea; la de largo plazo persiste entre sesiones",
                    "La de trabajo es más grande",
                    "La de largo plazo no necesita permisos",
                    "No hay diferencia práctica",
                ],
                "answer": 0,
                "why": "La memoria de trabajo contiene el estado de la tarea actual; la de largo plazo conserva preferencias y hechos estables.",
            },
            {
                "q": "¿Cuándo debe aplicarse el filtro de permisos en la recuperación?",
                "options": [
                    "Después de generar la respuesta",
                    "Antes de construir el contexto",
                    "Solo si el usuario lo pide",
                    "Nunca, porque el agente es de confianza",
                ],
                "answer": 1,
                "why": "Filtrar después de generar permite que el modelo vea datos que no debería y puede filtrarlos en la respuesta.",
            },
            {
                "q": "¿Qué hacer cuando dos documentos vigentes se contradicen?",
                "options": [
                    "Elegir el más largo",
                    "Aplicar una jerarquía de autoridad y, si no resuelve, declarar el conflicto",
                    "Promediar las respuestas",
                    "Ignorar ambos",
                ],
                "answer": 1,
                "why": "La jerarquía —normativa, documento firmado, versión vigente— resuelve muchos conflictos; cuando no, el agente debe declararlo.",
            },
        ],
        "exercises": [
            "Toma tres documentos de tu organización y define qué metadatos necesitarías para saber cuál está vigente.",
            "Diseña una política de memoria para un asistente: qué guarda, durante cuánto tiempo y cómo lo borra el usuario.",
            "Escribe una prueba de regresión para una pregunta cuya respuesta cambió entre dos versiones de una política.",
        ],
        "search": "cierre módulo 06 contexto RAG chunking memoria permisos versiones conflictos verificación conocimiento fiable",
    },
}
