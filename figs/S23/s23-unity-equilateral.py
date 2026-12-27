"""S23, Chapter 10, fig:unity-equilateral (04-polygons.md, prop:uni-equilateral).

An equilateral triangle a, b, c taken counterclockwise. Each side, as an arrow, is the side before it turned by
2 pi/3: c - b = w(b - a) and a - c = w(c - b), with w = cos(2 pi/3) + i sin(2 pi/3). Method: c = b + w(b - a);
the script checks the three equal sides and a + wb + w^2 c = 0 up to 1e-12.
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


ALT = ("A tinted equilateral triangle whose sides are arrows: b minus a from a to b, c minus b equals omega times "
       "the bracket b minus a from b to c, and a minus c equals omega times the bracket c minus b from c to a. At "
       "b a dashed line prolongs the first arrow, and the angle from it to the second arrow is 2 pi over 3.")


@figure("s23-unity-equilateral", alt=ALT)
def tikz(_canvas) -> str:
    w = cmath.exp(2j * math.pi / 3)
    a, b = complex(0.4, 0.2), complex(3.6, 0.9)
    c = b + w * (b - a)
    assert close(a - c, w * (c - b))
    assert abs(abs(b - a) - abs(c - b)) < 1e-12 and abs(abs(c - b) - abs(a - c)) < 1e-12
    assert abs(a + w * b + w * w * c) < 1e-12
    ext = b + 0.45 * (b - a)
    out = [STYLE, fillpoly([a, b, c])]
    out += [vec(a, b, "accent"), vec(b, c, "accent"), vec(c, a, "accent"), seg(b, ext, "constr, dashed")]
    t0 = cmath.phase(b - a)
    out += [arc(b, t0, t0 + 2 * math.pi / 3, 0.55, text=r"$\frac{2\pi}{3}$", d=0.32)]
    out += [dot(a, r=2.0), dot(b, r=2.0), dot(c, r=2.0)]
    out += [lab(a, "$a$", "below left"), lab(b, "$b$", "below right"), lab(c, "$c$", "above")]
    m1, m2, m3 = (a + b) / 2, (b + c) / 2, (c + a) / 2
    g = (a + b + c) / 3
    out += [at(m1 + 0.38 * (m1 - g) / abs(m1 - g), r"$b - a$", "accent"),
            at(m2 + 1.2 * (m2 - g) / abs(m2 - g), r"$c - b = \omega(b - a)$", "accent"),
            at(m3 + 1.55 * (m3 - g) / abs(m3 - g), r"$a - c = \omega(c - b)$", "accent")]
    return "\n".join(out)
