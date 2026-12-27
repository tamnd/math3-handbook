"""S23, Chapter 10, fig:unity-square-centre (04-polygons.md, ex:uni-square-centre).

The square with centre c = 1 + i and one vertex 3 + i. The arrow from c to a vertex, multiplied by i, gives the
arrow to the next vertex. Method: v_k = c + (3 + i - c) i^k; the script checks the vertices 3 + i, 1 + 3i,
-1 + i, 1 - i exactly, and that the four sides are equal and the diagonals perpendicular.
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

S = 0.8


ALT = ("A square standing on one corner in the complex plane, with the centre c equals 1 plus i and the corners 3 "
       "plus i, 1 plus 3i, minus 1 plus i and 1 minus i. Arrows go from the centre to 3 plus i and to 1 plus 3i, "
       "and the angle between them is 90 degrees.")


@figure("s23-unity-square-centre", alt=ALT)
def tikz(_canvas) -> str:
    c = complex(1, 1)
    v0 = complex(3, 1)
    vs = [c + (v0 - c) * 1j ** k for k in range(4)]
    assert vs == [complex(3, 1), complex(1, 3), complex(-1, 1), complex(1, -1)]
    sides = [abs(vs[(k + 1) % 4] - vs[k]) for k in range(4)]
    assert max(sides) - min(sides) < 1e-12
    d1, d2 = vs[2] - vs[0], vs[3] - vs[1]
    assert (d1 * d2.conjugate()).real == 0
    out = [STYLE, rf"\draw[constr, draw=muted!45, step={S}] {P(complex(-1.6, -1.6))} grid {P(complex(3.6, 3.6))};"]
    out += axes(-1.8, 4.0, -1.8, 3.9) + [fillpoly(vs), poly(vs, "curve, accent")]
    out += [vec(c, vs[0]), vec(c, vs[1]), seg(c, vs[2], "constr, dashed"), seg(c, vs[3], "constr, dashed")]
    out += [arc(c, 0, math.pi / 2, 0.45, text=r"$90^\circ$", d=0.35)]
    out += [dot(c, r=2.0)] + [dot(v, "accent", r=2.0) for v in vs]
    out += [lab(c, r"$c = 1 + i$", "below right"), lab(vs[0], r"$3 + i$", "right"), lab(vs[1], r"$1 + 3i$", "above"),
            lab(vs[2], r"$-1 + i$", "left"), lab(vs[3], r"$1 - i$", "below")]
    return "\n".join(out)
