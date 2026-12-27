"""S23, Chapter 3, fig:dot-projection (04-projection.md, def:dot-projection).

The projection of u = (2, 4) onto v = (3, 1) in three panels: (a) u and v, (b) the perpendicular from the end of u
to the line of v, (c) p = proj_v u = (3, 1) and u - p = (-1, 3). Method: p = ((u . v)/(v . v)) v with
u . v = v . v = 10; the script checks (u - p) . v = 0.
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

S = 0.6
SHIFT = 6.4
U = (2, 4)
V = (3, 1)


ALT = ("Three panels with the arrows u and v from O and the line of v. (a), u and v. (b), drop the perpendicular: "
       "a dashed line goes from the end of u to the line of v at a right angle. (c), p equals proj v u: the arrow "
       "p goes from O along the line to the foot of the perpendicular, and the arrow u minus p goes from there to "
       "the end of u.")


@figure("s23-dot-projection", alt=ALT)
def tikz(_canvas) -> str:
    O = (0, 0)
    p = mul(inner(U, V) / inner(V, V), V)
    assert inner(U, V) == inner(V, V) == 10 and close(p, (3, 1))
    assert abs(inner(sub(U, p), V)) < 1e-9 and close(sub(U, p), (-1, 3))
    L0, L1 = mul(-0.25, V), mul(1.6, V)
    out = [STYLE]
    for k in range(3):
        dx = k * SHIFT
        out += [seg(L0, L1, "constr", dx), vec(O, U, dx=dx), lab(O, r"$O$", "below", dx=dx),
                side(O, U, r"$\mathbf{u}$", s=1, d=0.3, dx=dx)]
        if k < 2:
            out += [vec(O, V, dx=dx), side(O, V, r"$\mathbf{v}$", s=-1, d=0.3, dx=dx)]
        if k >= 1:
            out += [seg(U, p, "constr, dashed" if k == 1 else "constr, draw=none", dx), rangle(p, U, L1, dx=dx)]
    dx = 2 * SHIFT
    out += [vec(O, p, "accent", dx), vec(p, U, "accent", dx),
            side(O, p, r"$\mathbf{p}$", s=-1, d=0.3, col="accent", dx=dx),
            side(p, U, r"$\mathbf{u} - \mathbf{p}$", s=-1, d=0.85, col="accent", dx=dx, f=0.5)]
    out += [panelcap(2.2, -0.9, r"(a) $\mathbf{u}$ and $\mathbf{v}$"),
            panelcap(2.2 + SHIFT, -0.9, r"(b) drop the perpendicular"),
            panelcap(2.2 + 2 * SHIFT, -0.9, r"(c) $\mathbf{p} = \operatorname{proj}_{\mathbf{v}} \mathbf{u}$")]
    return "\n".join(out)
