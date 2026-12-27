"""S23, Chapter 10, fig:unity-copy (02-nth-roots.md, thm:uni-nth-roots).

(a) The fourth roots of unity 1, i, -1, -i. (b) The fourth roots of -16: the square of (a) multiplied by
z_0 = sqrt(2) + sqrt(2) i, that is turned by pi/4 and stretched by 2. Method: z_k = z_0 i^k; the script checks
z_k^4 = -16 up to 1e-12 and that z_0 i^k agrees with 2(cos((pi + 2 pi k)/4) + i sin((pi + 2 pi k)/4)).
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

S = 0.85
SHIFT = 6.2


ALT = ("Two squares in the complex plane. Left, (a), z to the power 4 equals 1: a square with the corners 1, i, "
       "minus 1 and minus i on the unit circle. Right, (b), z to the power 4 equals minus 16: a larger square on a "
       "circle twice as wide, with the corner z0 equals the square root of 2 plus the square root of 2 times i at "
       "the angle pi over 4 and the corners z0 i, minus z0 and minus z0 i.")


@figure("s23-unity-copy", alt=ALT)
def tikz(_canvas) -> str:
    unity = [1j ** k for k in range(4)]
    z0 = complex(math.sqrt(2), math.sqrt(2))
    roots = [z0 * u for u in unity]
    assert all(abs(u ** 4 - 1) < 1e-12 for u in unity)
    assert all(abs(z ** 4 + 16) < 1e-12 for z in roots)
    assert all(close(roots[k], 2 * cmath.exp(1j * (math.pi + 2 * math.pi * k) / 4)) for k in range(4))
    out = [STYLE]
    # (a)
    out += [fillpoly(unity)] + axes(-2.6, 2.7, -2.4, 2.5) + [circle(0, 1), poly(unity, "curve, accent")]
    out += [dot(u, "accent", r=2.0) for u in unity]
    out += [lab(1, "$1$", "below right"), lab(1j, "$i$", "above right"), lab(-1, "$-1$", "below left"),
            lab(-1j, "$-i$", "below right")]
    # (b)
    dx = SHIFT
    out += [fillpoly(roots, dx=dx)] + axes(-2.6, 2.7, -2.4, 2.5, dx) + [circle(0, 1, "constr, dashed", dx),
                                                                       circle(0, 2, dx=dx),
                                                                       poly(roots, "curve, accent", dx)]
    out += [dot(z, "accent", dx, r=2.0) for z in roots]
    out += [vec(0, 1, dx=dx), vec(0, z0, dx=dx), arc(0, 0, math.pi / 4, 1.3, dx, text=r"$\frac{\pi}{4}$", d=0.5)]
    out += [lab(z0, r"$z_0 = \sqrt{2} + \sqrt{2}\,i$", "above right", dx=dx),
            lab(roots[1], r"$z_0 i$", "above left", dx=dx),
            lab(roots[2], r"$-z_0$", "below left", dx=dx), lab(roots[3], r"$-z_0 i$", "below right", dx=dx)]
    out += [panelcap(0, -2.6, r"(a) $z^4 = 1$"), panelcap(SHIFT, -2.6, r"(b) $z^4 = -16$")]
    return "\n".join(out)
