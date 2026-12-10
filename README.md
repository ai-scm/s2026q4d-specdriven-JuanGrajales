# Taller SDD + Metodologías (Parte 1)

Taller del semillero sobre **Spec-Driven Development (SDD)** y el impacto de la IA en las metodologías ágiles.

## Contenido

```
.
├── specDrivenDevelopment.md                   # Resumen del video 1: Spec-Driven Development
├── laIAHaMatadoSCRUM.md                       # Resumen del video 2: La IA ha matado a Scrum
├── NotebookLM Mind Map*.png                   # Mapas guía generados con NotebookLM
├── MapaMental_1_SpecDrivenDevelopment.drawio  # Mapa mental del video 1 (draw.io)
├── MapaMental_2_IA_mato_SCRUM.drawio          # Mapa mental del video 2 (draw.io)
└── ejercicio-sdd/                             # Parte 2: ejercicio práctico con Claude Code
```

## Parte 1: mapas mentales

| Video | Resumen | Mapa mental |
|-------|---------|-------------|
| [Spec Driven Development](https://youtu.be/mViFYTwWvcM) | `specDrivenDevelopment.md` | `MapaMental_1_SpecDrivenDevelopment.drawio` |
| [La IA ha matado a SCRUM](https://www.youtube.com/watch?v=jrTrihcZZlc&t=586s) | `laIAHaMatadoSCRUM.md` | `MapaMental_2_IA_mato_SCRUM.drawio` |

Los `.drawio` se abren en [diagrams.net](https://app.diagrams.net) o con la extensión *Draw.io Integration* de VS Code.
Su estructura es horizontal: el título arriba, las ramas de izquierda a derecha y los puntos de cada rama de arriba a abajo.

## Parte 2: entorno asistido por IA

**Herramienta elegida:** Claude Code (CLI) integrado en VS Code.

El ejercicio implementa la autenticación `POST /login` del video siguiendo el flujo SDD
(spec → requisitos → diseño → tareas → implementación) y lo compara con vibe coding.
Los detalles, resultados y conclusiones están en [`ejercicio-sdd/INFORME.md`](ejercicio-sdd/INFORME.md).

### Ejecutar las pruebas

Requiere Python 3.10 o superior.

```bash
cd ejercicio-sdd
python3 -m venv .venv
.venv/bin/pip install fastapi httpx pytest
.venv/bin/pytest -q            # esperado: 8 passed
```

Para levantar la API (requiere `uvicorn`, que no se instala arriba):

```bash
.venv/bin/pip install uvicorn
.venv/bin/uvicorn app.main:app --reload
```

### Estructura del ejercicio

| Ruta | Descripción |
|------|-------------|
| `ejercicio-sdd/specs/` | Spec, requisitos (R1–R7) y diseño con tareas |
| `ejercicio-sdd/app/` | Implementación (FastAPI + scrypt) |
| `ejercicio-sdd/tests/` | 8 pruebas trazables a los requisitos |
| `ejercicio-sdd/vibe/` | Versión de un solo prompt, para comparar |
| `ejercicio-sdd/INFORME.md` | Informe del taller |

## Recursos

- [Globant: lista de reproducción](https://www.youtube.com/watch?v=mAL-gJgMjmU&list=PLWWBZaul8AhzdsJqTdPI7ffHRsWQOXJcP&index=4)
