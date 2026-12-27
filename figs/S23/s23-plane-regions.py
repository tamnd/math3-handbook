"""S23, Chapter 7, fig:plane-regions (03-circles-and-regions.md, three regions of the plane).

(a) The disc |z - 1 - i| <= 1, with its edge circle. (b) The ring 1 <= |z| <= 2. (c) The half-plane Re z > 1;
its edge line is dashed because it does not belong to the region. Method: the script tests a few points in and
out of each region with abs() and .real of Python complex numbers before it shades the region.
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

S = 0.55


ALT = ("Three tinted regions of the complex plane. (a), the modulus of z minus 1 minus i is at most 1: a disc with "
       "the centre 1 plus i and a solid edge. (b), the modulus of z is from 1 to 2: a ring about 0 with solid "
       "edges. (c), the real part of z is greater than 1: the half-plane to the right of a dashed vertical line at "
       "1.")


@figure("s23-plane-regions", alt=ALT)
def tikz(_canvas) -> str:
    out = [STYLE]
    inside = lambda z: abs(z - 1 - 1j) <= 1
    assert inside(1 + 1j) and inside(2 + 1j) and not inside(0j) and not inside(2 + 2j)
    out.append(rf"\fill[accent!12] {P((1, 1))} circle ({S:.3f});")
    out += [grid(-2.5, -2.5, 2.5, 2.5)] + axes(-2.5, -2.5, 2.8, 2.8, names=None)
    out.append(circ((1, 1), 1, "curve, accent"))
    out += [dot((1, 1)), lab((1, 1), "$1 + i$", "below", "ink")]
    out.append(panelcap(0, -2.75, r"(a) $|z - 1 - i| \le 1$"))
    dx = 6.5
    ring = lambda z: 1 <= abs(z) <= 2
    assert ring(1.5) and ring(-2j) and ring(1j) and not ring(0.5) and not ring(2 + 1j)
    out.append(rf"\fill[accent!12, even odd rule] {P((0, 0), dx)} circle ({2 * S:.3f}) {P((0, 0), dx)} circle ({S:.3f});")
    out += [grid(-2.5, -2.5, 2.5, 2.5, dx)] + axes(-2.5, -2.5, 2.8, 2.8, dx, None)
    out += [circ((0, 0), 1, "curve, accent", dx), circ((0, 0), 2, "curve, accent", dx)]
    out += [lab((1, 0), "$1$", "below left", "ink", dx), lab((2, 0), "$2$", "below right", "ink", dx)]
    out.append(panelcap(dx, -2.75, r"(b) $1 \le |z| \le 2$"))
    dx = 13.0
    half = lambda z: z.real > 1
    assert half(2 - 2j) and not half(1 + 1j) and not half(-1)
    out.append(rf"\fill[accent!12] {P((1, -2.5), dx)} rectangle {P((2.5, 2.5), dx)};")
    out += [grid(-2.5, -2.5, 2.5, 2.5, dx)] + axes(-2.5, -2.5, 2.8, 2.8, dx, None)
    out.append(seg((1, -2.5), (1, 2.5), "curve, accent, dashed", dx))
    out.append(lab((1, 0), "$1$", "below left", "ink", dx))
    out.append(panelcap(dx, -2.75, r"(c) $\operatorname{Re} z > 1$"))
    return "\n".join(out)
