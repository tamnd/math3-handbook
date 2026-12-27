"""S23, Chapter 10, fig:unity-cos72 (03-sums-and-products.md, ex:uni-cos72).

The fifth roots of unity in pairs: w + w^4 = 2 cos(2 pi/5) = a and w^2 + w^3 = 2 cos(4 pi/5) = b lie on the real
axis, with a + b = -1 and ab = -1. Method: parallelogram sums; the script checks that a and b are real, that
a = (sqrt(5) - 1)/2 and b = (-sqrt(5) - 1)/2, and a + b = ab = -1, up to 1e-12.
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

S = 1.55


ALT = ("A regular pentagon in the unit circle with the corners 1, omega and its powers 2, 3 and 4. Arrows go from "
       "0 to the last four. Dashed lines from omega and omega to the power 4 meet at the point a on the positive "
       "real axis; dashed lines from omega squared and omega cubed meet at the point b on the negative real axis, "
       "outside the circle.")


@figure("s23-unity-cos72", alt=ALT)
def tikz(_canvas) -> str:
    w = cmath.exp(2j * math.pi / 5)
    r = [w ** k for k in range(5)]
    a, b = r[1] + r[4], r[2] + r[3]
    assert abs(a.imag) < 1e-12 and abs(b.imag) < 1e-12
    assert abs(a.real - (math.sqrt(5) - 1) / 2) < 1e-12 and abs(b.real + (math.sqrt(5) + 1) / 2) < 1e-12
    assert close(a + b, -1) and close(a * b, -1)
    a, b = a.real, b.real
    out = [STYLE] + axes(-1.95, 1.5, -1.25, 1.3) + [circle(0, 1), poly(r, "constr, draw=muted!60")]
    for k in (1, 4):
        out += [vec(0, r[k], "accent"), seg(r[k], a, "constr, dashed")]
    for k in (2, 3):
        out += [vec(0, r[k], "ink"), seg(r[k], b, "constr, dashed")]
    out += [dot(1, "ink", r=1.8), dot(a, "accent", r=2.2), dot(b, "ink", r=2.2)]
    out += [lab(r[1], r"$\omega$", "above right", "accent"), lab(r[4], r"$\omega^4$", "below right", "accent"),
            lab(r[2], r"$\omega^2$", "above left"), lab(r[3], r"$\omega^3$", "below left"),
            lab(1, "$1$", "below right"), lab(a, "$a$", "above right=1pt", "accent"), lab(b, "$b$", "above left"),
            lab(0, "$0$", "below right=1pt and 5pt")]
    return "\n".join(out)
