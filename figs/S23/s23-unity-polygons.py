"""S23, Chapter 10, fig:unity-polygons (01-unity-equation.md, thm:uni-roots-of-unity).

The n-th roots of unity for n = 3, 4, 5, 6, in four panels: the vertices of a regular n-gon in the unit circle with
one vertex at 1. Method: w^k = cos(2 pi k/n) + i sin(2 pi k/n), k = 0, ..., n - 1; the script checks |z^n - 1| <
1e-12 for each vertex, that the n points are distinct, and that the n sides have one length.
"""

import cmath
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

S = 1.0  # cm for one unit


def P(z, dx=0.0):
    """TikZ point for the complex number z, moved dx units to the right (for panels)."""
    return f"({(z.real + dx) * S:.3f},{z.imag * S:.3f})"


def axes(x0, x1, y0, y1, dx=0.0, names=True):
    out = [rf"\draw[constr, -{{Stealth[length=4pt]}}] {P(complex(x0, 0), dx)} -- {P(complex(x1, 0), dx)};",
           rf"\draw[constr, -{{Stealth[length=4pt]}}] {P(complex(0, y0), dx)} -- {P(complex(0, y1), dx)};"]
    if names:
        out += [rf"\node[below, lbl, muted, font=\small] at {P(complex(x1, 0), dx)} {{$\operatorname{{Re}}$}};",
                rf"\node[left, lbl, muted, font=\small] at {P(complex(0, y1), dx)} {{$\operatorname{{Im}}$}};"]
    return out


def circle(c, r, opt="constr", dx=0.0):
    return rf"\draw[{opt}] {P(c, dx)} circle ({r * S:.3f});"


def vec(p, q, col="ink", dx=0.0, opt=""):
    return rf"\draw[vec, {col}{', ' + opt if opt else ''}] {P(p, dx)} -- {P(q, dx)};"


def seg(p, q, opt="constr", dx=0.0):
    return rf"\draw[{opt}] {P(p, dx)} -- {P(q, dx)};"


def poly(pts, opt, dx=0.0, closed=True):
    return rf"\draw[{opt}] " + " -- ".join(P(z, dx) for z in pts) + (" -- cycle;" if closed else ";")


def fillpoly(pts, col="accent!12", dx=0.0):
    return rf"\fill[{col}] " + " -- ".join(P(z, dx) for z in pts) + " -- cycle;"


def lab(p, text, pos, col="ink", dx=0.0):
    return rf"\node[{pos}, lbl, {col}] at {P(p, dx)} {{{text}}};"


def at(p, text, col="ink", dx=0.0):
    return rf"\node[{col}] at {P(p, dx)} {{{text}}};"


def dot(p, col="ink", dx=0.0, r=1.6):
    return rf"\fill[{col}] {P(p, dx)} circle ({r}pt);"


def odot(p, col="ink", dx=0.0, r=1.8):
    return rf"\draw[{col}, line width=0.6pt, fill=white] {P(p, dx)} circle ({r}pt);"


def panelcap(x, y, text):
    return rf"\node[panelcap] at {P(complex(x, y))} {{{text}}};"


def close(z, w, eps=1e-12):
    return abs(z - w) < eps


def arc(c, t0, t1, r, dx=0.0, col="ink!70", text=None, d=0.3, opt="constr"):
    """Arc about c from the angle t0 to t1 (radians, counterclockwise), with an optional label."""
    st = c + r * cmath.exp(1j * t0)
    out = rf"\draw[{opt}, draw={col}] {P(st, dx)} arc ({math.degrees(t0):.2f}:{math.degrees(t1):.2f}:{r * S:.3f});"
    if text:
        out += "\n" + at(c + (r + d) * cmath.exp(1j * (t0 + t1) / 2), text, col.split("!")[0], dx)
    return out

S = 1.05
SHIFT = 2.95


ALT = ("Four regular polygons in the unit circle, each with one corner at 1 and the next corner counterclockwise "
       "marked omega: a triangle for n equals 3, a square for n equals 4, a pentagon for n equals 5 and a hexagon "
       "for n equals 6.")


@figure("s23-unity-polygons", alt=ALT)
def tikz(_canvas) -> str:
    out = [STYLE]
    for j, n in enumerate([3, 4, 5, 6]):
        dx = j * SHIFT
        pts = [cmath.exp(2j * math.pi * k / n) for k in range(n)]
        assert all(abs(z ** n - 1) < 1e-12 for z in pts)
        assert min(abs(a - b) for a in pts for b in pts if a is not b) > 0.5
        sides = [abs(pts[(k + 1) % n] - pts[k]) for k in range(n)]
        assert max(sides) - min(sides) < 1e-12
        out += [fillpoly(pts, dx=dx)] + axes(-1.3, 1.35, -1.25, 1.3, dx, names=False)
        out += [circle(0, 1, dx=dx), poly(pts, "curve, accent", dx)]
        out += [dot(z, "accent", dx, r=1.9) for z in pts]
        out += [lab(1, "$1$", "below right", dx=dx), lab(pts[1], r"$\omega$", "above left" if n == 3 else "above right", dx=dx)]
        out.append(panelcap(dx, -1.45, rf"$n = {n}$"))
    return "\n".join(out)
