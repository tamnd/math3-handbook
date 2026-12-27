"""S23, Chapter 10, fig:unity-opening (index.md, the opening).

The six solutions of z^6 = 1 on the unit circle, as the vertices of a regular hexagon. Method: the points
w^k = cos(2 pi k/6) + i sin(2 pi k/6) for k = 0, ..., 5; the script checks |z^6 - 1| < 1e-12 for each point and
that the six sides have one length.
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

S = 1.7
N = 6


ALT = ("A regular hexagon in the unit circle of the complex plane with an arrow from 0 to each corner. The corners "
       "are 1, omega, omega squared, omega cubed equals minus 1, omega to the power 4 and omega to the power 5, "
       "counterclockwise.")


@figure("s23-unity-opening", alt=ALT)
def tikz(_canvas) -> str:
    w = cmath.exp(2j * math.pi / N)
    pts = [w ** k for k in range(N)]
    assert all(abs(z ** N - 1) < 1e-12 for z in pts)
    sides = [abs(pts[(k + 1) % N] - pts[k]) for k in range(N)]
    assert all(abs(s - 1) < 1e-12 for s in sides)  # the hexagon side equals the radius
    names = ["$1$", r"$\omega$", r"$\omega^2$", r"$\omega^3 = -1$", r"$\omega^4$", r"$\omega^5$"]
    pos = ["below right", "above right", "above left", "above left", "below left", "below right"]
    out = [STYLE, fillpoly(pts)] + axes(-1.35, 1.6, -1.3, 1.35) + [circle(0, 1), poly(pts, "curve, accent")]
    for k, z in enumerate(pts):
        out += [vec(0, z, "ink"), dot(z, "accent", r=2.0), lab(z, names[k], pos[k])]
    return "\n".join(out)
