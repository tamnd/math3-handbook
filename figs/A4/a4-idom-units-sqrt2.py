"""A4, Chapter 3, fig:idom-units-sqrt2. The units of Z[√2] on the hyperbolas a² - 2b² = 1 and a² - 2b² = -1.

The unit a + b√2 is the point (a, b). The units of norm 1 lie on one hyperbola and those of norm -1 on the other.
Multiplication by ε = 1 + √2 sends (a, b) to (a + 2b, a + b), and the arrows follow 1, ε, ε², ε³. The program finds
the units with |b| <= 13 by search and checks that they are the points ±ε^n; the units with |a| <= 9 are drawn.
"""

from math import isqrt, sqrt

from mhb.figlib import FULL, figure, style


def units(bound):
    out = set()
    for b in range(bound + 1):
        for s in (1, -1):
            m = 2 * b * b + s
            if m >= 0 and isqrt(m) ** 2 == m:
                a = isqrt(m)
                out |= {(a, b), (-a, b), (a, -b), (-a, -b)}
    return out


U = units(13)
POW = [(1, 0)]
for _ in range(4):
    a, b = POW[-1]
    POW.append((a + 2 * b, a + b))
assert POW == [(1, 0), (1, 1), (3, 2), (7, 5), (17, 12)]
inv = [(a, -b) if (a * a - 2 * b * b) == 1 else (-a, b) for a, b in POW]
ALL = {(s * a, s * b) for a, b in POW + inv for s in (1, -1)}
assert U == ALL and len(U) == 18

ALT = ("The plane with coordinates a and b, and two hyperbolas: a² - 2b² = 1, opening left and right, and "
       "a² - 2b² = -1, opening up and down. Dots mark the units: (±1, 0), (±1, ±1), (±3, ±2) and "
       "(±7, ±5). Arrows join (1, 0) to (1, 1), to (3, 2) and to (7, 5), alternating between the two hyperbolas. "
       "A key below the middle names the two curves.")


@figure("a4-idom-units-sqrt2", size=(FULL, 3.2), alt=ALT)
def hyperbolas(c):
    sx = 0.34
    A, B = 9.6, 6.6
    c.view(-A * sx, A * sx, -B * sx, B * sx)
    c.path([(-A * sx, 0), ((A - 0.3) * sx, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -B * sx), (0, (B - 0.2) * sx)], color="muted", width=style.AXIS, arrow="->")
    c.label(((A - 0.3) * sx, 0), "a", pos="below", size="footnotesize", color="muted")
    c.label((0, (B - 0.2) * sx), "b", pos="left", size="footnotesize", color="muted")
    bs = [i / 40 for i in range(-int(40 * B), int(40 * B) + 1)]
    for sgn in (1, -1):
        c.curve([(sgn * sqrt(2 * b * b + 1) * sx, b * sx) for b in bs], color="series1", width=style.VECTOR)
    as_ = [i / 40 for i in range(-int(40 * A), int(40 * A) + 1)]
    for sgn in (1, -1):
        c.curve([(a * sx, sgn * sqrt((a * a + 1) / 2) * sx) for a in as_], color="series2", width=style.VECTOR,
                dash="dashed")
    shown = [(a, b) for a, b in sorted(U) if abs(a) <= A and abs(b) <= B]
    assert len(shown) == 14
    for (a, b) in shown:
        c.point((a * sx, b * sx), color="ink", r=2.0)
    for p, q in zip(POW[:4], POW[1:4]):
        c.arrow((p[0] * sx, p[1] * sx), (q[0] * sx, q[1] * sx), color="ink", width=style.CTRL)
    names = ["1", r"\varepsilon", r"\varepsilon^2", r"\varepsilon^3"]
    for (a, b), n, pos in zip(POW, names, ["below right", "above left", "below right", "above left"]):
        c.label((a * sx, b * sx), n, pos=pos, size="scriptsize", color="ink", halo=True)
    x0, y0 = 0.5 * sx, -4.4 * sx
    c.path([(x0, y0), (x0 + 0.4, y0)], color="series1", width=style.VECTOR)
    c.label((x0 + 0.45, y0), r"a^2 - 2b^2 = 1", pos="right", size="scriptsize", halo=True)
    c.path([(x0, y0 - 0.3), (x0 + 0.4, y0 - 0.3)], color="series2", width=style.VECTOR, dash="dashed")
    c.label((x0 + 0.45, y0 - 0.3), r"a^2 - 2b^2 = -1", pos="right", size="scriptsize", halo=True)
