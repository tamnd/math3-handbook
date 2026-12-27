"""S23, Chapter 6, fig:cx-conj-grid (04-conjugate.md, eq:cx-norm).

The product of a complex number and its conjugate as a table of four cells: (a) (a + bi)(a - bi), (b)
(3 + 4i)(3 - 4i). Method: the two cells off the diagonal are opposite and cancel (grey); the cell with i^2 is
+b^2. The script checks (3 + 4i)(3 - 4i) = 25 and that the off-diagonal cells add up to 0.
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
W, H = 3.0, 1.3


def table(rows, cols, cells, dx):
    out = []
    for j, r in enumerate(rows):
        out.append(rf"\node at {P((-0.6, -(j + 0.5) * H), dx)} {{{r}}};")
    for k, c in enumerate(cols):
        out.append(rf"\node at {P(((k + 0.5) * W, 0.45), dx)} {{{c}}};")
    for j in range(2):
        for k in range(2):
            x0, y0 = k * W, -(j + 1) * H
            hot = j == k
            out.append(rf"\draw[constr, draw=muted, fill={'accent!12' if hot else 'white'}] {P((x0, y0), dx)} rectangle {P((x0 + W, y0 + H), dx)};")
            out.append(rf"\node[{'accent' if hot else 'muted'}] at {P((x0 + W / 2, y0 + H / 2), dx)} {{{cells[j][k]}}};")
    return out


ALT = ("Two tables with 2 rows and 2 columns. Left, (a), rows a and bi, columns a and minus bi: a squared, minus "
       "abi, abi, and minus b squared i squared equals b squared; the product is a squared plus b squared. Right, "
       "(b), rows 3 and 4i, columns 3 and minus 4i: 9, minus 12i, 12i, and minus 16 i squared equals 16; the "
       "product is 25. In both tables the two cells with i are grey and the other two are tinted.")


@figure("s23-cx-conj-grid", alt=ALT)
def tikz(_canvas) -> str:
    z = 3 + 4j
    zb = z.conjugate()
    cells = [[3 * 3, 3 * -4j], [4j * 3, 4j * -4j]]
    assert z * zb == 25 and cells[0][1] + cells[1][0] == 0 and cells[0][0] + cells[1][1] == 25
    out = [STYLE]
    out += table(["$a$", "$bi$"], ["$a$", "$-bi$"], [["$a^2$", "$-abi$"], ["$abi$", r"$-b^2 i^2 = b^2$"]], 0)
    out += table(["$3$", "$4i$"], ["$3$", "$-4i$"], [["$9$", "$-12i$"], ["$12i$", r"$-16i^2 = 16$"]], SHIFT)
    out += [panelcap(W, -2 * H - 0.35, r"(a) $(a + bi)(a - bi) = a^2 + b^2$"),
            panelcap(SHIFT + W, -2 * H - 0.35, r"(b) $(3 + 4i)(3 - 4i) = 25$")]
    return "\n".join(out)
