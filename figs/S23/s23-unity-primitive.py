"""S23, Chapter 10, fig:unity-primitive (03-sums-and-products.md, prop:uni-primitive).

The twelfth roots of unity. (a) The primitive ones, w^1, w^5, w^7, w^11, filled; the others open. (b) The powers
of w^5 visit all twelve points. (c) The powers of w^4 visit only three. Method: the walk k -> k + m mod 12; the
script checks that w^m is primitive exactly when gcd(m, 12) = 1, by testing (w^m)^j != 1 for 0 < j < 12.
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

S = 1.15
SHIFT = 3.55
N = 12


ALT = ("Three circles with twelve points at equal distances. (a), primitive, filled: omega and its powers 5, 7 and "
       "11 are filled dots, the other eight are open. (b), powers of omega to the power 5: the path visits all "
       "twelve points and draws a star. (c), powers of omega to the power 4: the path visits only three points and "
       "draws a triangle.")


@figure("s23-unity-primitive", alt=ALT)
def tikz(_canvas) -> str:
    w = cmath.exp(2j * math.pi / N)
    pts = [w ** k for k in range(N)]

    def order(m):
        z = pts[m]
        return next(j for j in range(1, N + 1) if abs(z ** j - 1) < 1e-9)

    prim = [m for m in range(N) if order(m) == N]
    assert prim == [m for m in range(N) if math.gcd(m, N) == 1] == [1, 5, 7, 11]
    assert order(4) == 3 and order(5) == 12
    out = [STYLE]
    for p in range(3):
        dx = p * SHIFT
        out += axes(-1.25, 1.25, -1.2, 1.2, dx, names=False) + [circle(0, 1, dx=dx)]
    # (a)
    for m in range(N):
        out.append(dot(pts[m], "accent", r=2.3) if m in prim else odot(pts[m], "ink"))
    for m in prim:
        out.append(at(1.3 * pts[m], rf"$\omega^{{{m}}}$" if m != 1 else r"$\omega$"))
    # (b) and (c): walks by w^5 and by w^4
    for p, m in ((1, 5), (2, 4)):
        dx = p * SHIFT
        walk = [pts[(m * j) % N] for j in range(order(m))]
        out.append(poly(walk, "curve, accent, line join=round", dx))
        for q in range(N):
            out.append(dot(pts[q], "accent", dx, r=2.0) if pts[q] in walk else odot(pts[q], "ink", dx))
        out.append(lab(1, "$1$", "above right", dx=dx))
        out.append(at(1.3 * pts[m], rf"$\omega^{{{m}}}$", dx=dx))
    out += [panelcap(0, -1.45, "(a) primitive: filled"), panelcap(SHIFT, -1.45, r"(b) powers of $\omega^5$"),
            panelcap(2 * SHIFT, -1.45, r"(c) powers of $\omega^4$")]
    return "\n".join(out)
