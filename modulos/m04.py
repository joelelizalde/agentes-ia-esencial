MODULE = {
    "num": "04",
    "title": "Habilidades y herramientas",
    "sub": "Contratos claros, selección fiable e integración segura con el mundo real",
    "lessons": [
        {
            "id": "agentm4l1",
            "lnum": 1,
            "title": "Qué es una habilidad",
            "minutes": 11,
            "lead": "Una habilidad no es solo una función. Es un paquete que reúne instrucciones, herramientas, criterios de éxito y límites para que el agente pueda realizar una tarea recurrente sin improvisar cada vez. Diseñar habilidades es la forma de convertir el conocimiento del equipo en comportamiento reutilizable.",
            "diagram": ("stack", ["Instrucciones", "Herramientas", "Criterios", "Permisos"]),
            "caption": "Una habilidad empaqueta lo que el agente debe saber, lo que puede usar, cómo sabrá que acertó y qué no puede hacer.",
            "sections": [
                {
                    "h": "De la función suelta a la capacidad",
                    "p": [
                        "Una función recibe argumentos y devuelve un valor. Una habilidad añade contexto: cuándo usarla, qué datos necesita, cómo interpretar el resultado y qué hacer si falla. Esa capa es la que permite que el agente elija bien entre varias opciones y que el equipo pruebe la capacidad de extremo a extremo.",
                        "Las habilidades se definen por el resultado que producen, no por la API que llaman. «Preparar una propuesta de reembolso» puede implicar consultar el pedido, comprobar la política y redactar un mensaje. El agente no necesita saber cada detalle; necesita saber que la habilidad existe, cuándo aplica y qué devuelve. La implementación queda encapsulada y se puede cambiar sin reentrenar al modelo.",
                        "Ese encapsulamiento también facilita la seguridad. Si una habilidad es la única vía para modificar un pedido, basta con proteger esa habilidad. Si el agente puede llamar directamente a cualquier endpoint, la superficie de ataque es todo el sistema. Las habilidades bien diseñadas reducen el número de puertas que hay que vigilar.",
                    ],
                },
                {
                    "h": "El contrato de una habilidad",
                    "p": [
                        "El contrato describe entradas, salidas, errores y efectos. Las entradas deben ser explícitas y validadas: tipos, campos obligatorios, rangos y formatos. Las salidas deben ser estables y fáciles de interpretar, con un campo que indique éxito o fallo. Los errores deben ser distinguibles: no es lo mismo un dato inválido que una caída temporal o un permiso denegado.",
                        "El contrato también define los efectos. ¿La habilidad lee o escribe? ¿Es idempotente? ¿Puede ejecutarse dos veces sin duplicar una acción? ¿Qué ocurre si se interrumpe a mitad? Estas preguntas parecen de ingeniería de backend, pero son las que determinan si el agente puede reintentar sin causar daño. Un agente que no conoce los efectos de sus herramientas no puede operar con seguridad.",
                        "La descripción para el modelo es parte del contrato. Debe decir qué hace la habilidad, cuándo usarla, qué argumentos acepta y qué devuelve, en un lenguaje que el modelo pueda aplicar. Una descripción vaga —«gestiona pedidos»— invita a usarla para cualquier cosa. Una descripción precisa reduce la selección equivocada sin necesidad de un prompt enorme.",
                    ],
                },
                {
                    "h": "Componer habilidades",
                    "p": [
                        "Las habilidades simples se combinan en capacidades más amplias. Una habilidad de «buscar cliente» y otra de «consultar facturas» permiten construir «preparar un resumen de cuenta». La composición debe hacerse con criterio: cada habilidad añade una opción al agente y consume contexto. Un catálogo de cincuenta herramientas es más difícil de elegir que uno de ocho bien diseñadas.",
                        "Conviene agrupar por dominio y por riesgo. Las habilidades de lectura pueden estar siempre disponibles; las de escritura, detrás de permisos o confirmaciones. También conviene marcar las que son caras o lentas para que el agente las use con intención. La selección no es solo semántica: es económica y operativa.",
                        "Por último, una habilidad debe poder probarse de forma aislada. Si no puedes invocarla con entradas controladas y verificar su salida, no podrás saber si un fallo viene de ella o del agente que la eligió. Las pruebas de habilidades son la base de las pruebas del sistema completo.",
                    ],
                },
            ],
            "brief": [
                "Una habilidad empaqueta instrucciones, herramientas, criterios y límites para una tarea recurrente",
                "Se define por el resultado que produce, no por el endpoint que llama",
                "El contrato incluye entradas, salidas, errores, efectos e idempotencia",
                "Un catálogo pequeño y bien descrito se elige mejor que uno enorme",
            ],
            "keys": [
                "Diseña habilidades por resultado de negocio, no por API disponible.",
                "Valida entradas y devuelve errores distinguibles.",
                "Declara efectos e idempotencia antes de permitir reintentos.",
                "Escribe descripciones para el modelo que digan cuándo usar y cuándo no.",
                "Prueba cada habilidad de forma aislada antes de probar el agente completo.",
            ],
            "example": "Un agente de soporte tiene una habilidad «reembolsar pedido». La primera versión recibe un identificador y ejecuta el reembolso. Un reintento tras un timeout duplica el abono. El equipo redefine el contrato: exige una clave de idempotencia, devuelve el estado del reembolso y distingue entre «ya procesado», «no elegible» y «error temporal». El agente ahora puede reintentar sin miedo.",
            "caution": "Una habilidad que hace demasiadas cosas es difícil de describir, probar y limitar. Si su nombre necesita una frase con «y», probablemente son dos habilidades.",
            "search": "habilidad skill contrato entradas salidas errores efectos idempotencia descripción composición catálogo herramientas",
        },
        {
            "id": "agentm4l2",
            "lnum": 2,
            "title": "Diseñar herramientas para el modelo",
            "minutes": 11,
            "lead": "El modelo elige herramientas a partir de nombres, descripciones y esquemas. Un buen diseño de herramientas reduce la ambigüedad, evita argumentos inválidos y hace que el agente pida ayuda cuando no sabe. Un mal diseño convierte cada llamada en una apuesta.",
            "diagram": ("flow", ["Petición", "Selección", "Argumentos", "Ejecución", "Resultado"]),
            "caption": "La selección y los argumentos son dos decisiones distintas. La mayoría de los fallos de herramientas nacen en una de esas dos fases.",
            "sections": [
                {
                    "h": "Nombres y descripciones que discriminan",
                    "p": [
                        "Un nombre debe decir qué hace la herramienta y sobre qué objeto actúa. «buscar_cliente_por_email» es más claro que «buscar». La descripción debe incluir el propósito, los casos de uso y las exclusiones: «devuelve el cliente asociado a un correo corporativo; no busca por nombre ni por teléfono». Esa precisión evita que el modelo fuerce una herramienta para una tarea que no le corresponde.",
                        "Cuando dos herramientas se parecen, la descripción debe explicar la diferencia. «consultar_estado_pedido» y «consultar_historial_pedido» pueden confundirse si no se aclara que una devuelve el estado actual y la otra los eventos pasados. El modelo no conoce la intención del diseñador; solo tiene el texto. Escribir para él es parte del trabajo.",
                        "Los ejemplos de uso ayudan, pero no sustituyen a un esquema claro. Un ejemplo enseña un caso; el esquema define el espacio de casos válidos. Lo ideal es combinar ambos: descripciones precisas, esquemas estrictos y uno o dos ejemplos de invocación correcta.",
                    ],
                },
                {
                    "h": "Esquemas, validación y errores",
                    "p": [
                        "El esquema de argumentos debe ser lo más restrictivo posible. Campos obligatorios, tipos concretos, enumeraciones para valores cerrados y límites de longitud. Cuanto más libre sea el esquema, más probable es que el modelo invente un formato. La validación en el servidor es la última defensa: nunca se confía en que el modelo envió lo correcto.",
                        "Los errores deben devolver información accionable. «Parámetro inválido» no ayuda; «el campo fecha debe tener formato AAAA-MM-DD» permite corregir. Si la herramienta puede sugerir una alternativa, mejor. Un agente que recibe un error claro puede reintentar con otro argumento; uno que recibe un mensaje opaco repite el mismo error.",
                        "La selección de herramientas también se puede mejorar con enrutamiento. Si el catálogo es grande, un primer paso clasifica la intención y limita las herramientas disponibles. Es más barato y más fiable que pedir al modelo que elija entre cincuenta opciones. La selección es un problema de recuperación, no solo de razonamiento.",
                    ],
                },
                {
                    "h": "Resultados que el agente pueda usar",
                    "p": [
                        "La salida de una herramienta no es para un humano: es para que el agente decida el siguiente paso. Debe ser concisa, estructurada y contener lo necesario para continuar. Un volcado de cien campos obliga al modelo a buscar la aguja y aumenta el coste. Un resumen con los campos relevantes y un identificador para profundizar suele ser mejor.",
                        "Conviene separar el resultado de la presentación. La herramienta devuelve datos; la interfaz decide cómo mostrarlos. Si la herramienta devuelve HTML o texto formateado, el agente pierde estructura y la interfaz queda acoplada. Los formatos tipados —JSON con un esquema— facilitan la validación y la composición.",
                        "También hay que pensar en el tamaño. Un resultado enorme puede llenar la ventana de contexto y desplazar instrucciones importantes. Paginar, resumir o devolver referencias es parte del diseño de la herramienta, no un detalle de optimización.",
                    ],
                },
            ],
            "brief": [
                "Nombres y descripciones deben discriminar entre herramientas parecidas",
                "Los esquemas estrictos y la validación en servidor evitan argumentos inventados",
                "Los errores accionables permiten corregir; los opacos provocan repetición",
                "Las salidas deben ser concisas, estructuradas y orientadas al siguiente paso",
            ],
            "keys": [
                "Escribe la descripción pensando en el modelo, no en el desarrollador.",
                "Haz que el esquema rechace lo que no debería aceptarse.",
                "Devuelve errores que digan cómo corregir.",
                "Limita el catálogo visible según la intención cuando sea grande.",
                "Devuelve datos estructurados y concisos; la presentación va en la interfaz.",
            ],
            "example": "Un agente inmobiliario tiene dos herramientas: «buscar_propiedades» y «buscar_por_referencia». La segunda empieza a usarse para búsquedas por ciudad porque su descripción solo decía «busca propiedades». El equipo la renombra a «obtener_propiedad_por_referencia», aclara que exige un código exacto y añade un ejemplo. Los errores de selección caen del 18 % al 3 %.",
            "caution": "Añadir una herramienta nueva no es gratis: consume contexto, compite con las existentes y crea nuevas combinaciones que probar. Antes de añadir, pregúntate si una herramienta existente puede ampliarse con un parámetro claro.",
            "search": "herramientas tool nombres descripciones esquemas validación errores selección argumentos salidas estructura enrutamiento catálogo",
        },
        {
            "id": "agentm4l3",
            "lnum": 3,
            "title": "Integrar el mundo real",
            "minutes": 11,
            "lead": "Las herramientas conectan al agente con sistemas que no controla: APIs, bases de datos, servicios de terceros y protocolos abiertos. Esa conexión introduce autenticación, cuotas, versiones y fallos que el modelo no puede resolver solo. Integrar bien es diseñar la frontera entre el agente y el mundo.",
            "diagram": ("matrix", {"rows": ["API", "MCP", "Plugin", "Sandbox"], "cols": ["Ventaja", "Riesgo", "Control"], "mark": 0}),
            "caption": "Cada forma de integración ofrece una ventaja y abre un riesgo distinto. La columna de control es la que decide si puede usarse en producción.",
            "sections": [
                {
                    "h": "Autenticación, permisos y mínimo privilegio",
                    "p": [
                        "Un agente debe actuar con los permisos de quien lo usa, no con los de un superusuario. Esa idea, conocida como delegación, evita que un usuario acceda a datos que no le corresponden a través del agente. Si el agente necesita leer un expediente, la herramienta debe comprobar que el usuario tiene acceso, no solo que el agente tiene una credencial válida.",
                        "El mínimo privilegio se aplica por herramienta y por acción. Una herramienta de lectura no debería poder escribir; una de escritura no debería poder borrar. Los permisos deben estar en el servidor, no en el prompt. Un modelo puede ser convencido de ignorar una instrucción, pero no puede saltarse una comprobación que ocurre fuera de su control.",
                        "Las credenciales también necesitan higiene. Tokens de corta duración, rotación, almacenamiento seguro y registro de uso. Nunca en el prompt, nunca en el repositorio, nunca en un mensaje de error. La seguridad del agente empieza por no filtrar secretos en el contexto.",
                    ],
                },
                {
                    "h": "Protocolos y ecosistemas",
                    "p": [
                        "MCP y los plugins buscan estandarizar la conexión entre agentes y herramientas. En lugar de escribir una integración distinta para cada modelo, se expone una interfaz común que cualquier cliente compatible puede usar. Eso reduce el trabajo y facilita reutilizar herramientas entre productos, pero añade una capa que hay que versionar, autenticar y auditar.",
                        "Un protocolo abierto no elimina los riesgos. Una herramienta maliciosa o mal configurada puede exponer datos, ejecutar acciones no deseadas o devolver contenido engañoso. Antes de conectar un servidor externo hay que saber quién lo mantiene, qué permisos pide, qué datos recibe y qué registros deja. La interoperabilidad es una ventaja, no una garantía.",
                        "Los plugins de plataforma tienen un problema parecido: son cómodos, pero su comportamiento puede cambiar sin aviso. Fijar versiones, probar actualizaciones y tener una alternativa para las integraciones críticas es parte de operar un agente en producción.",
                    ],
                },
                {
                    "h": "Aislamiento, versionado y observabilidad",
                    "p": [
                        "Las acciones con efectos deben ejecutarse en un entorno controlado. Un sandbox permite probar código, validar una operación o simular una llamada antes de tocar el sistema real. No elimina todos los riesgos, pero convierte un error irreversible en un error observable. Para acciones de alto impacto, el sandbox no es opcional.",
                        "Las herramientas cambian. Una API añade un campo, depreca un endpoint o cambia un límite de tasa. El agente debe poder sobrevivir a esos cambios sin reescribir todo el prompt. El versionado de herramientas y la compatibilidad hacia atrás permiten actualizar por partes y detectar qué versión usó cada traza.",
                        "La observabilidad cierra el círculo. Cada llamada debe registrar entrada, salida, duración, error y versión. Sin esos datos no se puede saber si un fallo vino del modelo, de la herramienta o del sistema externo. La integración no termina cuando la llamada funciona: termina cuando se puede diagnosticar cuando no funciona.",
                    ],
                },
            ],
            "brief": [
                "El agente actúa con permisos del usuario y mínimo privilegio por herramienta",
                "MCP y plugins estandarizan la conexión, pero añaden capas que auditar",
                "El sandbox convierte acciones irreversibles en errores observables",
                "Versionado y trazas permiten sobrevivir a cambios y diagnosticar fallos",
            ],
            "keys": [
                "Comprueba permisos en el servidor, no en el prompt.",
                "Nunca pongas credenciales en el contexto del modelo.",
                "Audita cualquier servidor o plugin externo antes de conectarlo.",
                "Usa sandbox para acciones de alto impacto o código generado.",
                "Registra versión, entrada, salida y duración de cada llamada.",
            ],
            "example": "Un agente de operaciones puede reiniciar servicios. En pruebas funciona, pero en producción un reintento reinicia un servicio sano porque el primer intento sí había funcionado. El equipo añade una comprobación de estado previa, una clave de idempotencia y un sandbox para ensayar la secuencia. El agente sigue teniendo la capacidad, pero ya no puede actuar dos veces por error.",
            "caution": "Conectar una API real a un agente de prueba sin sandbox es una forma rápida de enviar correos, crear pedidos o borrar datos de verdad. Separa siempre entornos y credenciales.",
            "search": "integración API MCP plugin sandbox permisos autenticación mínimo privilegio versionado observabilidad credenciales idempotencia",
        },
    ],
    "quiz": {
        "id": "agentm4q",
        "title": "Cierre del módulo 04",
        "summary": [
            "Una habilidad empaqueta instrucciones, herramientas, criterios y límites para una capacidad reutilizable.",
            "El contrato define entradas, salidas, errores, efectos e idempotencia.",
            "El diseño de herramientas para el modelo cuida nombres, descripciones, esquemas y salidas.",
            "La integración real exige permisos delegados, aislamiento, versionado y observabilidad.",
        ],
        "questions": [
            {
                "q": "¿Qué diferencia principal hay entre una función y una habilidad?",
                "options": [
                    "La habilidad siempre usa un modelo más grande",
                    "La habilidad añade contexto de uso, criterios de éxito y límites",
                    "La función no puede devolver errores",
                    "La habilidad no necesita permisos",
                ],
                "answer": 1,
                "why": "La habilidad empaqueta la función con instrucciones, criterios y restricciones para que el agente sepa cuándo y cómo usarla.",
            },
            {
                "q": "¿Por qué es importante declarar la idempotencia de una herramienta?",
                "options": [
                    "Para que el agente pueda reintentar sin duplicar efectos",
                    "Para que la herramienta sea más rápida",
                    "Para que el modelo no necesite descripción",
                    "Para eliminar la validación de argumentos",
                ],
                "answer": 0,
                "why": "Si una operación no es idempotente, un reintento tras un timeout puede ejecutar la acción dos veces.",
            },
            {
                "q": "¿Dónde deben aplicarse los permisos de una herramienta?",
                "options": [
                    "En el prompt del sistema",
                    "En el servidor que ejecuta la herramienta",
                    "En la interfaz del usuario",
                    "En la memoria del agente",
                ],
                "answer": 1,
                "why": "El prompt puede ser manipulado o ignorado; la comprobación en servidor es la que realmente impide accesos no autorizados.",
            },
            {
                "q": "¿Qué aporta un sandbox al agente?",
                "options": [
                    "Más creatividad en las respuestas",
                    "Probar acciones de alto impacto sin afectar sistemas reales",
                    "Eliminar la necesidad de trazas",
                    "Reducir el número de herramientas",
                ],
                "answer": 1,
                "why": "El sandbox permite ensayar y validar acciones riesgosas en un entorno aislado antes de ejecutarlas de verdad.",
            },
        ],
        "exercises": [
            "Toma una herramienta que uses y escribe su contrato completo: entradas, salidas, errores, efectos e idempotencia.",
            "Rediseña el nombre y la descripción de dos herramientas parecidas para que el modelo no las confunda.",
            "Elige una integración crítica y describe qué permisos, versión y trazas necesitarías para operarla con seguridad.",
        ],
        "search": "cierre módulo 04 habilidades herramientas contrato idempotencia selección permisos MCP plugin sandbox versionado",
    },
}
