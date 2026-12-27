"""S23, Chapter 11, fig:fta-real-factors (02-fundamental-theorem.md, cor:fta-real-factors).

The four roots of z^4 + 1 are e^{i pi/4}, e^{3 i pi/4} and their conjugates. Each conjugate pair gives one real
quadratic factor: z^2 - sqrt(2) z + 1 and z^2 + sqrt(2) z + 1. Method: the script checks that each root
satisfies z^4 = -1 up to 1e-12, that (z - c)(z - conj c) has the real coefficients 1, -2 Re c, |c|^2, and that
the product of the two quadratics equals z^4 + 1 at sample points.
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

S = 1.6


ALT = ("Four dots on a dashed unit circle, the corners of a square with vertical and horizontal sides: plus or "
       "minus the square root of 2 over 2, plus or minus the square root of 2 over 2 times i. A vertical segment "
       "joins the two right dots and is marked z squared minus the square root of 2 times z plus 1. Another joins "
       "the two left dots and is marked z squared plus the square root of 2 times z plus 1.")


@figure("s23-fta-real-factors", alt=ALT)
def tikz(_canvas) -> str:
    c1 = cmath.exp(1j * math.pi / 4)
    c2 = cmath.exp(3j * math.pi / 4)
    for c in (c1, c2, c1.conjugate(), c2.conjugate()):
        assert abs(c ** 4 + 1) < 1e-12
    assert abs(-2 * c1.real + math.sqrt(2)) < 1e-12 and abs(-2 * c2.real - math.sqrt(2)) < 1e-12
    for t in (0.5, 2 - 1j, 3j):
        q1 = t * t - math.sqrt(2) * t + 1
        q2 = t * t + math.sqrt(2) * t + 1
        assert abs(q1 * q2 - (t ** 4 + 1)) < 1e-12
    out = [STYLE]
    out += axes(-1.7, 1.8, -1.3, 1.35) + [circle(0, 1, "constr, dashed")]
    out += [seg(c1, c1.conjugate(), "accent, line width=0.8pt"), seg(c2, c2.conjugate(), "accent, line width=0.8pt")]
    out += [dot(z, "accent", r=2.2) for z in (c1, c2, c1.conjugate(), c2.conjugate())]
    out += [lab(c1, r"$\frac{\sqrt{2}}{2} + \frac{\sqrt{2}}{2}\,i$", "above right"),
            lab(c1.conjugate(), r"$\frac{\sqrt{2}}{2} - \frac{\sqrt{2}}{2}\,i$", "below right"),
            lab(c2, r"$-\frac{\sqrt{2}}{2} + \frac{\sqrt{2}}{2}\,i$", "above left"),
            lab(c2.conjugate(), r"$-\frac{\sqrt{2}}{2} - \frac{\sqrt{2}}{2}\,i$", "below left")]
    out += [lab(complex(c1.real + 0.15, 0.3), r"$z^2 - \sqrt{2}\,z + 1$", "right", "accent, fill=white, fill opacity=0.85, text opacity=1"),
            lab(complex(c2.real - 0.15, 0.3), r"$z^2 + \sqrt{2}\,z + 1$", "left", "accent, fill=white, fill opacity=0.85, text opacity=1")]
    return "\n".join(out)
