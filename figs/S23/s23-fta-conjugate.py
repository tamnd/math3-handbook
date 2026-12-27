"""S23, Chapter 11, fig:fta-conjugate (02-fundamental-theorem.md, thm:fta-conjugate-roots).

(a) The five roots of z^5 + z + 1 = (z^2 + z + 1)(z^3 - z^2 + 1), a polynomial with real coefficients: the set
is symmetric in the real axis. (b) The three roots of z^3 - i, whose coefficients are not all real: the set is
not symmetric. Method: roots by Durand-Kerner and Newton with |p(root)| < 1e-12; the script checks that the
conjugate of each root in (a) is again a root, that the conjugate of -i is not a root in (b), and the
factorization in (a) at sample points.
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

S = 1.25
SHIFT = 3.6


ALT = ("Two complex planes with a dashed unit circle. Left, (a), z to the power 5 plus z plus 1: five roots, one "
       "on the real axis and two pairs joined by vertical segments, mirror images in the real axis; one pair is "
       "marked omega and omega bar. Right, (b), z cubed minus i: three roots on the circle, one of them minus i at "
       "the bottom; an open dot at the top is marked i, not a root.")


@figure("s23-fta-conjugate", alt=ALT)
def tikz(_canvas) -> str:
    ca = [1, 0, 0, 0, 1, 1]
    ra = proots(ca)
    assert all(min(abs(z.conjugate() - w) for w in ra) < 1e-12 for z in ra)
    for t in (0.3, 1 + 2j, -2j):
        assert abs(pval(ca, t) - pval([1, 1, 1], t) * pval([1, -1, 0, 1], t)) < 1e-12
    cb = [1, 0, 0, -1j]
    rb = proots(cb)
    assert min(abs(w - 1j) for w in rb) > 0.5 and min(abs(w + 1j) for w in rb) < 1e-12
    out = [STYLE]
    out += axes(-1.4, 1.5, -1.3, 1.3) + [circle(0, 1, "constr, dashed")]
    for z in ra:
        if z.imag > 1e-9:
            out += [seg(z, z.conjugate(), "constr, accent!60")]
    out += [dot(z, "accent", r=2.2) for z in ra]
    out += [lab(complex(-0.5, 0.866), r"$\omega$", "above left"), lab(complex(-0.5, -0.866), r"$\overline{\omega}$",
                                                                       "below left")]
    dx = SHIFT
    out += axes(-1.4, 1.5, -1.3, 1.3, dx) + [circle(0, 1, "constr, dashed", dx)]
    out += [dot(z, "accent", dx, r=2.2) for z in rb]
    out += [odot(1j, "ink", dx), lab(1j, r"$i$ (not a root)", "above right", dx=dx), lab(-1j, r"$-i$", "below right", dx=dx)]
    out += [panelcap(0, -1.45, r"(a) $z^5 + z + 1$"), panelcap(SHIFT, -1.45, r"(b) $z^3 - i$")]
    return "\n".join(out)
