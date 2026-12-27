"""S23, Chapter 6, fig:cx-sets (02-complex-numbers.md, def:cx-number).

The number sets N, Z, Q, R and C as nested boxes, with sample numbers in each new ring. Method: each sample
is placed in the smallest set that holds it; the script checks this with Python numbers (integers, fractions,
floats for sqrt(2) and pi, complex for the rest). The new ring C without R is the accent tint.
"""
import math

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

from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

S = 0.62


def smallest(x):
    if isinstance(x, complex) and x.imag != 0:
        return "C"
    if isinstance(x, float):
        return "R"
    if isinstance(x, Fraction) and x.denominator != 1:
        return "Q"
    return "Z" if x < 0 else "N"


ALT = ("Five boxes, one inside the other. The inmost box N holds 3 and 0. Around it Z adds minus 2, Q adds one "
       "half and minus 3 quarters, and R adds the square root of 2 and pi. The outer box C is tinted and adds i, 2 "
       "plus 3i and minus one half i.")


@figure("s23-cx-sets", alt=ALT)
def tikz(_canvas) -> str:
    samples = {"N": [(3, "$3$"), (0, "$0$")],
               "Z": [(-2, "$-2$")],
               "Q": [(Fraction(1, 2), r"$\tfrac{1}{2}$"), (Fraction(-3, 4), r"$-\tfrac{3}{4}$")],
               "R": [(math.sqrt(2), r"$\sqrt{2}$"), (math.pi, r"$\pi$")],
               "C": [(1j, "$i$"), (2 + 3j, "$2 + 3i$"), (-0.5j, r"$-\tfrac{1}{2}i$")]}
    for name, xs in samples.items():
        assert all(smallest(x) == name for x, _ in xs)
    assert (1j) ** 2 == -1
    boxes = [("C", 0.0, 0.0, 15.0, 6.4), ("R", 0.4, 0.4, 11.4, 5.2), ("Q", 0.8, 0.8, 8.4, 4.0),
             ("Z", 1.2, 1.2, 5.6, 2.8), ("N", 1.6, 1.6, 3.4, 1.6)]
    out = [STYLE]
    for k, (name, x, y, w, h) in enumerate(boxes):
        fill = "accent!12" if name == "C" else "white"
        col = "accent" if name == "C" else "muted"
        out.append(rf"\draw[constr, draw={col}, fill={fill}, rounded corners=6pt] {P((x, y))} rectangle {P((x + w, y + h))};")
        out.append(rf"\node[anchor=north east, {col}] at {P((x + w - 0.1, y + h - 0.05))} {{$\mathbb{{{name}}}$}};")
    spots = {"N": [(2.2, 2.4), (3.2, 2.4)], "Z": [(5.6, 2.4)], "Q": [(7.6, 2.4), (7.6, 1.3)],
             "R": [(10.0, 2.6), (10.0, 1.4)], "C": [(13.2, 4.2), (13.2, 2.6), (13.2, 1.0)]}
    for name, xs in samples.items():
        for (x, text), p in zip(xs, spots[name]):
            out.append(rf"\node[{'accent' if name == 'C' else 'ink'}] at {P(p)} {{{text}}};")
    return "\n".join(out)
