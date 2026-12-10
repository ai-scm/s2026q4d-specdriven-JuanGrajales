# Taller SDD + Metodologías

Taller del semillero sobre **Spec-Driven Development (SDD)** y el impacto de la IA en las metodologías de desarrollo.

## Contenido

```
.
├── MapaMental_1_SpecDrivenDevelopment.drawio   # Parte 1: mapa mental del video de SDD
├── MapaMental_2_IA_mato_SCRUM.drawio           # Parte 1: mapa mental del video "La IA ha matado a SCRUM"
├── ejercicio-sdd/                              # Parte 1: exploración de un entorno asistido por IA
├── ResumenParte2_TDD-BDD-SDD_vs_AIDLC.md       # Parte 2: resumen y criterios de uso
├── MapaMental_3_TDD-BDD-SDD_vs_AIDLC.md        # Parte 2: esquema de entrada para el skill
├── MapaMental_3_TDD-BDD-SDD_vs_AIDLC.drawio    # Parte 2: mapa mental generado
├── AI-Driven Development Lifecycle.pdf         # Parte 2: paper AI-DLC (fuente)
├── AI-Driven Development Life Cycle_ ... .pdf  # Parte 2: blog de AWS sobre AI-DLC (fuente)
└── .claude/skills/mapa-mental-drawio/          # Skill que convierte un esquema .md en un .drawio
```

Los `.drawio` se abren en [diagrams.net](https://app.diagrams.net) o con la extensión *Draw.io Integration* de VS Code.
Su estructura es horizontal: el título arriba, las ramas de izquierda a derecha y los puntos de cada rama de arriba a abajo.
Los `.drawio.png` son exportaciones de los mapas de la Parte 1.

## Parte 1

### Mapas mentales

| Video | Mapa mental |
|-------|-------------|
| [Spec Driven Development](https://youtu.be/mViFYTwWvcM) | `MapaMental_1_SpecDrivenDevelopment.drawio` |
| [La IA ha matado a SCRUM](https://www.youtube.com/watch?v=jrTrihcZZlc&t=586s) | `MapaMental_2_IA_mato_SCRUM.drawio` |

### Entorno asistido por IA

**Herramienta elegida:** Claude Code (CLI) integrado en VS Code.

El ejercicio implementa la autenticación `POST /login` del video siguiendo el flujo SDD
(spec → requisitos → diseño → tareas → implementación) y lo compara con vibe coding.
Los detalles, resultados y conclusiones están en [`ejercicio-sdd/INFORME.md`](ejercicio-sdd/INFORME.md).

| Ruta | Descripción |
|------|-------------|
| `ejercicio-sdd/specs/` | Spec, requisitos (R1–R7) y diseño con tareas |
| `ejercicio-sdd/app/` | Implementación (FastAPI + scrypt) |
| `ejercicio-sdd/tests/` | 8 pruebas trazables a los requisitos |
| `ejercicio-sdd/vibe/` | Versión de un solo prompt, para comparar |
| `ejercicio-sdd/INFORME.md` | Informe del taller |

Para ejecutar las pruebas (requiere Python 3.10 o superior):

```bash
cd ejercicio-sdd
python3 -m venv .venv
.venv/bin/pip install fastapi httpx pytest
.venv/bin/pytest -q            # esperado: 8 passed
```

Para levantar la API hay que instalar además `uvicorn`:

```bash
.venv/bin/pip install uvicorn
.venv/bin/uvicorn app.main:app --reload
```

## Parte 2: TDD / BDD / SDD y AI-DLC

Resumen de dos lecturas y criterios para decidir cuándo usar cada alternativa:
[`ResumenParte2_TDD-BDD-SDD_vs_AIDLC.md`](ResumenParte2_TDD-BDD-SDD_vs_AIDLC.md).

- **TDD, BDD y SDD** son técnicas de desarrollo: parten de pruebas, de comportamiento y de especificaciones respectivamente.
- **AI-DLC** (AWS) es un ciclo de vida completo con IA como colaboradora: fases Inception, Construction y Operations, rituales Mob Elaboration y Mob Construction, *Bolts* en lugar de sprints y *Units* en lugar de épicas.
- El resumen incluye una tabla de «cuándo usar cuál» y cómo se combinan.

Fuentes: paper *AI-DLC Method Definition* y blog *Reimagining Software Engineering* de Raja SP (AWS), incluidos como PDF.
Para la lectura «tdd-bdd-sdd» no había enlace; el resumen indica en qué se basó.

### Skill `mapa-mental-drawio`

El mapa de la Parte 2 se generó con un skill propio, definido en [`.claude/skills/mapa-mental-drawio/`](.claude/skills/mapa-mental-drawio/SKILL.md).
Convierte un esquema markdown (`#` título, `##` ramas, `-` puntos, sangría para sub-puntos) en un mapa mental de draw.io:

```bash
python3 .claude/skills/mapa-mental-drawio/generar.py \
  MapaMental_3_TDD-BDD-SDD_vs_AIDLC.md MapaMental_3_TDD-BDD-SDD_vs_AIDLC.drawio
```

| Estilo | Descripción |
|--------|-------------|
| `arbol` (por defecto) | Raíz a la izquierda y ramas hacia la derecha de arriba a abajo; un color por rama y conectores curvos |
| `columnas` | Título arriba y una columna por rama (estilo de los mapas 1 y 2), con `--paleta azul\|verde\|morado\|naranja` |

Las alturas de las cajas son estimadas y se pueden ajustar a mano en draw.io.

## Recursos

- [Globant: lista de reproducción](https://www.youtube.com/watch?v=mAL-gJgMjmU&list=PLWWBZaul8AhzdsJqTdPI7ffHRsWQOXJcP&index=4)
