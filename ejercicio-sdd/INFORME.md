# Taller SDD — Parte 2: Claude Code (CLI) en VS Code

## 1. Herramienta
**Claude Code**: agente de programación que se usa desde la terminal (CLI), aquí dentro del
terminal integrado de VS Code. VS Code aporta el editor y la vista de archivos; el agente
lee el proyecto, crea y edita archivos, ejecuta comandos y pruebas.
A diferencia de Kiro, no trae un flujo SDD propio: la estructura
spec → requisitos → diseño → tareas se impone con la forma de pedir las cosas y con
documentos `.md` versionados en `specs/`.

## 2. Ejercicio: autenticación `/login` (el mismo caso del video)
| Etapa SDD | Artefacto | Qué hizo la herramienta | Qué hice yo |
|---|---|---|---|
| Spec | `specs/01-spec.md` | Redactó el prompt de comportamiento y restricciones | Definir el problema |
| Requisitos | `specs/02-requirements.md` | Propuso R1–R7, cada uno con su prueba | **Aprobar** (puerta de control) |
| Diseño | `specs/03-design.md` | Eligió FastAPI + scrypt, estructura y tareas T1–T6 | Revisar y aprobar |
| Implementación | `app/`, `tests/` | Escribió pruebas primero (fallaron), luego código | Supervisar |
| Verificación | `pytest` | Ejecutó y corrigió hasta pasar | Leer el resultado |

Resultado: **8/8 pruebas pasan** y cada una apunta a un requisito (R1–R7).
Un tropiezo real: `ModuleNotFoundError: app` al primer intento. Era configuración de
pytest, no del código, y se resolvió con `pytest.ini`.

## 3. Comparación con vibe coding
Pedido único: «crea una página /login para autenticar usuarios con FastAPI» (`vibe/main.py`).
Se evaluó con las **mismas pruebas** del SDD (`vibe/test_vibe_vs_spec.py`): **4 de 8 fallan**.

| Decisión | Vibe | SDD |
|---|---|---|
| Nombres de campos | `username` / `password` | `user` / `pass` (definidos en la spec) |
| Contraseñas | texto plano en el diccionario | salt + scrypt |
| Respuesta de éxito | agrega un `token` falso, no pedido | solo `authenticated: true` |
| Mensaje de error | «Wrong username or password» | mensaje genérico único (no revela qué falló) |
| Pruebas | ninguna | 8, trazables a requisitos |

Limitación honesta: esta versión vibe la escribí yo mismo después de haber redactado la
spec, así que no es una muestra neutral de lo que habría salido sin ella. Las diferencias
de nombres de campos y de formato de error aparecen justamente porque el prompt vibe no
fijó nada. Para una comparación más fuerte, repetir el prompt vibe varias veces en sesiones
limpias y observar la variación (lo que el video llama falta de predictibilidad).

## 4. En qué etapas apoya la herramienta
- **Planificación y requisitos:** alta. Convierte una idea vaga en requisitos verificables.
- **Diseño:** media-alta. Propone alternativas y decisiones, pero hay que revisarlas.
- **Implementación:** alta y rápida, sobre todo con pruebas ya escritas como guía.
- **Pruebas / QA:** alta. Genera casos desde los requisitos y los ejecuta en bucle.
- **Documentación:** buena, porque los `.md` quedan como subproducto del proceso.
- **Despliegue y mantenimiento:** no se probó en este ejercicio.

## 5. Fortalezas y limitaciones
**Fortalezas:** trazabilidad requisito→prueba, menos conjeturas, trabajo reproducible,
encaja con terminal y Git.
**Limitaciones:** exige disciplina (nada obliga a seguir el flujo), las specs pueden crecer
y acercarse a una cascada (el riesgo que menciona el video de Scrum), y la aprobación
humana de requisitos sigue siendo imprescindible.

## 6. Conclusión
La especificación pasó a ser el artefacto principal y el código, una consecuencia
verificable. Para este caso pequeño el SDD añadió pasos, pero evitó decisiones ocultas
(texto plano, token inventado, nombres de campo distintos).

<!-- Añade aquí tu opinión personal sobre la experiencia (qué te sorprendió, qué cambiarías). -->
