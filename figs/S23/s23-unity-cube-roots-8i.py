"""S23, Chapter 10, fig:unity-cube-roots-8i (02-nth-roots.md, ex:uni-cube-roots-8i).

The three cube roots of 8i: sqrt(3) + i, -sqrt(3) + i and -2i, on the circle of radius 2. Method: 8i has modulus 8
and argument pi/2, so the roots have modulus 2 and the arguments pi/6 + 2 pi k/3; the script checks z^3 = 8i up to
1e-12 and the exact forms of the three roots.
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

S = 1.0


ALT = ("An equilateral triangle on a circle of radius 2 about 0. Its corners are z0 equals the square root of 3 "
       "plus i, at the angle pi over 6, z1 equals minus the square root of 3 plus i, and z2 equals minus 2i at the "
       "bottom. The angle between the arrows to z2 and z0 is marked 2 pi over 3.")


@figure("s23-unity-cube-roots-8i", alt=ALT)
def tikz(_canvas) -> str:
    w = 8j
    roots = [2 * cmath.exp(1j * (math.pi / 6 + 2 * math.pi * k / 3)) for k in range(3)]
    assert all(abs(z ** 3 - w) < 1e-12 for z in roots)
    assert close(roots[0], complex(math.sqrt(3), 1)) and close(roots[1], complex(-math.sqrt(3), 1))
    assert close(roots[2], -2j)
    out = [STYLE, fillpoly(roots)] + axes(-2.7, 2.8, -2.6, 2.6) + [circle(0, 2), poly(roots, "curve, accent")]
    for z in roots:
        out += [vec(0, z), dot(z, "accent", r=2.0)]
    out += [arc(0, 0, math.pi / 6, 0.9, text=r"$\tfrac{\pi}{6}$", d=0.2),
            arc(0, -math.pi / 2, math.pi / 6, 0.5, text=r"$\frac{2\pi}{3}$", d=0.3)]
    out += [lab(roots[0], r"$z_0 = \sqrt{3} + i$", "above right"), lab(roots[1], r"$z_1 = -\sqrt{3} + i$", "above left"),
            lab(roots[2], r"$z_2 = -2i$", "below right"), lab(0, "$0$", "below left"),
            lab(complex(-2, 0), "$-2$", "below left", "muted"), lab(complex(2, 0), "$2$", "below right", "muted")]
    return "\n".join(out)
