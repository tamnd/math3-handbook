"""S23, Chapter 6, fig:cx-sqrt-curves (05-quadratics.md, ex:cx-sqrt-3-4i).

The square roots of 3 + 4i as the points where the curves x^2 - y^2 = 3 and xy = 2 meet. Method:
(x + yi)^2 = (x^2 - y^2) + 2xyi, so (x + yi)^2 = 3 + 4i gives the two equations. The script checks
(2 + i)^2 = 3 + 4i and that the curves meet only at (2, 1) and (-2, -1): it substitutes y = 2/x and solves
x^4 - 3x^2 - 4 = 0, whose real roots are x = 2 and x = -2.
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

S = 0.6


ALT = ("Axes x and y with two curves of two branches each. The curve x squared minus y squared equals 3 opens to "
       "the left and to the right. The curve xy equals 2 lies in the upper right and the lower left. They meet at "
       "two marked points, (2, 1) and (minus 2, minus 1).")


@figure("s23-cx-sqrt-curves", alt=ALT)
def tikz(_canvas) -> str:
    assert (2 + 1j) ** 2 == 3 + 4j and (-2 - 1j) ** 2 == 3 + 4j
    t2 = [(3 + s * 5) / 2 for s in (1, -1)]  # x^2 from x^4 - 3x^2 - 4 = 0
    assert t2 == [4.0, -1.0]
    L = 4.2
    out = [STYLE]
    out += axes(-L - 0.3, -L - 0.3, L + 0.5, L + 0.5)
    for s in (1, -1):
        ys = [-3.5 + 7 * k / 200 for k in range(201)]
        pts = " ".join(P((s * math.sqrt(3 + y * y), y)) for y in ys)
        out.append(rf"\draw[curve, ink] plot coordinates {{{pts}}};")
        out.append(curve(lambda x: 2 / x, s * 0.48, s * L, opt="curve, muted"))
    out += [dot((2, 1), "accent", r=2.4), dot((-2, -1), "accent", r=2.4),
            lab((2, 1), "$(2, 1)$", "below left=-2pt and 6pt", "accent"), lab((-2.4, -1.15), "$(-2, -1)$", "left=0pt", "accent")]
    out += [lab((math.sqrt(3 + 3.5 ** 2), 3.5), r"$x^2 - y^2 = 3$", "right"),
            lab((L, 2 / L), r"$xy = 2$", "right", "muted")]
    return "\n".join(out)
