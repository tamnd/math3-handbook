"""S23, Chapter 11, fig:fta-winding (03-winding.md, the winding number).

The images of the circles |z| = r under p(z) = z^3 - z + 1, for r = 0.5, 1 and 2 (three panels, each with its
own scale). The marked point is p(r), where the walk starts. Method: 720 points p(r e^{2 pi i j/720}); the
winding number about 0 is the sum of the changes of the argument from each point to the next, divided by 2 pi.
The script checks that each change is less than pi/4 and that the sums are 0, 2 and 3; it also checks that
these are the numbers of roots inside each circle.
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
BOX = 3.4  # the size of each panel in cm
SHIFT = 4.6


def panel(cs, r, n, dx):
    pts = image(cs, r)
    assert winding(pts) == n
    xs = [w.real for w in pts] + [0.0]
    ys = [w.imag for w in pts] + [0.0]
    k = BOX / max(max(xs) - min(xs), max(ys) - min(ys))
    cx = (max(xs) + min(xs)) / 2
    shift = dx - k * cx  # put the middle of the picture at dx
    x0, x1 = k * min(xs) - 0.3, k * max(xs) + 0.4
    y0, y1 = k * min(ys) - 0.3, k * max(ys) + 0.4
    out = axes(x0, x1, y0, y1, shift)
    out += [curve(pts, "curve, accent", shift, k)]
    j = 90
    out += [rf"\draw[vec, accent] {P(k * pts[j], shift)} -- {P(k * pts[j + 4], shift)};"]
    out += [dot(k * pts[0], "ink", shift, r=2.0), dot(0, "ink", shift, r=2.0), lab(0, "$0$", "above right=1pt" if n == 2 else "below left", dx=shift)]
    return out, k * min(ys)


ALT = ("Three closed curves in the complex plane, each with a dot at 0, a dot where the curve starts and an "
       "arrowhead. (a), r equals 0.5, winds 0 times: the whole curve lies to the right of 0. (b), r equals 1, "
       "winds 2 times: a large loop and a small loop go around 0. (c), r equals 2, winds 3 times: the curve goes "
       "three times around 0.")


@figure("s23-fta-winding", alt=ALT)
def tikz(_canvas) -> str:
    cs = [1, 0, -1, 1]
    rs = proots(cs)
    out = [STYLE]
    caps = []
    for j, (r, n) in enumerate(((0.5, 0), (1, 2), (2, 3))):
        assert sum(1 for z in rs if abs(z) < r) == n
        o, ylow = panel(cs, r, n, j * SHIFT)
        out += o
        caps.append(ylow)
    y = min(caps) - 0.45
    for j, (r, n) in enumerate(((0.5, 0), (1, 2), (2, 3))):
        out += [rf"\node[panelcap] at {P(complex(j * SHIFT, y))} {{({'abc'[j]}) $r = {r}$, winds {n} times}};"]
    return "\n".join(out)
