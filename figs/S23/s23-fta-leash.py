"""S23, Chapter 11, fig:fta-leash (03-winding.md, lem:fta-large).

For |z| = 2 the point z^3 walks three times around the circle of radius 8, and p(z) = z^3 - z + 1 stays within
the distance |1 - z| <= 3 of it, in the ring 5 <= |w| <= 11 (tinted). The ring does not contain 0, so p(z) winds
around 0 as many times as z^3. Method: 720 points on |z| = 2; the script checks |p(z) - z^3| <= 3 and
5 <= |p(z)| <= 11 at each point, and that the winding numbers of p and of z^3 are both 3 (sum of the changes of
the argument divided by 2 pi).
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

S = 1.0
K = 0.21  # cm for one unit of the w-plane


ALT = ("A tinted ring about 0 between the circles of radius 5 and 11, with a dashed circle between them. A closed "
       "curve goes three times around 0 and stays inside the ring. A short segment joins the point z cubed on the "
       "dashed circle to the point p(z) on the curve.")


@figure("s23-fta-leash", alt=ALT)
def tikz(_canvas) -> str:
    cs = [1, 0, -1, 1]
    N = 720
    zs = [2 * cmath.exp(2j * math.pi * j / N) for j in range(N + 1)]
    ps = [pval(cs, z) for z in zs]
    cubes = [z ** 3 for z in zs]
    assert all(abs(p - c) <= 3 + 1e-12 and 5 - 1e-12 <= abs(p) <= 11 + 1e-12 for p, c in zip(ps, cubes))
    assert winding(ps) == 3 and winding(cubes) == 3
    out = [STYLE]
    out += [rf"\fill[accent!12, even odd rule] (0,0) circle ({11 * K:.3f}) (0,0) circle ({5 * K:.3f});"]
    out += axes(-12.5 * K, 13 * K, -12 * K, 12.5 * K)
    out += [circle(0, 8 * K, "constr, dashed"), circle(0, 5 * K, "constr"), circle(0, 11 * K, "constr")]
    out += [curve(ps, "curve, accent", k=K)]
    j = 300
    out += [seg(K * cubes[j], K * ps[j], "ink, line width=0.8pt"), dot(K * cubes[j]), dot(K * ps[j], "accent")]
    halo = "ink, fill=accent!12, rounded corners=1pt"  # a patch of the ring tint, so the curve does not run through
    out += [lab(K * cubes[j], "$z^3$", "above left", halo), lab(K * ps[j], "$p(z)$", "below right", halo)]
    out += [lab(complex(5 * K, 0), "$5$", "below left"), lab(11 * K * cmath.exp(-0.7j), "$11$", "below right"),
            dot(0), lab(0, "$0$", "below left")]
    return "\n".join(out)
