MODULE = {
    "num": "07",
    "title": "Aprender y escalar",
    "sub": "Evaluación, reflexión, sistemas multiagente y la operación que sostiene el valor",
    "lessons": [
        {
            "id": "agentm7l1",
            "lnum": 1,
            "title": "Aprender del uso",
            "minutes": 11,
            "lead": "Un agente no mejora porque pase el tiempo: mejora porque alguien convierte sus fallos en evidencia y su evidencia en cambios. Ese ciclo —ejecutar, registrar, reflexionar y ajustar— es lo que separa un sistema que aprende de uno que solo acumula registros.",
            "diagram": ("loop", ["Ejecutar", "Registrar", "Reflexionar", "Ajustar"]),
            "caption": "El aprendizaje operativo no es entrenar un modelo: es cerrar el ciclo entre lo que ocurrió y lo que se cambia.",
            "sections": [
                {
                    "h": "Medir la tarea, no solo la respuesta",
                    "p": [
                        "Evaluar un agente exige mirar la trayectoria completa: qué información consultó, qué herramientas eligió, cuántos pasos dio y qué consecuencias tuvo. Una respuesta correcta obtenida tras veinte llamadas caras no es un éxito operativo. Una respuesta incorrecta que el usuario pudo corregir en un paso puede ser un fallo menor que una respuesta plausible y falsa.",
                        "Las métricas deben cubrir calidad, coste, latencia y seguridad. La calidad puede medirse con una rúbrica, con comparación contra una referencia o con revisión humana. El coste y la latencia se miden automáticamente. La seguridad requiere pruebas específicas: acciones prohibidas, fugas de datos, manipulación del prompt y usos fuera de alcance.",
                        "También importa la distribución. Un promedio alto puede ocultar un segmento donde el agente falla casi siempre. Segmentar por tipo de tarea, usuario, idioma o herramienta revela patrones que el promedio esconde. La evaluación útil no produce una nota: produce una lista de problemas priorizados.",
                    ],
                },
                {
                    "h": "Reflexionar sobre las trazas",
                    "p": [
                        "La reflexión es el paso entre registrar y cambiar. Consiste en revisar trazas, identificar patrones y extraer lecciones que puedan aplicarse a futuras ejecuciones. No es pedirle al modelo que se critique sin más; es un proceso con criterios, ejemplos y un lugar donde guardar lo aprendido.",
                        "Hay dos niveles. El primero es local: después de una tarea fallida, el agente resume qué salió mal y qué haría distinto. El segundo es global: un equipo revisa muchas trazas, agrupa fallos y decide cambios de prompt, herramientas o flujo. El primero mejora la siguiente ejecución; el segundo mejora el sistema.",
                        "Las lecciones deben ser accionables. «Ser más cuidadoso» no es una lección; «cuando el pedido tenga más de tres artículos, consultar el desglose antes de calcular el total» sí. Las lecciones vagas se acumulan y no cambian el comportamiento. Las concretas se pueden probar y medir.",
                    ],
                },
                {
                    "h": "Ajustar sin romper",
                    "p": [
                        "El ajuste puede ser en el prompt, en las herramientas, en el flujo o en el modelo. Cada cambio debe tener una hipótesis y una prueba. Si el agente falla al elegir una herramienta, quizá el problema sea la descripción; si falla al interpretar el resultado, quizá sea el formato de salida. Cambiar el modelo sin diagnosticar es la forma más cara de no aprender.",
                        "Los cambios necesitan un conjunto de regresión. Los casos que antes fallaban deben quedar cubiertos para que una mejora no reintroduzca un error antiguo. También conviene incluir casos que funcionaban bien, porque las mejoras locales suelen romper comportamientos estables. La regresión es la memoria del sistema.",
                        "El aprendizaje tiene un límite: no todo se puede corregir con más ejemplos. Si la política es ambigua, si la herramienta es incorrecta o si el usuario pide algo fuera de alcance, el agente no mejorará por iteración. Distinguir un problema de aprendizaje de un problema de diseño evita invertir en la dirección equivocada.",
                    ],
                },
            ],
            "brief": [
                "Se evalúa la trayectoria completa: calidad, coste, latencia y seguridad",
                "Segmentar revela fallos que el promedio oculta",
                "La reflexión convierte trazas en lecciones concretas y accionables",
                "Cada ajuste necesita hipótesis, prueba y conjunto de regresión",
            ],
            "keys": [
                "Mide la tarea completa, no solo la última respuesta.",
                "Segmenta por tipo de tarea, usuario y herramienta.",
                "Convierte los fallos en lecciones específicas y verificables.",
                "Prueba cada cambio contra casos que ya funcionaban.",
                "Distingue problemas de aprendizaje de problemas de diseño.",
            ],
            "example": "Un agente de soporte acierta el 88 % de las respuestas, pero al segmentar descubre que falla el 40 % de las consultas con varios pedidos. Al revisar trazas, el equipo ve que consulta solo el primer pedido. Añade una regla al flujo: si hay más de un identificador, consultar cada uno antes de responder. La métrica global sube y el segmento problemático mejora.",
            "caution": "Añadir ejemplos al prompt para corregir un fallo puede empeorar otros casos. Cada ejemplo ocupa contexto y compite con instrucciones; mide el efecto completo, no solo el caso que querías arreglar.",
            "search": "aprendizaje evaluación trayectoria métricas segmentos reflexión trazas lecciones ajuste regresión hipótesis",
        },
        {
            "id": "agentm7l2",
            "lnum": 2,
            "title": "De un agente a muchos",
            "minutes": 11,
            "lead": "Dividir un problema entre varios agentes puede mejorar la especialización, pero multiplica la coordinación, el coste y los modos de fallo. La pregunta no es si un sistema multiagente es más avanzado, sino si la tarea se beneficia de roles separados y si merece la pena pagar su complejidad.",
            "diagram": ("flow", ["Coordinador", "Especialista A", "Especialista B", "Consenso"]),
            "caption": "El coordinador no es un adorno: decide el reparto, resuelve desacuerdos y declara cuándo el trabajo está terminado.",
            "sections": [
                {
                    "h": "Cuándo tiene sentido separar roles",
                    "p": [
                        "La separación funciona cuando los roles tienen objetivos, herramientas o conocimientos distintos. Un agente que busca fuentes y otro que redacta pueden especializarse; un agente que revisa puede auditar al que produce. También funciona cuando el problema es tan amplio que un solo contexto no alcanza y conviene dividirlo en partes con interfaz clara.",
                        "No funciona cuando los roles comparten casi todo. Si dos agentes tienen las mismas herramientas y el mismo objetivo, la conversación entre ellos añade latencia sin mejorar la calidad. Muchos sistemas multiagente son un solo agente con más pasos y más coste. Antes de dividir, conviene comprobar que la división reduce la complejidad de cada parte.",
                        "La especialización también tiene un coste de integración. Cada agente necesita un contrato de entrada y salida, un formato de mensaje y una forma de reportar errores. Sin esa disciplina, el sistema se convierte en una reunión donde nadie sabe quién decide.",
                    ],
                },
                {
                    "h": "Patrones de coordinación",
                    "p": [
                        "El patrón supervisor es el más común: un coordinador recibe el objetivo, reparte tareas, revisa resultados y decide si continuar. Su ventaja es la claridad; su riesgo es el cuello de botella. Si el supervisor falla, todo el sistema falla. También puede acumular contexto y volverse lento.",
                        "El patrón de debate enfrenta a varios agentes con perspectivas distintas y busca una conclusión. Puede mejorar la calidad en decisiones abiertas, pero es caro y difícil de detener. Sin un criterio de cierre, los agentes pueden discutir indefinidamente. El debate necesita un juez, un límite de rondas y una definición de acuerdo.",
                        "El patrón de enjambre reparte trabajo en paralelo y agrega resultados. Es útil para exploración y búsqueda, pero exige reglas de consolidación. Si dos agentes encuentran respuestas contradictorias, alguien debe decidir. La coordinación no desaparece al repartir: se traslada al punto de agregación.",
                    ],
                },
                {
                    "h": "Contratos, estado y responsabilidad",
                    "p": [
                        "Cada agente debe tener un contrato claro: qué recibe, qué devuelve, qué herramientas puede usar y cuándo debe escalar. El contrato permite sustituir un agente por otro sin reescribir el sistema. También permite probarlo de forma aislada y atribuir fallos.",
                        "El estado compartido es otro punto crítico. Si todos los agentes escriben en el mismo lugar, aparecen conflictos y condiciones de carrera. Conviene separar el estado de cada agente del estado global, y definir quién puede modificarlo. La memoria compartida sin gobierno se convierte en una fuente de contradicciones.",
                        "La responsabilidad final debe estar asignada. En un sistema multiagente, alguien tiene que responder por el resultado: el coordinador, un agente revisor o una persona. Si la responsabilidad se diluye entre roles, nadie puede explicar por qué el sistema hizo lo que hizo. La arquitectura debe hacer visible esa cadena.",
                    ],
                },
            ],
            "brief": [
                "Separar roles se justifica por diferencias reales de objetivo, herramientas o conocimiento",
                "El supervisor coordina y decide; el debate busca perspectivas; el enjambre explora en paralelo",
                "Cada agente necesita contrato, estado delimitado y criterio de escalado",
                "La responsabilidad final debe estar asignada, no diluida",
            ],
            "keys": [
                "No dividas si los roles comparten objetivo y herramientas.",
                "Define un coordinador con capacidad real de decisión.",
                "Limita rondas y define criterios de cierre en debates.",
                "Separa estado local y global, y decide quién puede escribirlo.",
                "Asigna responsabilidad final por el resultado.",
            ],
            "example": "Un equipo construye tres agentes para analizar contratos: uno extrae cláusulas, otro evalúa riesgos y otro redacta el resumen. El primero y el segundo se contradicen sobre una cláusula de renovación. El coordinador no elige al azar: vuelve al texto original, cita la cláusula y pide al evaluador que revise su conclusión. La responsabilidad queda en el coordinador y la evidencia en la traza.",
            "caution": "Un sistema multiagente no es más inteligente por tener más agentes. Si el problema cabe en un agente con buenas herramientas, añadir roles solo aumenta coste, latencia y puntos de fallo.",
            "search": "multiagente roles supervisor debate enjambre coordinación contratos estado responsabilidad especialización",
        },
        {
            "id": "agentm7l3",
            "lnum": 3,
            "title": "Llevar agentes a producción",
            "minutes": 12,
            "lead": "Producción no es el final del proyecto: es donde el agente se encuentra con usuarios reales, datos cambiantes y fallos que nadie imaginó. Operar un agente exige observabilidad, evaluación continua, seguridad y una gobernanza que defina quién decide cuando algo sale mal.",
            "diagram": ("stack", ["Trazas", "Métricas", "Alertas", "Gobernanza"]),
            "caption": "La operación se sostiene en capas: sin trazas no hay diagnóstico; sin métricas no hay alertas; sin gobernanza no hay responsables.",
            "sections": [
                {
                    "h": "Observabilidad y evaluación continua",
                    "p": [
                        "Una traza completa registra la entrada, el contexto, las decisiones, las llamadas a herramientas, las salidas y los errores. Debe permitir reconstruir qué pasó sin depender de la memoria de nadie. También debe respetar la privacidad: no todo el contenido se guarda igual ni durante el mismo tiempo.",
                        "Las métricas convierten trazas en señales: tasa de éxito, pasos por tarea, coste, latencia, escalados, errores por herramienta y satisfacción. Las alertas se activan cuando una señal se sale de lo esperado, pero necesitan umbrales calibrados. Una alerta que salta cada hora deja de mirarse; una que nunca salta no protege.",
                        "La evaluación continua usa tráfico real y casos de regresión. Los fallos nuevos se convierten en casos de prueba; los cambios se validan antes de desplegar. El ciclo no termina nunca porque el mundo cambia: nuevas herramientas, nuevos usuarios, nuevas políticas. Un agente sin evaluación continua es una caja negra que envejece.",
                    ],
                },
                {
                    "h": "Seguridad y uso responsable",
                    "p": [
                        "La seguridad de un agente incluye la inyección de prompts, la exfiltración de datos, las acciones no autorizadas y el uso indebido de herramientas. Un usuario puede pedirle que ignore sus instrucciones; un documento puede contener texto malicioso; una herramienta puede devolver datos envenenados. El sistema debe asumir que el modelo puede ser engañado y proteger las acciones fuera de él.",
                        "Las defensas son capas: permisos en servidor, validación de argumentos, aislamiento de contenido no confiable, límites de acción, revisión humana y registro. Ninguna basta sola. La seguridad no es un filtro al final del prompt; es una propiedad de la arquitectura.",
                        "El uso responsable también incluye transparencia. El usuario debe saber cuándo habla con un agente, qué puede hacer y cómo reclamar. En dominios regulados, además, hay que documentar decisiones, conservar evidencia y permitir auditoría. La confianza pública se gana con prácticas, no con declaraciones.",
                    ],
                },
                {
                    "h": "Gobernanza y equipo humano",
                    "p": [
                        "Un agente en producción necesita dueño, presupuesto y proceso de cambio. ¿Quién aprueba una nueva herramienta?, ¿quién revisa los fallos?, ¿quién decide desactivar una ruta?, ¿cada cuánto se recalibran los umbrales? Sin respuestas, el sistema se degrada aunque el modelo siga siendo el mismo.",
                        "El equipo humano no desaparece: cambia de rol. Pasa de ejecutar tareas a diseñar controles, revisar excepciones y mejorar el sistema. Esa transición necesita formación y tiempo. Un agente que promete eliminar el trabajo humano suele trasladarlo a la revisión de errores, a menudo sin reconocerlo.",
                        "La gobernanza también define qué se mide y qué se publica. Un panel interno de calidad, un registro de incidentes y una revisión periódica convierten la operación en algo aprendible. El objetivo no es un agente perfecto, sino un sistema que falla de forma visible, contenida y corregible.",
                    ],
                },
            ],
            "brief": [
                "Trazas, métricas y alertas convierten la operación en algo diagnosticable",
                "La evaluación continua incorpora tráfico real y casos de regresión",
                "La seguridad se construye con capas fuera del modelo, no solo con instrucciones",
                "La gobernanza asigna dueño, presupuesto, revisión y capacidad de desactivar",
            ],
            "keys": [
                "Registra trazas completas con privacidad y retención definidas.",
                "Calibra alertas con umbrales que el equipo pueda atender.",
                "Convierte cada fallo nuevo en un caso de regresión.",
                "Asume que el modelo puede ser engañado y protege las acciones en servidor.",
                "Asigna dueño y proceso de desactivación antes de lanzar.",
            ],
            "example": "Un agente de compras entra en producción y empieza a crear pedidos duplicados. Las trazas muestran que la herramienta de pago devolvía timeout y el agente reintentaba. El equipo añade idempotencia, una alerta de duplicados y un caso de regresión. También define que cualquier cambio en la herramienta de pago requiere revisión. El incidente se convierte en una mejora permanente.",
            "caution": "Lanzar un agente sin capacidad de desactivarlo es como desplegar un servicio sin interruptor. Define el apagado de emergencia, quién puede usarlo y qué ocurre con las tareas en curso.",
            "search": "producción observabilidad trazas métricas alertas evaluación continua seguridad inyección permisos gobernanza equipo humano desactivar",
        },
    ],
    "quiz": {
        "id": "agentm7q",
        "title": "Cierre del módulo 07",
        "summary": [
            "El aprendizaje operativo cierra el ciclo entre trazas, reflexión y cambios verificados.",
            "La evaluación debe mirar la trayectoria completa y segmentar para no ocultar fallos.",
            "Los sistemas multiagente se justifican por roles realmente distintos y exigen coordinación y responsabilidad.",
            "Producción requiere observabilidad, evaluación continua, seguridad por capas y gobernanza.",
        ],
        "questions": [
            {
                "q": "¿Qué hace que una lección extraída de una traza sea útil?",
                "options": [
                    "Que sea larga y detallada",
                    "Que sea concreta y accionable, con una condición y un cambio verificable",
                    "Que la escriba el modelo sin revisión",
                    "Que se aplique a todos los casos sin excepción",
                ],
                "answer": 1,
                "why": "Las lecciones vagas no cambian el comportamiento; las concretas se pueden probar y medir.",
            },
            {
                "q": "¿Cuándo está justificado un sistema multiagente?",
                "options": [
                    "Siempre que haya presupuesto para más llamadas",
                    "Cuando los roles tienen objetivos, herramientas o conocimientos realmente distintos",
                    "Cuando el equipo quiere una arquitectura más impresionante",
                    "Cuando un solo agente falla una vez",
                ],
                "answer": 1,
                "why": "La separación aporta valor cuando reduce la complejidad de cada parte; si los roles son iguales, añade coste sin calidad.",
            },
            {
                "q": "¿Dónde debe residir la defensa contra acciones no autorizadas?",
                "options": [
                    "Solo en el prompt del sistema",
                    "En permisos y validaciones del servidor, además de otras capas",
                    "En la memoria del agente",
                    "En la interfaz de usuario",
                ],
                "answer": 1,
                "why": "El modelo puede ser engañado; la autorización real debe comprobarse fuera de él, en servidor.",
            },
            {
                "q": "¿Qué necesita un agente antes de entrar en producción?",
                "options": [
                    "Un dueño, trazas, alertas y capacidad de desactivación",
                    "El modelo más grande disponible",
                    "Un prompt de mil líneas",
                    "Cien herramientas nuevas",
                ],
                "answer": 0,
                "why": "La operación exige responsabilidad, diagnóstico, señales y un interruptor de emergencia.",
            },
        ],
        "exercises": [
            "Diseña un panel de métricas para un agente concreto: cuatro señales, su umbral y la acción que dispara cada una.",
            "Escribe un caso de regresión a partir de un fallo real o imaginado de un agente.",
            "Decide si un problema de tu equipo necesita un solo agente o varios roles, y justifica la respuesta con criterios de especialización.",
        ],
        "search": "cierre módulo 07 aprendizaje evaluación reflexión multiagente supervisor producción observabilidad seguridad gobernanza",
    },
}
