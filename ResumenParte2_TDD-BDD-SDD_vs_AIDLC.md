# Taller SDD + Metodologías (Parte 2): TDD / BDD / SDD vs AI-DLC

## Fuentes
- **AI-DLC (paper):** Raja SP, *AI-Driven Development Lifecycle (AI-DLC) Method Definition*, AWS, 8 páginas → `AI-Driven Development Lifecycle.pdf`.
- **AI-DLC (blog):** Raja SP, *AI-Driven Development Life Cycle: Reimagining Software Engineering*, AWS DevOps & Developer Productivity Blog, 31 jul 2025 → `AI-Driven Development Life Cycle_ Reimagining ... .pdf`.
- **TDD, BDD y SDD:** el enunciado no traía enlace para esta lectura. Usé el video de SDD de la Parte 1 (compara desarrollo tradicional, TDD y SDD), las definiciones estándar de TDD y BDD, y lo que el propio paper dice sobre TDD, BDD y DDD. Si tu profe dio un documento concreto, conviene contrastarlo.
- No vi el video de AWS (intro de AI-DLC), solo los dos documentos escritos.

## 1. TDD, BDD y SDD (técnicas de desarrollo)
| | TDD | BDD | SDD |
|---|---|---|---|
| Parte de | Pruebas unitarias | Comportamiento esperado (Dado/Cuando/Entonces) | Especificación y requisitos |
| Orden | Prueba → código → refactor | Escenario → prueba → código | Spec → requisitos → diseño → tareas → código |
| Pregunta que responde | ¿Este código hace lo que programé? | ¿El sistema se comporta como el negocio espera? | ¿Qué debe construirse, con precisión suficiente para que un agente de IA lo haga? |
| Audiencia | Desarrolladores | Negocio, QA y desarrollo | Humanos y agentes de IA |
| Artefacto central | Suite de pruebas | Escenarios legibles | Documentos de requisitos y diseño |

El video de la Parte 1 describe el SDD como una evolución «con esteroides» de TDD y BDD. En el ejercicio de `/login` se ve así: cada requisito (R1–R7) tiene una prueba asociada, es decir, la spec genera las pruebas.

## 2. AI-DLC (un ciclo de vida completo)

### Problema que plantea
Hoy la IA se usa de dos maneras, y según el blog ambas dan resultados «subóptimos» en velocidad y calidad:
- **AI-assisted:** la IA mejora tareas puntuales (documentación, autocompletado, pruebas) y el desarrollador hace el trabajo intelectual.
- **AI-autonomous:** se espera que la IA genere aplicaciones completas sin intervención humana.

Los métodos actuales (SDLC, Scrum) se diseñaron para procesos humanos largos: sprints de **4 a 6 semanas** en la era pre-IA, con rituales como dailies y retrospectivas. Adaptar la IA a ellos la limita. El paper lo resume así: «necesitamos automóviles, no caballos de carreta más rápidos».

### Idea central
- **Ejecución con IA y supervisión humana:** la IA crea planes detallados, pide aclaraciones y deja las decisiones críticas a los humanos, que son quienes tienen el contexto de negocio.
- **Colaboración dinámica del equipo:** mientras la IA hace lo rutinario, el equipo trabaja junto en tiempo real.
- **Conversación invertida:** la IA inicia y dirige la conversación; los humanos aprueban, eligen y validan (analogía del paper: Google Maps, donde los humanos ponen el destino y el sistema propone el camino).
- **Patrón repetido en cada actividad:** la IA propone un plan, hace preguntas de contexto e implementa solo tras la validación humana. El paper compara la validación humana con una *loss function* que corrige errores antes de que se propaguen.

### 10 principios del paper
1. Reimaginar en lugar de adaptar (retrofit).
2. Invertir la dirección de la conversación.
3. Integrar técnicas de diseño en el núcleo (DDD, BDD o TDD).
4. Alinearse con la capacidad real de la IA (ni autónoma ni solo asistente).
5. Orientado a sistemas complejos; los simples son para low-code/no-code.
6. Conservar lo que favorece la simbiosis con humanos (historias de usuario, Risk Register).
7. Facilitar la transición con terminología familiar (Sprints → Bolts).
8. Simplificar responsabilidades: los desarrolladores superan los silos (infra, front, back, DevOps, seguridad); siguen existiendo Product Owner y desarrolladores.
9. Minimizar etapas y maximizar el flujo, con validación humana en los puntos críticos.
10. Sin flujos rígidos: la IA recomienda un plan de nivel 1 según el caso (proyecto nuevo, refactor, bug fix) y los humanos lo ajustan; se repite en niveles inferiores.

### Artefactos y vocabulario
| Término | Qué es | Equivalente clásico |
|---|---|---|
| **Intent** | Enunciado de alto nivel de lo que se quiere lograr | Objetivo / feature |
| **Unit** | Bloque cohesivo y poco acoplado derivado de un Intent | Épica / subdominio DDD |
| **Bolt** | Iteración mínima, medida en horas o días | Sprint |
| **Domain Design** | Modelo de lógica de negocio, independiente de la infraestructura (agregados, entidades, eventos) | |
| **Logical Design** | Domain Design + requisitos no funcionales y patrones (CQRS, Circuit Breaker); la IA genera ADRs | |
| **Deployment Units** | Código empaquetado, configuración e infraestructura, ya probados | |

### Fases y rituales
- **Inception → Mob Elaboration:** el equipo en una sala con pantalla compartida. La IA propone historias, criterios de aceptación y Units; Product Owner, desarrolladores y QA los refinan. Salidas: PRFAQ, historias, requisitos no funcionales, riesgos, criterios de medición y Bolts sugeridos. Según el paper condensa semanas o meses de trabajo secuencial en pocas horas.
- **Construction → Mob Construction:** Domain Design, Logical Design, código y pruebas, con validación humana en cada paso. En brown-field, primero la IA «eleva» el código existente a modelos estáticos y dinámicos.
- **Operations:** despliegue, observabilidad (métricas, logs, trazas), detección de anomalías y propuesta de acciones, con los desarrolladores como validadores.
- **Memoria de contexto:** todos los artefactos se guardan en el repositorio y están enlazados para tener trazabilidad hacia adelante y hacia atrás.

### Relación con TDD, BDD y DDD (lo que dice el paper)
El paper critica que Scrum y Kanban dejan fuera las técnicas de diseño y las dejan a elección del equipo, y estima en **2,41 billones de dólares** el costo de problemas de calidad de software en EE. UU. en 2022. Por eso AI-DLC las integra en su núcleo y habla de **«sabores» de AI-DLC** para equipos que siguen **DDD, BDD o TDD**. El paper desarrolla solo el sabor DDD.

### Adopción
Aprender practicando los rituales (AWS ofrece «AI-DLC Unicorn Gym») y embebiendo el método en herramientas de experiencia de desarrollador. El Apéndice A trae prompts de ejemplo: la IA planifica en un `.md` con casillas, el humano aprueba y la IA ejecuta paso a paso, guardando todo en `aidlc-docs/`.

### Qué cifras hay y qué no
Los dos documentos hablan de beneficios cualitativos (velocidad, innovación, calidad, respuesta al mercado, experiencia del desarrollador) y de ciclos en «horas o días», pero **no incluyen mediciones de productividad**. El único dato numérico del paper es el de 2,41 billones. Son documentos de AWS, no una evaluación independiente.

## 3. ¿Cuándo usar cada una?
| Situación | Mejor opción | Por qué |
|---|---|---|
| Lógica con reglas o algoritmos, librerías, refactorizar con seguridad | **TDD** | Las pruebas rápidas dan red de seguridad y guían el diseño |
| Funcionalidad con reglas de negocio donde negocio y QA deben acordar criterios de aceptación | **BDD** | Los escenarios son un lenguaje común legible para todos |
| Un agente de IA escribe el código y la petición es ambigua o admite varias soluciones | **SDD** | La spec reduce conjeturas y da trazabilidad requisito → prueba |
| Sistema complejo con varios equipos, donde se quiere cambiar la forma de trabajar con la IA como colaboradora | **AI-DLC** | Define fases, rituales, roles y artefactos de extremo a extremo |
| Prototipo desechable para validar una idea | Vibe coding | Velocidad; el video de Scrum lo llama «carril rápido» |
| Sistema simple que puede hacer un perfil no desarrollador | Low-code/no-code | El propio paper deja fuera de AI-DLC los sistemas simples |
| Corrección pequeña de un bug | TDD basta | AI-DLC no obliga a recorrer todas las etapas (principio 10) |

**Criterios de decisión:** complejidad del sistema, tamaño del equipo, quién escribe el código (persona o agente), nivel de ambigüedad y si hace falta acuerdo con negocio.

## 4. Cómo se relacionan
No compiten al mismo nivel. TDD y BDD son técnicas para definir y verificar comportamiento; SDD es la técnica de especificar para que la IA construya; AI-DLC es el ciclo de vida que organiza al equipo alrededor de todo eso, y el propio paper prevé versiones suyas basadas en BDD o TDD. En la práctica se combinan: las historias, Units y requisitos de Inception hacen de specs, y las pruebas verifican Construction.

Mi ejercicio de `/login` es una versión pequeña de esta idea: la spec y los requisitos se aprueban antes de generar código, y el agente trabaja con un plan por pasos que yo valido, igual que el Apéndice A del paper. Lo que el ejercicio no cubre es lo que AI-DLC añade: rituales en grupo (mob), Domain Design, Operations y trabajo en equipo.

Un riesgo que señala el video de Scrum es volver a la cascada si las specs crecen demasiado. AI-DLC lo mitiga con Bolts cortos y un flujo adaptativo.

## 5. Conclusión
Elegiría la técnica según el tamaño y la ambigüedad del trabajo, y el ciclo de vida según la complejidad del sistema y cómo quiera organizarse el equipo. Este criterio es mi lectura de los documentos, no una regla de los autores.
