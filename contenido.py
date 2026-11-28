"""Contenido del curso «Agentes de IA · Edición esencial».

Cada módulo vive en modulos/mNN.py y expone un diccionario MODULE.
Este archivo los reúne y añade los metadatos del curso y el glosario.
"""

from modulos import m01, m02, m03, m04, m05, m06, m07

MODULES = [
    m01.MODULE,
    m02.MODULE,
    m03.MODULE,
    m04.MODULE,
    m05.MODULE,
    m06.MODULE,
    m07.MODULE,
]

COURSE = {
    "title": "Agentes de IA",
    "brand": "AGENT",
    "subtitle": "Diseñar, construir y operar sistemas que actúan · Edición esencial",
    "tagline": "Del prompt al sistema que actúa",
    "description": (
        "Edición esencial en español de «Building Applications with AI Agents», de Michael Albada: "
        "fundamentos de autonomía, diseño de sistemas, experiencia de usuario, habilidades y herramientas, "
        "orquestación, conocimiento y memoria, aprendizaje y sistemas multiagente, con texto y diagramas originales."
    ),
    "book": "Building Applications with AI Agents",
    "author": "Michael Albada",
    "pdf": "Agentes-IA-Esencial.pdf",
    "year": "2025",
}

# Glosario: (término, definición breve, id de lección donde se desarrolla)
GLOSARIO = [
    ("Acción", "Operación concreta que un agente ejecuta sobre el mundo: consultar, escribir, enviar o modificar algo.", "agentm1l1"),
    ("Agente", "Sistema de software que interpreta un objetivo, decide pasos y actúa con herramientas, con cierto grado de autonomía.", "agentm1l1"),
    ("Agente supervisor", "Agente que reparte trabajo, revisa resultados y coordina a otros agentes sin ejecutar toda la tarea por sí mismo.", "agentm7l2"),
    ("Alucinación", "Afirmación plausible pero no respaldada por los datos o las fuentes disponibles.", "agentm6l3"),
    ("Aprobación humana", "Pausa deliberada en la que una persona autoriza una acción sensible antes de que el agente la ejecute.", "agentm3l2"),
    ("Arquitectura de referencia", "Esquema estable de componentes y responsabilidades que sirve para comparar diseños concretos.", "agentm2l2"),
    ("Asíncrono", "Modo de operación en el que el agente trabaja en segundo plano y avisa cuando termina, sin bloquear al usuario.", "agentm3l1"),
    ("Autonomía", "Margen de decisión que se concede al agente para elegir pasos y acciones sin aprobación continua.", "agentm1l1"),
    ("Bucle del agente", "Ciclo de observar, decidir, actuar y comprobar que se repite hasta cumplir el objetivo o agotar el presupuesto.", "agentm1l2"),
    ("Cadena de herramientas", "Secuencia de llamadas donde la salida de una herramienta alimenta la siguiente.", "agentm4l2"),
    ("Capacidad", "Aquello que el sistema puede hacer de extremo a extremo, expresado en términos del usuario y no del modelo.", "agentm2l1"),
    ("Chunking", "División de documentos en fragmentos manejables antes de indexarlos y recuperarlos.", "agentm6l1"),
    ("Cita", "Referencia explícita al fragmento o fuente que respalda una afirmación del agente.", "agentm6l3"),
    ("Compensación", "Decisión de diseño que gana en una dimensión y pierde en otra, como velocidad frente a precisión.", "agentm2l3"),
    ("Confianza", "Disposición del usuario a delegar tareas porque entiende qué hace el agente y qué garantías ofrece.", "agentm3l2"),
    ("Construir o comprar", "Elección entre desarrollar una capacidad propia o integrar un servicio, modelo o plataforma existente.", "agentm2l3"),
    ("Contexto", "Información que el agente tiene disponible en un momento dado: instrucciones, historial, datos y resultados de herramientas.", "agentm6l1"),
    ("Contrato de herramienta", "Definición explícita de entradas, salidas, errores, permisos y efectos de una herramienta.", "agentm4l1"),
    ("Control de acceso", "Reglas que determinan qué datos y acciones puede usar cada agente o cada usuario.", "agentm4l3"),
    ("Coste por tarea", "Gasto medio de tokens, herramientas e infraestructura necesario para completar una tarea.", "agentm5l3"),
    ("Descomposición", "División de un objetivo complejo en pasos más pequeños y verificables.", "agentm5l1"),
    ("Deshacer", "Posibilidad de revertir una acción del agente o restaurar el estado anterior.", "agentm3l2"),
    ("Enrutamiento", "Asignación de cada petición al flujo, modelo o agente más adecuado según intención y riesgo.", "agentm5l2"),
    ("Error recuperable", "Fallo que el agente puede corregir con información adicional, otro intento o una herramienta alternativa.", "agentm5l3"),
    ("Escalado a humano", "Transferencia controlada de una tarea a una persona cuando el agente no puede resolverla con garantías.", "agentm3l3"),
    ("Estado", "Información persistente que permite al agente continuar una tarea entre pasos, turnos o sesiones.", "agentm6l2"),
    ("Evaluación", "Medición sistemática de si el agente logra la tarea con calidad, seguridad y coste aceptables.", "agentm7l1"),
    ("Experiencia de usuario", "Conjunto de interacciones, expectativas y señales que rodean el uso del agente.", "agentm3l1"),
    ("Fallback", "Respuesta o ruta alternativa que se activa cuando el camino principal falla.", "agentm3l3"),
    ("Feedback", "Señal del usuario, del entorno o de un evaluador que indica si el resultado fue correcto o útil.", "agentm7l1"),
    ("Grafo de estados", "Representación de un flujo agéntico como nodos y transiciones explícitas.", "agentm5l2"),
    ("Guardrail", "Restricción que limita entradas, salidas o acciones para reducir riesgos conocidos.", "agentm3l2"),
    ("Herramienta", "Función, API o interfaz que el agente puede invocar para obtener datos o producir efectos.", "agentm4l1"),
    ("Habilidad", "Capacidad empaquetada con instrucciones, herramientas y criterios de éxito que el agente puede reutilizar.", "agentm4l1"),
    ("Idempotencia", "Propiedad de una operación que produce el mismo resultado aunque se ejecute varias veces.", "agentm4l3"),
    ("Interrupción", "Mecanismo para detener o pausar un agente durante la ejecución y recuperar el control.", "agentm5l3"),
    ("Inyección de prompts", "Ataque que introduce instrucciones maliciosas en datos o mensajes para desviar el comportamiento del agente.", "agentm7l3"),
    ("Latencia", "Tiempo que transcurre entre la petición del usuario y la respuesta o acción observable.", "agentm5l3"),
    ("Límite de pasos", "Número máximo de iteraciones o llamadas que se permiten antes de detener el agente.", "agentm5l1"),
    ("Llamada a funciones", "Mecanismo por el que un modelo solicita ejecutar una función con argumentos estructurados.", "agentm4l2"),
    ("Memoria", "Mecanismo que conserva información relevante para usarla en decisiones posteriores.", "agentm6l2"),
    ("Memoria de trabajo", "Información temporal que el agente mantiene durante la tarea actual.", "agentm6l2"),
    ("Memoria de largo plazo", "Conocimiento que persiste entre sesiones, como preferencias, historial o aprendizajes.", "agentm6l2"),
    ("MCP", "Protocolo abierto para conectar modelos y agentes con herramientas y fuentes de datos de forma estandarizada.", "agentm4l3"),
    ("Métrica", "Valor observable que resume un aspecto del comportamiento del agente.", "agentm7l1"),
    ("Multiagente", "Sistema en el que varios agentes especializados colaboran, compiten o se coordinan.", "agentm7l2"),
    ("Observabilidad", "Capacidad de reconstruir qué hizo el agente, con qué datos, en cuánto tiempo y con qué resultado.", "agentm7l3"),
    ("Olvido", "Eliminación selectiva de información para proteger privacidad, reducir ruido o cumplir políticas.", "agentm6l2"),
    ("Orquestación", "Coordinación de pasos, herramientas, modelos y agentes para cumplir un objetivo.", "agentm5l1"),
    ("Permiso", "Autorización concreta para que el agente lea un dato o ejecute una acción.", "agentm4l3"),
    ("Planificación", "Construcción de una secuencia de acciones orientada a un objetivo, antes o durante la ejecución.", "agentm5l1"),
    ("Plugin", "Extensión que añade capacidades a una plataforma o agente mediante una interfaz común.", "agentm4l3"),
    ("Política", "Regla organizativa que define qué puede hacer el agente, en qué condiciones y con qué supervisión.", "agentm7l3"),
    ("Presupuesto", "Cupo de pasos, tiempo, tokens o dinero que limita el esfuerzo de una tarea.", "agentm5l3"),
    ("Prompt del sistema", "Instrucción base que define rol, objetivos, límites y estilo del agente.", "agentm2l2"),
    ("RAG", "Generación aumentada por recuperación: buscar datos relevantes y usarlos como contexto antes de responder.", "agentm6l1"),
    ("Razonamiento", "Proceso de interpretar la situación, sopesar opciones y justificar el siguiente paso.", "agentm1l2"),
    ("Reflexión", "Revisión posterior de una trayectoria para extraer lecciones que mejoren intentos futuros.", "agentm7l1"),
    ("Reintento", "Nuevo intento de una operación tras un fallo, idealmente con espera y condiciones distintas.", "agentm5l3"),
    ("Replanificación", "Actualización del plan cuando una acción falla o aparece información nueva.", "agentm5l1"),
    ("Respuesta fundamentada", "Respuesta cuyas afirmaciones se apoyan en evidencia recuperada y verificable.", "agentm6l3"),
    ("Rol", "Papel que define responsabilidades, herramientas y límites de un agente dentro de un sistema.", "agentm7l2"),
    ("Sandbox", "Entorno aislado donde el agente puede ejecutar código o acciones sin afectar sistemas reales.", "agentm4l3"),
    ("Seguridad", "Conjunto de medidas que impiden usos dañinos, filtraciones y acciones no autorizadas.", "agentm7l3"),
    ("Selección de herramientas", "Elección de la herramienta adecuada entre varias posibles para el paso actual.", "agentm4l2"),
    ("Simulación", "Reproducción controlada de escenarios para probar al agente antes de exponerlo a usuarios reales.", "agentm7l1"),
    ("Traza", "Registro completo de una ejecución: entrada, pasos, herramientas, contexto, salida y errores.", "agentm7l3"),
    ("Ventana de contexto", "Cantidad máxima de información que el modelo puede considerar en una sola llamada.", "agentm6l1"),
]
