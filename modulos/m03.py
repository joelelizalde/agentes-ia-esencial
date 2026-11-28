MODULE = {
    "num": "03",
    "title": "Experiencia de usuario",
    "sub": "Modalidades, confianza y la forma de fallar que mantiene la relación",
    "lessons": [
        {
            "id": "agentm3l1",
            "lnum": 1,
            "title": "Interacción y modalidades",
            "minutes": 10,
            "lead": "El mismo agente puede sentirse útil o torpe según cómo se presente. Texto, voz, interfaz gráfica y notificaciones asíncronas imponen ritmos y expectativas distintas. Diseñar la experiencia es decidir qué control tiene el usuario, cuánto ve del proceso y cómo se entera de que algo terminó.",
            "diagram": ("flow", ["Petición", "Modalidad", "Proceso", "Respuesta", "Confirmación"]),
            "caption": "La modalidad no es un detalle de presentación: cambia la paciencia del usuario, el tipo de error y la forma de corregirlo.",
            "sections": [
                {
                    "h": "Elegir la modalidad por la tarea",
                    "p": [
                        "El texto es bueno para tareas que exigen precisión, revisión y copia de datos. Permite releer, corregir y citar. La voz es natural para manos libres y contextos rápidos, pero es mala para listas largas, confirmaciones delicadas y cualquier cosa que el usuario necesite comparar. La interfaz gráfica aporta estructura: campos, botones y estados visibles que reducen la ambigüedad.",
                        "Muchos agentes combinan modalidades. Un asistente de voz puede enviar un resumen escrito; un chat puede abrir un formulario cuando falta un dato; una notificación puede llevar a una pantalla de revisión. La clave es que el cambio de modalidad tenga un motivo y no obligue al usuario a repetir información. Cada salto es una oportunidad de perder contexto.",
                        "La modalidad también determina el error típico. En voz, el agente puede oír mal; en texto, interpretar mal; en una interfaz, elegir el campo equivocado. Diseñar la corrección exige saber qué error es probable y ofrecer una vía proporcionada para arreglarlo.",
                    ],
                },
                {
                    "h": "Síncrono, asíncrono y expectativas",
                    "p": [
                        "Un agente síncrono responde mientras el usuario espera. Es adecuado para tareas cortas, pero genera frustración si el proceso tarda. Un agente asíncrono acepta el trabajo, sigue en segundo plano y avisa al terminar. Es mejor para investigaciones, revisiones y tareas que dependen de terceros, siempre que el usuario sepa qué está pasando y pueda cancelar.",
                        "La expectativa se construye con señales. Un indicador de progreso, un mensaje que explica qué se está consultando y un tiempo estimado cambian por completo la percepción de espera. La ausencia de señales se interpreta como bloqueo. La incertidumbre no se elimina con animaciones: se reduce con información honesta.",
                        "El diseño asíncrono necesita un lugar donde recoger el resultado. Un correo, una bandeja dentro del producto o una notificación con enlace. Si el resultado se pierde, el trabajo del agente no existe para el usuario. Y si el usuario no puede pausar o cancelar, la autonomía se convierte en una imposición.",
                    ],
                },
                {
                    "h": "Control, personalización y accesibilidad",
                    "p": [
                        "El usuario debe saber qué puede pedir y qué no. Las sugerencias, los ejemplos y los límites visibles reducen la prueba y error. Un agente que acepta cualquier petición y falla en la mitad genera desconfianza; uno que dice «esto no lo puedo hacer, pero puedo ayudarte con esto otro» mantiene la relación incluso cuando rechaza.",
                        "La personalización útil es la que reduce trabajo, no la que adivina de más. Recordar el formato preferido, el idioma o el contexto de la cuenta ahorra pasos. Suponer intenciones, en cambio, produce sorpresas. La regla práctica es personalizar lo estable y preguntar lo ambiguo.",
                        "La accesibilidad no es un añadido. Un agente debe funcionar con lector de pantalla, con teclado, con contraste suficiente y con mensajes claros. También debe evitar depender de un único canal: si la voz falla, debe haber texto; si el usuario no puede usar el ratón, debe poder navegar. La accesibilidad mejora la experiencia de todos, no solo de quienes tienen una discapacidad.",
                    ],
                },
            ],
            "brief": [
                "La modalidad se elige por la tarea, no por la moda: texto, voz, interfaz o notificación",
                "Lo asíncrono necesita progreso visible, resultado recogible y posibilidad de cancelar",
                "El usuario debe conocer límites y alternativas antes de chocar con ellos",
                "Personalizar lo estable y preguntar lo ambiguo; la accesibilidad es parte del diseño",
            ],
            "keys": [
                "Elige la modalidad según la precisión, la revisión y el contexto de uso.",
                "Muestra progreso y explica la espera; el silencio se interpreta como fallo.",
                "Ofrece siempre una forma de cancelar y de recuperar el resultado.",
                "Haz visibles las capacidades y los límites del agente.",
                "Diseña para teclado, lector de pantalla y canales alternativos desde el inicio.",
            ],
            "example": "Un agente que prepara informes semanales tarda varios minutos porque consulta cuatro sistemas. La primera versión bloquea la pantalla con un spinner. Los usuarios lo abandonan. La segunda versión acepta la petición, muestra una lista de fuentes consultadas, permite cancelar y envía un aviso con el informe listo. El tiempo real no cambia, pero la percepción de utilidad sí.",
            "caution": "Un chat no es siempre la mejor interfaz. Para elegir entre veinte opciones, confirmar un importe o revisar un formulario, una pantalla estructurada suele ser más rápida y menos propensa a errores que una conversación.",
            "search": "experiencia usuario modalidad texto voz interfaz asíncrono síncrono progreso cancelar accesibilidad personalización límites",
        },
        {
            "id": "agentm3l2",
            "lnum": 2,
            "title": "Confianza, transparencia y control",
            "minutes": 11,
            "lead": "La confianza no se pide: se construye con previsibilidad. El usuario confía cuando entiende qué hace el agente, puede anticipar su comportamiento y conserva una salida cuando algo va mal. La transparencia sin control es ruido; el control sin transparencia es una caja negra obediente.",
            "diagram": ("loop", ["Explicar", "Confirmar", "Actuar", "Revisar"]),
            "caption": "La confianza crece cuando el usuario puede explicar, confirmar, actuar y revisar sin sorpresas.",
            "sections": [
                {
                    "h": "Explicar sin abrumar",
                    "p": [
                        "Una explicación útil responde a la pregunta que el usuario tiene en ese momento. A veces es «¿por qué me propones esto?»; otras, «¿qué datos has usado?» o «¿qué va a pasar si acepto?». Volcar el razonamiento completo del modelo no ayuda: es largo, puede ser inventado y no está adaptado a la decisión. La explicación debe ser breve, verificable y conectada con la acción.",
                        "La transparencia empieza por las capacidades. El usuario debe saber si el agente puede enviar correos, modificar registros o solo leer. También debe saber cuándo no está seguro. Un «no encuentro esa cláusula en el contrato» es más útil que una respuesta segura y falsa. La incertidumbre declarada es una forma de respeto y una defensa contra el error.",
                        "En contextos regulados, la explicación debe ser además auditable. No basta con que el agente diga por qué actuó; hace falta un registro que permita reconstruir la decisión después. Esa trazabilidad protege al usuario y a la organización, y obliga a diseñar el sistema para que las razones sean observables, no solo narradas.",
                    ],
                },
                {
                    "h": "Confirmar antes de actuar",
                    "p": [
                        "La confirmación es un contrato momentáneo: el agente muestra qué va a hacer y el usuario autoriza. Funciona cuando la acción es costosa, irreversible o difícil de detectar. No funciona cuando se pide para todo, porque el usuario aprende a aceptar sin leer. La confirmación debe reservarse para lo que importa y explicar la consecuencia concreta.",
                        "Hay varias formas de confirmar. La aprobación explícita antes de ejecutar, la vista previa editable, el periodo de gracia para cancelar o la ejecución en un entorno de prueba. Cada una ofrece un equilibrio distinto entre fricción y seguridad. La elección depende del riesgo: enviar un borrador no es lo mismo que cancelar una suscripción.",
                        "El control también incluye la posibilidad de deshacer. Un agente que puede revertir una acción transmite mucha más confianza que uno que solo promete acertar. Si el efecto no se puede revertir, la confirmación debe ser más fuerte y el usuario debe entender por qué.",
                    ],
                },
                {
                    "h": "Previsibilidad y personalidad",
                    "p": [
                        "La previsibilidad es la forma más barata de confianza. Si el agente siempre pide el mismo dato, usa el mismo formato y reacciona igual ante el mismo error, el usuario construye un modelo mental. Las variaciones innecesarias —tono, estructura, nivel de detalle— obligan a reaprender y erosionan la sensación de fiabilidad.",
                        "La personalidad debe ser coherente con el dominio. Un asistente médico no debería ser sarcástico; un asistente creativo puede permitirse más juego. Pero la personalidad nunca debe sacrificar claridad. Un tono amable que oculta un fallo es peor que un tono seco que lo explica. La voz del producto es parte de la interfaz, no un adorno.",
                        "La confianza también se construye al reconocer los límites. Un agente que dice «no lo sé» cuando corresponde y deriva a una persona cuando hace falta es más fiable que uno que improvisa. La humildad operativa no reduce la percepción de capacidad; la aumenta, porque el usuario aprende cuándo puede confiar.",
                    ],
                },
            ],
            "brief": [
                "La explicación útil es breve, verificable y conectada con la decisión",
                "Declarar incertidumbre y límites construye más confianza que fingir seguridad",
                "La confirmación se reserva para acciones costosas, irreversibles o difíciles de detectar",
                "La previsibilidad de formato y comportamiento reduce la carga cognitiva",
            ],
            "keys": [
                "Explica lo que el usuario necesita para decidir, no todo lo que el modelo piensa.",
                "Muestra capacidades y límites antes de que el usuario choque con ellos.",
                "Reserva la confirmación para acciones que realmente lo merecen.",
                "Ofrece deshacer o un periodo de gracia cuando sea posible.",
                "Mantén un formato y un tono estables; la coherencia es confianza.",
            ],
            "example": "Un agente de finanzas prepara pagos a proveedores. La primera versión ejecuta la transferencia y notifica después. Los usuarios no confían y revisan todo a mano. La segunda versión muestra el importe, la cuenta de destino y la factura asociada, exige una confirmación explícita y permite cancelar durante diez minutos. La autonomía real baja, pero el uso aumenta porque el control es visible.",
            "caution": "Una explicación generada por el mismo modelo que actuó puede ser una justificación plausible, no una causa real. Para auditar, registra las entradas, las herramientas y las reglas que intervinieron, no solo el relato final.",
            "search": "confianza transparencia control explicación confirmación deshacer previsibilidad personalidad límites incertidumbre auditoría",
        },
        {
            "id": "agentm3l3",
            "lnum": 3,
            "title": "Fallos, continuidad y escalado",
            "minutes": 11,
            "lead": "Todo agente falla. La diferencia entre un producto y una demo es lo que ocurre después: si el usuario entiende el fallo, si conserva su trabajo, si puede reintentar sin repetir todo y si hay una persona al otro lado cuando hace falta. La calidad se mide también en los momentos malos.",
            "diagram": ("matrix", {"rows": ["Error", "Timeout", "Ambigüedad", "Rechazo"], "cols": ["Mensaje", "Alternativa", "Escalado"], "mark": 0}),
            "caption": "Cada tipo de fallo necesita una respuesta distinta. El mensaje genérico «algo salió mal» desperdicia la oportunidad de recuperar la confianza.",
            "sections": [
                {
                    "h": "Fallar con información útil",
                    "p": [
                        "Un buen mensaje de error dice qué ocurrió, qué se conservó y qué puede hacer el usuario. «No pude conectar con el sistema de facturación; tu borrador está guardado; puedes reintentar o enviarlo a revisión» es mejor que «error inesperado». La información convierte una pared en una bifurcación.",
                        "El fallo debe preservar el estado. Si el agente llevaba cinco pasos y falla en el sexto, el usuario no debería empezar de cero. Guardar el progreso, marcar lo que ya se completó y permitir reanudar es parte de la experiencia, no solo de la infraestructura. Un agente que pierde el trabajo castiga al usuario por un fallo que no cometió.",
                        "También conviene distinguir entre error del sistema, error del usuario y límite del agente. No es lo mismo «la API no responde» que «no encontré la política para este caso» o «no tengo permiso para modificar este registro». Cada uno exige una acción distinta y un responsable distinto.",
                    ],
                },
                {
                    "h": "Reintentar, degradar y escalar",
                    "p": [
                        "Reintentar tiene sentido cuando el fallo es transitorio. No lo tiene cuando la petición es inválida o la acción no está permitida. El agente debe saber distinguirlos y no castigar al usuario con bucles de reintento. Un botón de reintento manual, con el contexto intacto, suele ser más honesto que un reintento automático silencioso.",
                        "La degradación es una respuesta intermedia: el agente no puede completar la tarea completa, pero puede ofrecer una versión parcial. Por ejemplo, resumir los documentos disponibles aunque falte uno, o preparar el borrador sin enviarlo. La degradación mantiene el valor y hace visible el límite. Lo que no debe hacer es fingir que completó algo que no completó.",
                        "El escalado a una persona es la última red. Debe ser fácil, rastreable y con contexto. Transferir sin el historial obliga al usuario a repetir; transferir sin avisar le hace creer que sigue hablando con el agente. El escalado bien diseñado no es un fracaso del agente: es una capacidad más del sistema.",
                    ],
                },
                {
                    "h": "Continuidad y confianza a largo plazo",
                    "p": [
                        "La continuidad es la capacidad de retomar una conversación o una tarea sin perder el hilo. Exige memoria de lo relevante, pero también criterio para no arrastrar información obsoleta. Un agente que recuerda todo puede cometer errores por datos viejos; uno que no recuerda nada obliga a repetir. La memoria debe ser selectiva y visible para el usuario.",
                        "El usuario necesita saber qué recuerda el agente y poder corregirlo. «Recuerdo que prefieres informes en PDF» es útil si es cierto y si se puede cambiar. La memoria invisible genera desconfianza cuando produce una sorpresa. La memoria editable convierte una suposición en una preferencia.",
                        "A largo plazo, la confianza se sostiene con consistencia entre sesiones, canales y personas. Si el agente dice una cosa en el chat y otra en el correo, el usuario deja de creerle. La continuidad no es solo técnica: es una promesa de coherencia que el producto debe cumplir.",
                    ],
                },
            ],
            "brief": [
                "Un buen error explica qué pasó, qué se conservó y qué puede hacer el usuario",
                "El estado debe sobrevivir al fallo para no obligar a empezar de cero",
                "Reintentar solo sirve ante fallos transitorios; degradar y escalar cubren el resto",
                "La memoria debe ser selectiva, visible y editable para sostener la confianza",
            ],
            "keys": [
                "Diseña los mensajes de error antes de lanzar el camino feliz.",
                "Guarda el progreso y permite reanudar tras un fallo.",
                "Distingue error del sistema, error del usuario y límite del agente.",
                "Ofrece degradación parcial antes de abandonar la tarea.",
                "Haz que el escalado a humano lleve contexto y sea visible para el usuario.",
            ],
            "example": "Un agente de viajes falla al confirmar un vuelo porque la aerolínea rechaza el pago. En lugar de mostrar «error», explica que el vuelo sigue reservado durante veinte minutos, guarda los datos del pasajero y ofrece probar otra tarjeta o transferir a un agente humano. El usuario resuelve el problema sin repetir la búsqueda y sin perder la reserva.",
            "caution": "Un reintento automático sobre una acción que ya se ejecutó puede duplicarla. Antes de reintentar, comprueba el estado real y usa claves de idempotencia; la buena intención no evita un cobro doble.",
            "search": "fallos error timeout ambigüedad rechazo mensaje estado reanudar reintento degradación escalado humano continuidad memoria",
        },
    ],
    "quiz": {
        "id": "agentm3q",
        "title": "Cierre del módulo 03",
        "summary": [
            "La modalidad y el ritmo de interacción cambian la percepción de utilidad y el tipo de error.",
            "La confianza se construye con transparencia, previsibilidad, confirmaciones proporcionadas y deshacer.",
            "El fallo bien diseñado preserva el estado, explica qué pasó y ofrece una salida.",
            "La memoria selectiva y editable sostiene la continuidad sin sorpresas.",
        ],
        "questions": [
            {
                "q": "¿Cuándo es preferible una interfaz gráfica a un chat?",
                "options": [
                    "Cuando hay que elegir entre muchas opciones o confirmar datos estructurados",
                    "Cuando el usuario quiere escribir libremente",
                    "Cuando el agente necesita personalidad",
                    "Cuando la tarea es creativa",
                ],
                "answer": 0,
                "why": "Los formularios y pantallas estructuradas reducen ambigüedad y errores en selección y confirmación de datos.",
            },
            {
                "q": "¿Qué hace útil a una confirmación antes de actuar?",
                "options": [
                    "Aparecer en cada paso para que el usuario esté atento",
                    "Reservarse para acciones costosas o irreversibles y explicar la consecuencia",
                    "Ocultar el detalle para no confundir",
                    "Ejecutarse automáticamente si el usuario no responde",
                ],
                "answer": 1,
                "why": "La confirmación constante se ignora. Debe reservarse para lo importante y mostrar qué va a pasar.",
            },
            {
                "q": "¿Qué debe hacer un agente ante un fallo transitorio de una herramienta?",
                "options": [
                    "Reintentar con contexto y un límite, comprobando el estado real",
                    "Empezar la tarea desde cero",
                    "Ocultar el fallo y continuar",
                    "Culpar al usuario",
                ],
                "answer": 0,
                "why": "El reintento controlado sirve para fallos transitorios; antes hay que verificar que la acción no se ejecutó ya.",
            },
            {
                "q": "¿Por qué la memoria debe ser visible y editable?",
                "options": [
                    "Para que el agente gaste más tokens",
                    "Para que el usuario pueda corregir suposiciones y entender el comportamiento",
                    "Para eliminar la necesidad de permisos",
                    "Para que el agente recuerde absolutamente todo",
                ],
                "answer": 1,
                "why": "La memoria invisible produce sorpresas; si el usuario puede verla y cambiarla, una suposición se convierte en una preferencia controlada.",
            },
        ],
        "exercises": [
            "Elige un agente que uses y describe tres momentos en los que su interfaz te obliga a adivinar qué está pasando.",
            "Diseña el mensaje de error para un fallo de herramienta en una tarea de tres pasos, incluyendo qué se conserva y qué puede hacer el usuario.",
            "Escribe una política de confirmación para tres acciones de riesgo bajo, medio y alto.",
        ],
        "search": "cierre módulo 03 experiencia usuario modalidad confianza transparencia control fallos escalado continuidad memoria",
    },
}
