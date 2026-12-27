"""S23, Chapter 3, fig:dot-work (01-work.md, def:dot-coordinates).

The work of a force in three panels: (a) F along the move d, (b) F at an angle to d, (c) F split into the part
along d and the part at a right angle to d. Method: the part along d is ((F . d)/(d . d)) d; the script checks it
against |F| cos(theta) and checks that the rest is perpendicular to d.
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


def axes(x0, y0, x1, y1, dx=0.0, names=True):
    out = [rf"\draw[constr, draw=muted, -{{Stealth[length=4pt]}}] {P((x0, 0), dx)} -- {P((x1, 0), dx)};",
           rf"\draw[constr, draw=muted, -{{Stealth[length=4pt]}}] {P((0, y0), dx)} -- {P((0, y1), dx)};"]
    if names:
        out += [rf"\node[below, lbl, muted] at {P((x1, 0), dx)} {{$x$}};",
                rf"\node[left, lbl, muted] at {P((0, y1), dx)} {{$y$}};"]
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


def rangle(v, a, b, r=0.28, dx=0.0):
    """Right-angle mark at v between the directions to the points a and b, with sides r units long."""
    ua, ub = unit(sub(a, v)), unit(sub(b, v))
    p1, p3 = add(v, mul(r, ua)), add(v, mul(r, ub))
    return rf"\draw[constr, draw=ink!70] {P(p1, dx)} -- {P(add(p1, mul(r, ub)), dx)} -- {P(p3, dx)};"


def arc(v, a, b, r=0.6, dx=0.0, col="ink!70", text=None, d=0.32):
    """Arc at v from the direction to a counterclockwise to the direction to b, with an optional label."""
    t0 = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0]))
    t1 = math.degrees(math.atan2(b[1] - v[1], b[0] - v[0]))
    if t1 < t0:
        t1 += 360
    st = add(v, (r * math.cos(math.radians(t0)), r * math.sin(math.radians(t0))))
    out = rf"\draw[constr, draw={col}] {P(st, dx)} arc ({t0:.2f}:{t1:.2f}:{r * S:.3f});"
    if text:
        tm = math.radians((t0 + t1) / 2)
        out += "\n" + rf"\node[{col.split('!')[0]}] at {P(add(v, ((r + d) * math.cos(tm), (r + d) * math.sin(tm))), dx)} {{{text}}};"
    return out

SHIFT = 6.2
ANG = math.radians(35)


def box(dx):
    return [rf"\fill[accent!12] {P((0, 0), dx)} rectangle {P((1, 1.0), dx)};",
            rf"\draw[line width=0.6pt] {P((0, 0), dx)} rectangle {P((1, 1.0), dx)};",
            rf"\draw[constr, draw=ink] {P((-0.5, 0), dx)} -- {P((5.3, 0), dx)};"]


ALT = ("Three panels with a box on the ground, a force arrow F and an arrow d to the right. (a), along the move: F "
       "has the direction of d. (b), at an angle: F rises at the angle theta to d. (c), the part along d: below F "
       "a coloured arrow along d is marked with the length of F times cosine theta.")


@figure("s23-dot-work", alt=ALT)
def tikz(_canvas) -> str:
    A = (1, 0.5)
    D = (4, 0)
    out = [STYLE]
    for k in range(3):
        dx = k * SHIFT
        out += box(dx)
        out += [vec((0, -0.6), add((0, -0.6), D), dx=dx), lab((2, -0.6), r"$\mathbf{d}$", "below", dx=dx)]
    # (a) the force along the move
    out += [vec(A, add(A, (2.5, 0)), dx=0), lab(add(A, (1.25, 0)), r"$\mathbf{F}$", "above")]
    # (b) and (c) the force at an angle
    F = (2.5 * math.cos(ANG), 2.5 * math.sin(ANG))
    along = mul(inner(F, D) / inner(D, D), D)
    assert close(along, (2.5 * math.cos(ANG), 0)) and abs(inner(sub(F, along), D)) < 1e-9
    for k in (1, 2):
        dx = k * SHIFT
        out += [vec(A, add(A, F), dx=dx), side(A, add(A, F), r"$\mathbf{F}$", s=1, d=0.3, dx=dx, f=0.55),
                arc(A, add(A, (1, 0)), add(A, F), r=0.8, dx=dx, text=r"$\theta$", d=0.25)]
    dx = 2 * SHIFT
    tipA = add(A, along)
    out += [vec(A, tipA, "accent", dx), seg(tipA, add(A, F), "constr, dashed", dx), rangle(tipA, A, add(A, F), dx=dx),
            lab(add(tipA, (0.15, 0)), r"$\lVert \mathbf{F} \rVert \cos\theta$", "right", "accent", dx)]
    out += [panelcap(2.4, -1.3, r"(a) along the move"),
            panelcap(2.4 + SHIFT, -1.3, r"(b) at an angle"),
            panelcap(2.4 + 2 * SHIFT, -1.3, r"(c) the part along $\mathbf{d}$")]
    return "\n".join(out)
