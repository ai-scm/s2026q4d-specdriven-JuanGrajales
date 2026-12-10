# TDD / BDD / SDD vs AI-DLC
> Parte 2

## TDD
- Parte de **pruebas unitarias**
- Ciclo: prueba → código → refactor
- Audiencia: desarrolladores
- Úsalo en **lógica, algoritmos y refactor**

## BDD
- Parte del **comportamiento**: Dado / Cuando / Entonces
- Negocio, QA y desarrollo hablan el mismo idioma
- Úsalo con **criterios de aceptación** de negocio

## SDD
- Parte de la **especificación**: spec → requisitos → diseño → tareas → código
- La spec es el artefacto principal
- Reduce conjeturas del agente de IA
- Úsalo cuando **la IA escribe el código** y hay ambigüedad

## AI-DLC: idea
- Problema: IA **asistida** o **autónoma** dan resultados subóptimos
- IA como colaboradora; humanos validan
- La IA inicia la conversación: plan → preguntas → validación humana
- Integra **DDD, BDD o TDD** en su núcleo
- Para **sistemas complejos**, no para low-code

## AI-DLC: fases y artefactos
- **Inception** con Mob Elaboration: historias, Units, PRFAQ
- **Construction** con Mob Construction: Domain Design, Logical Design, código y pruebas
- **Operations**: despliegue, observabilidad, anomalías
- Sprints → **Bolts** (horas o días); épicas → **Units**
- Contexto guardado en el repositorio con trazabilidad

## Cuándo usar cuál
- Bug pequeño: **TDD** basta
- Criterios con negocio: **BDD**
- Función ambigua con agente de IA: **SDD**
- Sistema complejo con varios equipos: **AI-DLC**
- Prototipo desechable: **vibe coding**; sistema simple: **low-code**

## Cómo se combinan
- TDD y BDD verifican; SDD especifica
- AI-DLC organiza el ciclo completo
- Inception produce las specs; Construction las prueba
- Riesgo: specs enormes → vuelta a cascada
