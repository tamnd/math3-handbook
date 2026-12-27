"""S23, Chapter 6, fig:cx-product-grid (03-arithmetic.md, eq:cx-product).

The product of two brackets as a table of four cells: (a) (a + bi)(c + di), (b) (2 + 3i)(4 - i). Method: each
cell is the product of its row and its column; the cell with i^2 becomes a real number. The script checks
(2 + 3i)(4 - i) = 11 + 10i with Python complex numbers and checks the four cells add up to it.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

S = 0.7  # cm for one unit of the grid


def P(p, dx=0.0):
    """TikZ point for the plane point p, moved dx units to the right (for panels)."""
    return f"({(p[0] + dx) * S:.3f},{p[1] * S:.3f})"


def grid(x0, y0, x1, y1, dx=0.0):
    return rf"\draw[constr, draw=muted!45, step={S}] {P((x0, y0), dx)} grid {P((x1, y1), dx)};"


def axes(x0, y0, x1, y1, dx=0.0, names=("$x$", "$y$")):
    """Two axes with arrow tips; names are the labels at the tips (Re and Im for the complex plane)."""
    out = [rf"\draw[constr, draw=muted, -{{Stealth[length=4pt]}}] {P((x0, 0), dx)} -- {P((x1, 0), dx)};",
           rf"\draw[constr, draw=muted, -{{Stealth[length=4pt]}}] {P((0, y0), dx)} -- {P((0, y1), dx)};"]
    if names:
        out += [rf"\node[below, lbl, muted] at {P((x1, 0), dx)} {{{names[0]}}};",
                rf"\node[left, lbl, muted] at {P((0, y1), dx)} {{{names[1]}}};"]
    return out


def ticks(xs, ys, dx=0.0, size=0.08):
    """Small tick marks with their numbers on the axes."""
    out = []
    for x in xs:
        out += [rf"\draw[constr, draw=muted] {P((x, -size), dx)} -- {P((x, size), dx)};",
                rf"\node[below, lbl, muted, font=\footnotesize] at {P((x, -size), dx)} {{${x:g}$}};"]
    for y in ys:
        out += [rf"\draw[constr, draw=muted] {P((-size, y), dx)} -- {P((size, y), dx)};",
                rf"\node[left, lbl, muted, font=\footnotesize] at {P((-size, y), dx)} {{${y:g}$}};"]
    return out


def vec(p, q, col="ink", dx=0.0, opt=""):
    return rf"\draw[vec, {col}{', ' + opt if opt else ''}] {P(p, dx)} -- {P(q, dx)};"


def seg(p, q, opt="constr", dx=0.0):
    return rf"\draw[{opt}] {P(p, dx)} -- {P(q, dx)};"


def lab(p, text, pos, col="ink", dx=0.0):
    return rf"\node[{pos}, lbl, {col}] at {P(p, dx)} {{{text}}};"


def side(p, q, text, d=0.35, s=1, col="ink", dx=0.0, f=0.5):
    """Label beside the segment pq at the fraction f, d units to its left (s=1) or right (s=-1)."""
    ux, uy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(ux, uy)
    x = p[0] + f * ux - s * d * uy / n
    y = p[1] + f * uy + s * d * ux / n
    return rf"\node[{col}] at {P((x, y), dx)} {{{text}}};"


def dot(p, col="ink", dx=0.0, r=1.6):
    return rf"\fill[{col}] {P(p, dx)} circle ({r}pt);"


def panelcap(x, y, text):
    return rf"\node[panelcap] at {P((x, y))} {{{text}}};"


def curve(f, a, b, n=200, opt="curve", dx=0.0):
    """The graph of the function f on [a, b], as a polyline of n pieces."""
    pts = " ".join(P((a + (b - a) * k / n, f(a + (b - a) * k / n)), dx) for k in range(n + 1))
    return rf"\draw[{opt}] plot coordinates {{{pts}}};"


def path(points, opt, dx=0.0, closed=True):
    return rf"\draw[{opt}] " + " -- ".join(P(p, dx) for p in points) + (" -- cycle;" if closed else ";")


def circ(c, r, opt="curve", dx=0.0):
    return rf"\draw[{opt}] {P(c, dx)} circle ({r * S:.3f});"


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def sub(p, q):
    return (p[0] - q[0], p[1] - q[1])


def mul(t, p):
    return (t * p[0], t * p[1])


def close(p, q, eps=1e-9):
    return math.dist(p, q) < eps


def unit(p):
    n = math.hypot(p[0], p[1])
    return (p[0] / n, p[1] / n)


def inner(p, q):
    return p[0] * q[0] + p[1] * q[1]


def pt(z):
    """The point of the complex number z."""
    return (z.real, z.imag)


def rangle(v, a, b, r=0.28, dx=0.0):
    """Right-angle mark at v between the directions to the points a and b, with sides r units long."""
    ua, ub = unit(sub(a, v)), unit(sub(b, v))
    p1, p3 = add(v, mul(r, ua)), add(v, mul(r, ub))
    return rf"\draw[constr, draw=ink!70] {P(p1, dx)} -- {P(add(p1, mul(r, ub)), dx)} -- {P(p3, dx)};"


def arc(v, a, b, r=0.6, dx=0.0, col="ink!70", text=None, d=0.32, opt="constr"):
    """Arc at v from the direction to a counterclockwise to the direction to b, with an optional label."""
    t0 = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0]))
    t1 = math.degrees(math.atan2(b[1] - v[1], b[0] - v[0]))
    if t1 < t0:
        t1 += 360
    st = add(v, (r * math.cos(math.radians(t0)), r * math.sin(math.radians(t0))))
    out = rf"\draw[{opt}, draw={col}] {P(st, dx)} arc ({t0:.2f}:{t1:.2f}:{r * S:.3f});"
    if text:
        tm = math.radians((t0 + t1) / 2)
        out += "\n" + rf"\node[{col.split('!')[0]}] at {P(add(v, ((r + d) * math.cos(tm), (r + d) * math.sin(tm))), dx)} {{{text}}};"
    return out

S = 0.62
SHIFT = 10.0
W, H = 3.0, 1.3  # size of one cell


def table(rows, cols, cells, dx, hot):
    out = []
    for j, r in enumerate(rows):
        out.append(rf"\node at {P((-0.6, -(j + 0.5) * H), dx)} {{{r}}};")
    for k, c in enumerate(cols):
        out.append(rf"\node at {P(((k + 0.5) * W, 0.45), dx)} {{{c}}};")
    for j in range(2):
        for k in range(2):
            x0, y0 = k * W, -(j + 1) * H
            fill = "accent!12" if (j, k) == hot else "white"
            out.append(rf"\draw[constr, draw=muted, fill={fill}] {P((x0, y0), dx)} rectangle {P((x0 + W, y0 + H), dx)};")
            col = "accent" if (j, k) == hot else "ink"
            out.append(rf"\node[{col}] at {P((x0 + W / 2, y0 + H / 2), dx)} {{{cells[j][k]}}};")
    return out


ALT = ("Two tables with 2 rows and 2 columns. Left, (a), rows a and bi, columns c and di: ac, adi, bci, and bd i "
       "squared equals minus bd. Right, (b), rows 2 and 3i, columns 4 and minus i: 8, minus 2i, 12i, and minus 3 i "
       "squared equals 3; the product is 11 plus 10i. The cell with i squared is tinted in both tables.")


@figure("s23-cx-product-grid", alt=ALT)
def tikz(_canvas) -> str:
    z, w = 2 + 3j, 4 - 1j
    cells = [[2 * 4, 2 * -1j], [3j * 4, 3j * -1j]]
    assert z * w == 11 + 10j and sum(sum(r) for r in cells) == 11 + 10j and cells[1][1] == 3
    out = [STYLE]
    out += table(["$a$", "$bi$"], ["$c$", "$di$"],
                 [["$ac$", "$adi$"], ["$bci$", r"$bdi^2 = -bd$"]], 0, (1, 1))
    out += table(["$2$", "$3i$"], ["$4$", "$-i$"],
                 [["$8$", "$-2i$"], ["$12i$", r"$-3i^2 = 3$"]], SHIFT, (1, 1))
    out += [panelcap(W, -2 * H - 0.35, r"(a) $(a + bi)(c + di)$"),
            panelcap(SHIFT + W, -2 * H - 0.35, r"(b) $(2 + 3i)(4 - i) = 11 + 10i$")]
    return "\n".join(out)
