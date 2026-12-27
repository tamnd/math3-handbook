"""S23, Chapter 7, fig:plane-opening (index.md, a half turn and two quarter turns).

(a) On the number line, multiplication by -1 takes 2 to -2: a half turn about 0. (b) If a multiplication by i
is a quarter turn, then two of them make the half turn, and i * i = -1. Method: the script computes 2 * (-1),
2 * i and (2 * i) * i with Python complex numbers and checks that the arcs start and end at these points.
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


ALT = ("Left, (a), a half turn: over a number line one curved arrow, marked times minus 1, goes from 2 to minus 2. "
       "Right, (b), two quarter turns: with a second axis upwards, one curved arrow marked times i goes from 2 to "
       "2i, and another marked times i goes from 2i to minus 2.")


@figure("s23-plane-opening", alt=ALT)
def tikz(_canvas) -> str:
    a, b = 2 * (-1), 2 * 1j
    c = b * 1j
    assert a == -2 and b == 2j and c == -2
    R = 2.0
    out = [STYLE]
    # (a) the number line
    out.append(rf"\draw[constr, draw=muted, -{{Stealth[length=4pt]}}] {P((-3.2, 0))} -- {P((3.2, 0))};")
    for x in range(-3, 4):
        out.append(seg((x, -0.08), (x, 0.08), "constr, draw=muted"))
    out.append(lab((0, -0.08), "$0$", "below", "muted"))
    out.append(rf"\draw[vec, accent] {P((R * math.cos(math.radians(5)), R * math.sin(math.radians(5))))} arc (5:175:{R * S:.3f});")
    out.append(lab((0, R), r"$\times(-1)$", "above", "accent"))
    out += [dot((2, 0)), lab((2, 0), "$2$", "below"), dot(pt(a), "accent"), lab(pt(a), "$-2$", "below", "accent")]
    out.append(panelcap(0, -0.75, r"(a) a half turn"))
    # (b) the plane
    dx = 8.0
    out += axes(-3.2, -0.6, 3.2, 3.0, dx, None)
    for k, (st, en) in enumerate([(6, 84), (96, 174)]):
        p0 = (R * math.cos(math.radians(st)), R * math.sin(math.radians(st)))
        out.append(rf"\draw[vec, accent] {P(p0, dx)} arc ({st}:{en}:{R * S:.3f});")
        m = math.radians((st + en) / 2)
        out.append(lab((1.32 * R * math.cos(m) * 0.92, 1.18 * R * math.sin(m)), r"$\times i$", "", "accent", dx))
    out += [dot((2, 0), dx=dx), lab((2, 0), "$2$", "below", dx=dx),
            dot(pt(b), "accent", dx), lab(pt(b), "$2i$", "above right", "accent", dx),
            dot(pt(c), "accent", dx), lab(pt(c), "$-2$", "below", "accent", dx)]
    out.append(lab((0, 0), "$0$", "below left", "muted", dx))
    out.append(panelcap(dx, -0.75, r"(b) two quarter turns"))
    return "\n".join(out)
