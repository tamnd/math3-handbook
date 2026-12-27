"""S23, Chapter 10, fig:unity-pentagon (04-polygons.md, ex:uni-pentagon-side).

The regular pentagon of the fifth roots of unity. The foot of the perpendicular from w to the real axis is
cos(2 pi/5) = (sqrt(5) - 1)/4, and the side s = |1 - w| satisfies s^2 = (5 - sqrt(5))/2. Method: the script
checks both values up to 1e-12, and that s is about 1.1756.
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

S = 1.9


ALT = ("A regular pentagon in the unit circle with one corner at 1 and the next at omega, at the angle 72 degrees. "
       "The side between them is marked s. A dashed line from omega meets the real axis at a right angle at cosine "
       "of 72 degrees.")


@figure("s23-unity-pentagon", alt=ALT)
def tikz(_canvas) -> str:
    w = cmath.exp(2j * math.pi / 5)
    pts = [w ** k for k in range(5)]
    foot = complex(w.real, 0)
    assert abs(w.real - (math.sqrt(5) - 1) / 4) < 1e-12
    s = abs(1 - w)
    assert abs(s * s - (5 - math.sqrt(5)) / 2) < 1e-12 and abs(s - 1.1756) < 1e-4
    out = [STYLE, fillpoly(pts)] + axes(-1.3, 1.45, -1.2, 1.3) + [circle(0, 1), poly(pts, "curve, accent")]
    out += [seg(0, w, "constr"), seg(w, foot, "constr, dashed")]
    out += [rf"\draw[constr, draw=ink!70] {P(foot + 0.08)} -- {P(foot + complex(0.08, 0.08))} -- {P(foot + 0.08j)};"]
    out += [arc(0, 0, 2 * math.pi / 5, 0.22), at(0.6 * cmath.exp(1j * math.pi / 5), r"$72^\circ$")]
    out += [dot(z, "accent", r=2.0) for z in pts]
    out += [lab(1, "$1$", "below right"), lab(w, r"$\omega$", "above right"), lab(0, "$0$", "below left")]
    out += [lab(foot, r"$\cos 72^\circ$", "below right"),
            at((1 + w) / 2 + 0.33 * (1 + w) / abs(1 + w), "$s$", "accent")]
    return "\n".join(out)
