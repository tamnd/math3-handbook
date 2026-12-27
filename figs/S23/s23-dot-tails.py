"""S23, Chapter 3, fig:dot-tails (03-angle.md, pit:dot-tails).

The angle at B of the triangle ABC in two panels: (a) BA and BC from B give the angle of the triangle; (b) AB and BC
head to tail give the outer angle. Method: the script checks that the two angles add up to 180 degrees, because
AB . BC = -(BA . BC).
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

SHIFT = 6.5
A, B, C = (1.2, 2.8), (0, 0), (4.2, 0)


def angle(p, q):
    return math.degrees(math.acos(inner(p, q) / (math.hypot(*p) * math.hypot(*q))))


ALT = ("The same triangle ABC twice. Left, (a), tails together, right: arrows go from B to A and from B to C, and "
       "the angle between them is the angle B of the triangle. Right, (b), head to tail, wrong: arrows go from A "
       "to B and from B to C; the first is prolonged by a dashed line, and the marked angle outside the triangle "
       "is 180 degrees minus the angle B.")


@figure("s23-dot-tails", alt=ALT)
def tikz(_canvas) -> str:
    inside = angle(sub(A, B), sub(C, B))
    outer = angle(sub(B, A), sub(C, B))
    assert abs(inside + outer - 180) < 1e-9 and inner(sub(B, A), sub(C, B)) == -inner(sub(A, B), sub(C, B))
    out = [STYLE]
    for k in range(2):
        dx = k * SHIFT
        out += [rf"\fill[accent!10] {P(A, dx)} -- {P(B, dx)} -- {P(C, dx)} -- cycle;",
                seg(A, C, "constr, draw=ink!60", dx),
                lab(A, r"$A$", "above", dx=dx), lab(B, r"$B$", "below left", dx=dx), lab(C, r"$C$", "right", dx=dx)]
    # (a) both from B
    out += [vec(B, A), vec(B, C), arc(B, C, A, r=0.8, col="accent", text=r"$\angle B$", d=0.45)]
    # (b) head to tail
    dx = SHIFT
    ext = add(B, mul(0.45, sub(B, A)))
    out += [vec(A, B, dx=dx), vec(B, C, dx=dx), seg(B, ext, "constr, dashed", dx),
            arc(B, ext, C, r=0.7, dx=dx, col="accent", text=r"$180^\circ - \angle B$", d=1.05)]
    out += [panelcap(2.1, -1.8, r"(a) tails together: right"), panelcap(2.1 + SHIFT, -1.8, r"(b) head to tail: wrong")]
    return "\n".join(out)
