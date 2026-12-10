#!/usr/bin/env python3
"""Genera un mapa mental de draw.io desde un esquema markdown.

Estilos:
  arbol     (por defecto) raíz a la izquierda, ramas a la derecha de arriba a abajo,
            un color por rama, conectores curvos, sub-puntos anidados.
  columnas  título arriba y una columna por rama (estilo anterior).
"""
import argparse
import html
import math
import re
import sys
import textwrap

# ---------------------------------------------------------------- parseo
def parse(path):
    """Devuelve (titulo, subtitulo, ramas). Cada nodo: {'t': texto, 'k': [hijos]}."""
    title, sub, branches, stack = "", "", [], []
    for raw in open(path, encoding="utf-8"):
        l = raw.rstrip()
        if not l.strip() or l.lstrip().startswith("<!--"):
            continue
        if l.startswith("## "):
            node = {"t": l[3:].strip(), "k": []}
            branches.append(node)
            stack = [(-1, node)]
        elif l.startswith("# "):
            title = l[2:].strip()
        elif l.startswith(">"):
            sub = l[1:].strip()
        else:
            m = re.match(r"^(\s*)[-*] (.*)$", l)
            if m and stack:
                indent = len(m.group(1).replace("\t", "  "))
                node = {"t": m.group(2).strip(), "k": []}
                while len(stack) > 1 and stack[-1][0] >= indent:
                    stack.pop()
                stack[-1][1]["k"].append(node)
                stack.append((indent, node))
    if not title or not branches:
        sys.exit("El esquema necesita un '# título' y al menos una '## rama'.")
    return title, sub, branches


def inline(t):
    """Escapa HTML y convierte **negrita**."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(t, quote=False))


def plain(t):
    return re.sub(r"\*\*", "", t)


# ---------------------------------------------------------------- salida común
class Lienzo:
    def __init__(self):
        self.cells, self.n = [], 10

    def nid(self):
        self.n += 1
        return f"v{self.n}"

    def vertex(self, val_html, style, x, y, w, h):
        i = self.nid()
        v = html.escape(val_html, quote=True)
        self.cells.append(
            f'<mxCell id="{i}" parent="1" style="{style}" value="{v}" vertex="1">'
            f'<mxGeometry height="{round(h)}" width="{round(w)}" x="{round(x)}" y="{round(y)}" as="geometry"/></mxCell>')
        return i

    def edge(self, a, b, style):
        self.cells.append(
            f'<mxCell id="{self.nid()}" edge="1" parent="1" source="{a}" style="{style}" target="{b}">'
            f'<mxGeometry relative="1" as="geometry"/></mxCell>')

    def guardar(self, out, nombre):
        xml = (f'<mxfile host="Electron"><diagram id="mapa" name="{html.escape(nombre, quote=True)}">'
               '<mxGraphModel dx="2000" dy="1200" grid="0" gridSize="10" guides="1" tooltips="1" connect="1" '
               'arrows="1" fold="1" page="0" pageScale="1" pageWidth="827" pageHeight="1169" math="0" shadow="0">'
               '<root><mxCell id="0"/><mxCell id="1" parent="0"/>\n' + "\n".join(self.cells) +
               "\n</root></mxGraphModel></diagram></mxfile>")
        open(out, "w", encoding="utf-8").write(xml)


def alto_texto(texto, ancho, fs, lh):
    """Alto estimado de una caja con ese texto (ancho en px, fuente fs)."""
    cpl = max(8, int((ancho - 24) / (fs * 0.55)))
    lineas = sum(max(1, len(textwrap.wrap(p, cpl))) for p in plain(texto).split("\n"))
    return lineas, lineas * lh + 16


# ---------------------------------------------------------------- estilo ARBOL
RAMAS = [  # (color fuerte, tinte claro, texto oscuro)
    ("#2563eb", "#dbeafe", "#1e3a8a"),
    ("#059669", "#d1fae5", "#065f46"),
    ("#7c3aed", "#ede9fe", "#4c1d95"),
    ("#ea580c", "#ffedd5", "#9a3412"),
    ("#db2777", "#fce7f3", "#9d174d"),
    ("#0891b2", "#cffafe", "#155e75"),
    ("#ca8a04", "#fef9c3", "#854d0e"),
    ("#65a30d", "#ecfccb", "#3f6212"),
]
ANCHOS = [270, 230, 310, 290, 270, 250]   # por profundidad: raíz, rama, punto, sub-punto...
SEP_X, GAP_HOJA, GAP_GRUPO = 70, 10, 30


def estilo_arbol(title, sub, branches, out):
    L = Lienzo()
    anc = lambda d: ANCHOS[min(d, len(ANCHOS) - 1)]
    xs = [40]
    for d in range(1, 8):
        xs.append(xs[-1] + anc(d - 1) + SEP_X)

    def medir(nodo, d):
        fs = 15 if d == 1 else 13
        _, h = alto_texto(nodo["t"], anc(d), fs, 20 if d == 1 else 17)
        nodo["h"] = max(h, 46 if d == 1 else 34)
        for k in nodo["k"]:
            medir(k, d + 1)
        hijos = sum(k["sub"] for k in nodo["k"]) + GAP_HOJA * max(0, len(nodo["k"]) - 1)
        nodo["sub"] = max(nodo["h"], hijos)

    def colocar(nodo, d, top):
        nodo["d"], nodo["yc"] = d, top + nodo["sub"] / 2
        hijos = sum(k["sub"] for k in nodo["k"]) + GAP_HOJA * max(0, len(nodo["k"]) - 1)
        y = top + (nodo["sub"] - hijos) / 2
        for k in nodo["k"]:
            colocar(k, d + 1, y)
            y += k["sub"] + GAP_HOJA

    top = 30
    for r in branches:
        medir(r, 1)
        colocar(r, 1, top)
        top += r["sub"] + GAP_GRUPO
    total = top - GAP_GRUPO + 30

    # raíz
    rh = max(110, alto_texto(title, anc(0), 20, 26)[1] + (28 if sub else 0))
    rtxt = (f'<font style="font-size:12px">{html.escape(sub, quote=False)}</font><br>' if sub else "") \
        + f'<b>{html.escape(title, quote=False)}</b>'
    rid = L.vertex(rtxt, "rounded=1;arcSize=30;whiteSpace=wrap;html=1;fillColor=#0f172a;strokeColor=#0f172a;"
                   "fontColor=#ffffff;fontSize=20;align=center;fontFamily=Helvetica;shadow=1;",
                   xs[0], total / 2 - rh / 2, anc(0), rh)

    def pintar(nodo, d, padre, color):
        fuerte, tinte, oscuro = color
        x, y, w, h = xs[d], nodo["yc"] - nodo["h"] / 2, anc(d), nodo["h"]
        if d == 1:
            st = (f"rounded=1;arcSize=40;whiteSpace=wrap;html=1;fillColor={fuerte};strokeColor={fuerte};"
                  "fontColor=#ffffff;fontSize=15;fontStyle=1;align=center;fontFamily=Helvetica;shadow=1;")
            edge_w = 4
        else:
            fill = tinte if d == 2 else "#ffffff"
            st = (f"rounded=1;arcSize=25;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={fuerte};"
                  f"fontColor={oscuro if d == 2 else '#0f172a'};fontSize=13;align=left;spacingLeft=10;spacingRight=8;"
                  "fontFamily=Helvetica;")
            edge_w = 2.5 if d == 2 else 1.5
        i = L.vertex(inline(nodo["t"]) if d > 1 else f"<b>{html.escape(nodo['t'], quote=False)}</b>", st, x, y, w, h)
        L.edge(padre, i, "edgeStyle=orthogonalEdgeStyle;curved=1;rounded=1;endArrow=none;html=1;"
                         f"strokeWidth={edge_w};strokeColor={fuerte};exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
        for k in nodo["k"]:
            pintar(k, d + 1, i, color)

    for n, r in enumerate(branches):
        pintar(r, 1, rid, RAMAS[n % len(RAMAS)])
    L.guardar(out, title)
    return len(L.cells)


# ---------------------------------------------------------------- estilo COLUMNAS (anterior)
PALETAS = {
    "azul": ("#1e3a8a", "#dbeafe", "#2563eb", "#ffffff", "#93c5fd"),
    "verde": ("#065f46", "#d1fae5", "#059669", "#ffffff", "#6ee7b7"),
    "morado": ("#4c1d95", "#ede9fe", "#7c3aed", "#ffffff", "#c4b5fd"),
    "naranja": ("#9a3412", "#ffedd5", "#ea580c", "#ffffff", "#fdba74"),
}


def estilo_columnas(title, sub, branches, out, color):
    dark, head, hs, lf, ls = PALETAS[color]
    W, G = 205, 14
    L = Lienzo()

    def st(fill, stroke, fc, fs, arc, al="center"):
        return (f"rounded=1;arcSize={arc};whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};"
                f"fontColor={fc};fontSize={fs};align={al};spacingLeft=8;spacingRight=8;fontFamily=Helvetica;")

    def ed(color, wd, orth):
        es = "edgeStyle=orthogonalEdgeStyle;" if orth else "edgeStyle=none;"
        return (f"{es}rounded=1;endArrow=none;html=1;strokeWidth={wd};strokeColor={color};"
                "exitX=0.5;exitY=1;entryX=0.5;entryY=0;")

    total = len(branches) * W + (len(branches) - 1) * G
    txt = (f"{html.escape(sub, quote=False)}<br>" if sub else "") + f"<b>{html.escape(title, quote=False)}</b>"
    rid = L.vertex(txt, st(dark, dark, "#ffffff", 16, 30), 0, 130, total, 70)
    for k, b in enumerate(branches):
        x = k * (W + G)
        bid = L.vertex(f"<b>{html.escape(b['t'], quote=False)}</b>", st(head, hs, "#0f172a", 13, 30), x, 270, W, 44)
        L.edge(rid, bid, ed(dark, 3, True))
        prev, y = bid, 342
        stack = [(n, 0) for n in reversed(b["k"])]
        while stack:
            n, _ = stack.pop()
            h = max(40, math.ceil(len(plain(n["t"])) / 30) * 16 + 16)
            lid = L.vertex(inline(n["t"]), st(lf, ls, "#0f172a", 12, 12, "left"), x, y, W, h)
            L.edge(prev, lid, ed(hs, 1.5, False))
            prev, y = lid, y + h + 22
            stack.extend((c, 0) for c in reversed(n["k"]))
    L.guardar(out, title)
    return len(L.cells)


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--estilo", choices=["arbol", "columnas"], default="arbol")
    ap.add_argument("--paleta", choices=list(PALETAS), default="azul", help="solo estilo columnas")
    a = ap.parse_args()
    title, sub, branches = parse(a.entrada)
    if a.estilo == "arbol":
        n = estilo_arbol(title, sub, branches, a.salida)
    else:
        n = estilo_columnas(title, sub, branches, a.salida, a.paleta)
    print(f"OK: {a.salida} (estilo {a.estilo}, {len(branches)} ramas, {n} elementos)")


if __name__ == "__main__":
    main()
