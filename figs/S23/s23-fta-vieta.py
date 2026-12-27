"""S23, Chapter 11, fig:fta-vieta (04-roots-and-coefficients.md, thm:fta-vieta).

(a) The roots 3, i, -i of z^3 - 3z^2 + z - 3 = (z - 3)(z^2 + 1): their centroid is 1 = 3/3. (b) The roots of z^3 - z + 1:
their centroid is 0, because the coefficient of z^2 is 0. Method: roots by Durand-Kerner and Newton with
|p(root)| < 1e-12; the script checks that the sum of the roots is -a_2/a_3 and the product is -a_0/a_3 in both
cases, up to 1e-12.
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


def pval(cs, z):
    """Value at z of the polynomial with the coefficients cs, highest degree first (Horner)."""
    v = 0j
    for c in cs:
        v = v * z + c
    return v


def dpval(cs, z):
    n = len(cs) - 1
    return pval([c * (n - j) for j, c in enumerate(cs[:-1])], z)


def proots(cs):
    """All roots by the Durand-Kerner iteration, polished by Newton; checks |p(root)| < 1e-12."""
    n = len(cs) - 1
    mon = [c / cs[0] for c in cs]
    zs = [complex(0.4, 0.9) ** k for k in range(n)]
    for _ in range(500):
        new = []
        for j, z in enumerate(zs):
            d = 1
            for k, w in enumerate(zs):
                if k != j:
                    d *= z - w
            new.append(z - pval(mon, z) / d)
        zs = new
    for _ in range(5):
        zs = [z - pval(cs, z) / dpval(cs, z) if abs(dpval(cs, z)) > 1e-9 else z for z in zs]
    assert all(abs(pval(cs, z)) < 1e-12 for z in zs)
    return zs


def image(cs, r, N=720):
    """The points p(r e^{2 pi i j / N}) for j = 0, ..., N (the last one equals the first)."""
    return [pval(cs, r * cmath.exp(2j * math.pi * j / N)) for j in range(N + 1)]


def winding(pts):
    """Winding number about 0 of the closed polyline pts: the sum of the changes of the argument / 2 pi.
    Each step must turn by less than pi/4, so that the sampling is fine enough."""
    tot = 0.0
    for a, b in zip(pts, pts[1:]):
        d = cmath.phase(b / a)
        assert abs(d) < math.pi / 4
        tot += d
    w = tot / (2 * math.pi)
    assert abs(w - round(w)) < 1e-9
    return round(w)


def curve(pts, opt="curve, accent", dx=0.0, k=1.0):
    return rf"\draw[{opt}] " + " -- ".join(P(k * z, dx) for z in pts) + ";"

S = 1.2
SHIFT = 6.2


ALT = ("Two tinted triangles in the complex plane whose corners are the roots of a cubic; dashed lines go from the "
       "corners to an open dot, the centroid. Left, (a), z cubed minus 3 z squared plus z minus 3: the corners are "
       "3, i and minus i, and the centroid is 1. Right, (b), z cubed minus z plus 1: one corner lies on the "
       "negative real axis, the other two lie one above the other on the right, and the centroid is 0.")


@figure("s23-fta-vieta", alt=ALT)
def tikz(_canvas) -> str:
    out = [STYLE]
    caps = [r"(a) $z^3 - 3z^2 + z - 3$", r"(b) $z^3 - z + 1$"]
    for j, cs in enumerate(([1, -3, 1, -3], [1, 0, -1, 1])):
        dx = j * SHIFT
        rs = sorted(proots(cs), key=lambda z: z.imag)
        assert abs(sum(rs) + cs[1] / cs[0]) < 1e-12
        assert abs(rs[0] * rs[1] * rs[2] + cs[3] / cs[0]) < 1e-12
        g = sum(rs) / 3
        out += [fillpoly(rs, dx=dx)] + axes(-1.7, 3.5 if j == 0 else 2.0, -1.3, 1.4, dx) + [poly(rs, "accent, line width=0.8pt", dx)]
        out += [seg(z, g, "constr, dashed", dx) for z in rs]
        out += [dot(z, "accent", dx, r=2.2) for z in rs] + [odot(g, "ink", dx)]
        out += [panelcap(dx, -1.45, caps[j])]
        if j == 0:
            out += [lab(rs[2], "$i$", "above left", dx=dx), lab(rs[0], "$-i$", "below left", dx=dx),
                    lab(rs[1], "$3$", "above right", dx=dx), lab(g, "$1$", "below", dx=dx)]
        else:
            out += [lab(g, "$0$", "below left", dx=dx)]
    return "\n".join(out)
