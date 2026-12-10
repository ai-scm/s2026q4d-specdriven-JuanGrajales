---
name: mapa-mental-drawio
description: Convierte un resumen en markdown (esquema con # título, ## ramas y - puntos, con sub-puntos por sangría) en un mapa mental de draw.io (.drawio), con estilo de árbol multicolor o de columnas. Úsalo cuando pidan visualizar un resumen como mapa mental en draw.io.
---

# Mapa mental en draw.io desde un esquema markdown

## Formato de entrada
```
# Título del mapa
> Subtítulo opcional (aparece sobre el título)

## 🧪 Rama 1
- Punto con **negrita**
  - Sub-punto (sangría de 2 espacios)
- Otro punto

## Rama 2
- ...
```

- `#` = raíz. `##` = ramas. `-` = puntos; la sangría crea sub-puntos (cualquier profundidad).
- `**texto**` = negrita. Los emojis en cualquier texto funcionan. Las líneas `<!--` se ignoran.

## Estilos
| Estilo | Cómo se ve |
|---|---|
| `arbol` (por defecto) | Raíz oscura a la izquierda; ramas en una columna a su derecha, de arriba a abajo; puntos y sub-puntos hacia la derecha. **Un color por rama** (8 colores que rotan), conectores curvos del color de la rama, caja de rama rellena y puntos en tono claro. |
| `columnas` | Título ancho arriba y una columna por rama con los puntos encadenados hacia abajo (un solo color; `--paleta azul\|verde\|morado\|naranja`). |

## Uso
```bash
python3 .claude/skills/mapa-mental-drawio/generar.py ENTRADA.md SALIDA.drawio
python3 .claude/skills/mapa-mental-drawio/generar.py ENTRADA.md SALIDA.drawio --estilo columnas --paleta verde
```

## Pasos
1. Condensa el resumen en el esquema (idealmente 4–8 ramas, 3–5 puntos por rama, frases cortas; usa sub-puntos para detalle).
2. Ejecuta el script y verifica que informe el número de ramas y elementos.
3. Indica al usuario que abra el `.drawio` en diagrams.net o en VS Code (extensión Draw.io Integration).
   Las alturas de las cajas son estimadas: puede ajustarlas a mano.
