"""S23, Chapter 10, fig:unity-square-root (02-nth-roots.md, ex:uni-square-root).

The square roots of w = 3 + 4i are 2 + i and -2 - i. The root 2 + i has half the argument of w, and its modulus
sqrt(5) is the square root of |w| = 5. Method: solve a^2 - b^2 = 3, 2ab = 4; the script checks (2 + i)^2 = w
exactly, arg(2 + i) = arg(w)/2 and |2 + i|^2 = |w| up to 1e-12.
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

S = 0.78


ALT = ("A complex plane with the arrow w equals 3 plus 4i at the angle phi. The two opposite arrows 2 plus i and "
       "minus 2 minus i end on a dashed circle, marked: the modulus of 2 plus i equals the square root of 5. The "
       "arrow 2 plus i has the angle phi over 2.")


@figure("s23-unity-square-root", alt=ALT)
def tikz(_canvas) -> str:
    w = complex(3, 4)
    z = complex(2, 1)
    assert z * z == w and (-z) * (-z) == w
    assert abs(cmath.phase(z) - cmath.phase(w) / 2) < 1e-12 and abs(abs(z) ** 2 - abs(w)) < 1e-12
    phi = cmath.phase(w)
    out = [STYLE] + axes(-3.0, 4.2, -1.9, 4.6)
    out += [circle(0, abs(z), "constr, dashed")]
    out += [vec(0, w, "ink"), vec(0, z, "accent"), vec(0, -z, "accent")]
    # the arc of phi outside, the arc of phi/2 inside, each label in a clear part of its angle
    out += [arc(0, 0, phi, 1.9), at(1.6 * cmath.exp(0.75j * phi), r"$\varphi$"),
            arc(0, 0, phi / 2, 1.0, col="accent", text=r"$\varphi/2$", d=0.42)]
    out += [dot(w), dot(z, "accent", r=2.0), dot(-z, "accent", r=2.0)]
    out += [lab(w, r"$w = 3 + 4i$", "right"), lab(z, r"$2 + i$", "right", "accent"),
            lab(-z, r"$-2 - i$", "left", "accent"), lab(0, "$0$", "below right")]
    out += [at(complex(-2.3, 2.3), r"$|2 + i| = \sqrt{5}$", "muted")]
    return "\n".join(out)
