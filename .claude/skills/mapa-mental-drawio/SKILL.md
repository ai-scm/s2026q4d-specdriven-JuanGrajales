---
name: mapa-mental-drawio
description: Convierte un resumen en markdown (esquema con # título, ## ramas y - puntos) en un mapa mental horizontal de draw.io (.drawio). Úsalo cuando pidan visualizar un resumen como mapa mental en draw.io.
---

# Mapa mental en draw.io desde un esquema markdown

## Formato de entrada
Un archivo `.md` con este esquema:

```
# Título del mapa
> Subtítulo opcional (aparece sobre el título)

## Rama 1
- Punto con **negrita**
- Otro punto

## Rama 2
- ...
```

- `#` = nodo raíz (barra ancha arriba). `##` = ramas (columnas de izquierda a derecha).
- `-` = puntos de la rama, apilados de arriba a abajo y encadenados.
- `**texto**` se convierte en negrita. Líneas que empiezan con `<!--` se ignoran.

## Uso
```bash
python3 .claude/skills/mapa-mental-drawio/generar.py ENTRADA.md SALIDA.drawio [azul|verde|morado|naranja]
```

## Pasos
1. Condensa el resumen en el esquema anterior (máx. ~6 ramas, ~5 puntos por rama, frases cortas).
2. Ejecuta el script y verifica que informe el número de ramas y nodos.
3. Dile al usuario que abra el `.drawio` en diagrams.net o en VS Code (extensión Draw.io Integration)
   y que las alturas de las cajas son estimadas: puede ajustarlas a mano.
