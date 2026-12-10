#!/usr/bin/env python3
"""Genera un mapa mental horizontal de draw.io desde un esquema markdown."""
import html, math, re, sys

PALETAS = {  # oscuro, cabecera, borde cabecera, hoja, borde hoja
    "azul": ("#1e3a8a", "#dbeafe", "#2563eb", "#ffffff", "#93c5fd"),
    "verde": ("#065f46", "#d1fae5", "#059669", "#ffffff", "#6ee7b7"),
    "morado": ("#4c1d95", "#ede9fe", "#7c3aed", "#ffffff", "#c4b5fd"),
    "naranja": ("#9a3412", "#ffedd5", "#ea580c", "#ffffff", "#fdba74"),
}
W, G = 205, 14


def inline(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(t, quote=False))


def parse(path):
    title, sub, branches = "", "", []
    for raw in open(path, encoding="utf-8"):
        l = raw.rstrip()
        if not l.strip() or l.startswith("<!--"):
            continue
        if l.startswith("## "):
            branches.append((l[3:].strip(), []))
        elif l.startswith("# "):
            title = l[2:].strip()
        elif l.startswith(">"):
            sub = l[1:].strip()
        elif re.match(r"\s*[-*] ", l) and branches:
            branches[-1][1].append(re.sub(r"^\s*[-*] ", "", l))
    if not title or not branches:
        sys.exit("El esquema necesita un '# título' y al menos una '## rama'.")
    return title, sub, branches


def main(src, out, color="azul"):
    dark, head, hs, lf, ls = PALETAS[color]
    title, sub, branches = parse(src)
    cells, n = [], [10]

    def nid():
        n[0] += 1
        return f"v{n[0]}"

    def style(fill, stroke, fc, fs, arc, al="center"):
        return (f"rounded=1;arcSize={arc};whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};"
                f"fontColor={fc};fontSize={fs};align={al};spacingLeft=8;spacingRight=8;fontFamily=Helvetica;")

    def vertex(i, val, st, x, y, w, h):
        v = html.escape(val, quote=True)
        cells.append(f'<mxCell id="{i}" parent="1" style="{st}" value="{v}" vertex="1">'
                     f'<mxGeometry height="{h}" width="{w}" x="{x}" y="{y}" as="geometry"/></mxCell>')

    def edge(a, b, color, wd, orth):
        es = "edgeStyle=orthogonalEdgeStyle;" if orth else "edgeStyle=none;"
        cells.append(f'<mxCell id="{nid()}" edge="1" parent="1" source="{a}" style="{es}rounded=1;endArrow=none;'
                     f'html=1;strokeWidth={wd};strokeColor={color};exitX=0.5;exitY=1;entryX=0.5;entryY=0;" target="{b}">'
                     f'<mxGeometry relative="1" as="geometry"/></mxCell>')

    total = len(branches) * W + (len(branches) - 1) * G
    rid = nid()
    head_txt = (f"{html.escape(sub, quote=False)}<br>" if sub else "") + f"<b>{html.escape(title, quote=False)}</b>"
    vertex(rid, head_txt, style(dark, dark, "#ffffff", 16, 30), 0, 130, total, 70)
    count = 1
    for k, (bt, kids) in enumerate(branches):
        x = k * (W + G)
        bid = nid()
        vertex(bid, f"<b>{html.escape(bt, quote=False)}</b>", style(head, hs, "#0f172a", 13, 30), x, 270, W, 44)
        edge(rid, bid, dark, 3, True)
        prev, y = bid, 342
        for t in kids:
            plain = re.sub(r"\*\*", "", t)
            h = max(40, math.ceil(len(plain) / 30) * 16 + 16)
            lid = nid()
            vertex(lid, inline(t), style(lf, ls, "#0f172a", 12, 12, "left"), x, y, W, h)
            edge(prev, lid, hs, 1.5, False)
            prev, y = lid, y + h + 22
            count += 1
        count += 1
    xml = ('<mxfile host="Electron"><diagram id="mapa" name="Mapa mental"><mxGraphModel dx="2000" dy="1200" '
           'grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1" '
           'pageWidth="827" pageHeight="1169" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>\n'
           + "\n".join(cells) + "\n</root></mxGraphModel></diagram></mxfile>")
    open(out, "w", encoding="utf-8").write(xml)
    print(f"OK: {out} ({len(branches)} ramas, {count} nodos)")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("Uso: generar.py ENTRADA.md SALIDA.drawio [azul|verde|morado|naranja]")
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "azul")
