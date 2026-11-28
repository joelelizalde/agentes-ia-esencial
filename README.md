# Agentes de IA — Edición esencial en español

Manual de estudio estático (sin build para el lector y sin dependencias en el navegador) para diseñar, construir y operar aplicaciones con agentes: autonomía, arquitectura, experiencia de usuario, habilidades y herramientas, orquestación, conocimiento, memoria, aprendizaje y sistemas multiagente.
Alineado temáticamente con *Building Applications with AI Agents*, de Michael Albada, pero con texto, ejemplos y diagramas originales.

## Qué incluye

- **21 lecciones** en **7 módulos** (3 lecciones y 1 evaluación por módulo), siguiendo el recorrido del libro: fundamentos → diseño → experiencia → habilidades → orquestación → conocimiento y memoria → aprendizaje y operación.
- Lectura continua: botón «Completar y seguir», navegación con ← y →, temario lateral siempre disponible.
- **7 evaluaciones** de 4 preguntas con explicaciones y **21 ejercicios** aplicados.
- Progreso guardado en `localStorage`, glosario con buscador y modo claro/oscuro.
- Buscador global con atajo `⌘K` / `Ctrl+K`.
- **21 diagramas originales** en SVG (flujo, capas, bucle, matriz, curva y barras).
- **68 términos** en el glosario.
- Manual en PDF: `Agentes-IA-Esencial.pdf` (54 páginas, 303 minutos de lectura).
- Tipografías locales (Fraunces + Inter), sin depender de Google Fonts.

## Estructura

```
index.html                      Portada y temario completo
agentm1l1.html … agentm7q.html  21 lecciones y 7 evaluaciones
glosario.html                   Glosario con búsqueda y filtro por letra
progreso.html                   Progreso por módulo
css/curso.css                   Diseño editorial responsive
js/curso.js                     Navegación, progreso, búsqueda y quizzes
assets/fonts/                   Tipografías locales
modulos/m01.py … m07.py         Contenido de cada módulo
contenido.py                    Reúne módulos, metadatos y glosario
build_site.py                   Generador del sitio
build_pdf.py                    Generador del PDF (WeasyPrint)
Agentes-IA-Esencial.pdf
```

## Módulos

1. **Qué es un agente** — del programa a la autonomía, el bucle observar-decidir-actuar y cuándo merece la pena.
2. **Diseñar el sistema** — alcance, actores, arquitectura por capas y compensaciones de diseño.
3. **Experiencia de usuario** — modalidades, confianza, transparencia, control y fallos que preservan la relación.
4. **Habilidades y herramientas** — contratos, selección, esquemas, errores, permisos e integración real.
5. **Orquestación** — planificación, grafos, enrutamiento, paralelismo, reintentos y presupuesto.
6. **Conocimiento y memoria** — RAG, contexto, memoria de trabajo y largo plazo, fuentes y permisos.
7. **Aprender y escalar** — evaluación, reflexión, sistemas multiagente y operación en producción.

## Correspondencia con el libro

| Bloque | Tema | Lección |
|---|---|---|
| 01 | Del programa al agente | `agentm1l1` |
| 02 | El bucle del agente | `agentm1l2` |
| 03 | Cuándo merece la pena un agente | `agentm1l3` |
| 04 | Del caso de uso al alcance | `agentm2l1` |
| 05 | Arquitectura de un sistema agéntico | `agentm2l2` |
| 06 | Decisiones y compensaciones | `agentm2l3` |
| 07 | Interacción y modalidades | `agentm3l1` |
| 08 | Confianza, transparencia y control | `agentm3l2` |
| 09 | Fallos, continuidad y escalado | `agentm3l3` |
| 10 | Qué es una habilidad | `agentm4l1` |
| 11 | Diseñar herramientas para el modelo | `agentm4l2` |
| 12 | Integrar el mundo real | `agentm4l3` |
| 13 | Planificar y descomponer | `agentm5l1` |
| 14 | Enrutar y controlar el flujo | `agentm5l2` |
| 15 | Robustez, coste y latencia | `agentm5l3` |
| 16 | Contexto y recuperación | `agentm6l1` |
| 17 | Memoria de trabajo y de largo plazo | `agentm6l2` |
| 18 | Conocimiento fiable | `agentm6l3` |
| 19 | Aprender del uso | `agentm7l1` |
| 20 | De un agente a muchos | `agentm7l2` |
| 21 | Llevar agentes a producción | `agentm7l3` |

El PDF disponible es la edición Early Release de octubre de 2025: cubre los capítulos 1–8. Los capítulos 9–13 (medición, monitorización, protección, equipo y relación humano-agente) aún no estaban disponibles en el material de origen; algunas de sus ideas se tratan de forma práctica en el módulo 07.

## Regenerar

```bash
python3 build_site.py          # solo el sitio
python3 build_site.py --pdf    # sitio + manual en PDF
```

El PDF se compone con WeasyPrint (probado con 70.x) a partir del mismo contenido y las mismas fuentes.

## Añadir o editar contenido

Cada módulo vive en `modulos/mNN.py` y expone un diccionario `MODULE`:

- `num`, `title`, `sub`
- `lessons`: lista de lecciones con `id`, `lnum`, `title`, `minutes`, `lead`, `diagram`, `caption`, `sections`, `brief`, `keys`, `example`, `caution`, `search`.
- `quiz`: `id`, `title`, `summary`, `questions`, `exercises`, `search`.

Los diagramas se declaran como tuplas: `("flow", [...])`, `("stack", [...])`, `("loop", [...])`, `("matrix", {...})`, `("curve", {...})`, `("latency", {...})` o `("bars", [...])`.
Al cambiar contenido, vuelve a ejecutar `build_site.py --pdf` para regenerar páginas y PDF.

## Atajos

| Tecla | Acción |
|---|---|
| ← / → | Lección anterior / siguiente |
| `C` | Marcar la página actual como completada |
| `/` o `⌘K` | Abrir el buscador |
| `Esc` | Cerrar buscador o menú |
| `?` | Recordatorio de atajos |

## Datos locales

El progreso y el tema se guardan solo en el navegador:

- `agent_progress_v1`
- `agent_theme`

El objeto global del curso es `window.AGENT`. No se envía nada a un servidor.

## Publicar en GitHub Pages

1. Crea un repositorio con el contenido de esta carpeta en la raíz.
2. **Settings → Pages → Deploy from a branch → main → / (root)**.
3. El sitio quedará en `https://<usuario>.github.io/<repositorio>/`.

No subas claves ni tokens al repositorio: el curso es estático y no necesita credenciales.

## Créditos

Manual original de estudio en español, alineado con los temas de *Building Applications with AI Agents*, de Michael Albada (O'Reilly, 2025).
No reproduce el texto ni las figuras del libro. Uso educativo.
