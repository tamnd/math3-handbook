"""N24, Chapter 7, fig:siec-commutator. The size of the kernel of S and of the commutator aS - Sa on the unit circle.

In the parameter the kernel of S has the modulus 1/(2 pi |sin((s - sigma)/2)|) = 1/(pi |tau - t|). For a = |s|/pi the
kernel of aS - Sa has the modulus |a(s) - a(sigma)|/(2 pi |sin((s - sigma)/2)|). The program computes both in N times N
squares, at the middle of each square, and checks that the second one is at most 1/(2 pi).
"""

import math

from mhb.figlib import FULL, figure, tint

N = 30
H = 2 * math.pi / N
GRID = [-math.pi + (i + 0.5) * H for i in range(N)]
TOP = 4.0 / (2 * math.pi)                                    # full color in both pictures


def cauchy(s, t):
    d = abs(math.sin((s - t) / 2))
    return 1 / (2 * math.pi * d) if d > 1e-12 else math.inf


def commutator(s, t):
    d = abs(math.sin((s - t) / 2))
    if d < 1e-12:
        return 1 / math.pi ** 2                                # the limit |a'|/pi with a' = 1/pi
    return abs(abs(s) - abs(t)) / math.pi / (2 * math.pi * d)


for _s in GRID:
    for _t in GRID:
        assert commutator(_s, _t) <= 1 / (2 * math.pi) + 1e-12
        if _s != _t:
            assert abs(cauchy(_s, _t) - 1 / (math.pi * abs(complex(math.cos(_s) - math.cos(_t),
                                                                   math.sin(_s) - math.sin(_t))))) < 1e-9
assert abs(commutator(1e-9, math.pi - 1e-9) - 1 / (2 * math.pi)) < 1e-6

ALT = ("Two squares made of small cells in different shades. In the left square the cells near the diagonal from the lower "
       "left to the upper right are dark, and so are the cells at the other two corners. Away from them the cells become "
       "light. The right square is light everywhere: no cell is darker than a quarter of the scale.")


@figure("n24-siec-commutator", size=(FULL * 0.95, 2.5), panels=2, alt=ALT)
def kernels(left, right):
    for c, k, name in ((left, cauchy, "S"), (right, commutator, "aS - Sa")):
        for i, s in enumerate(GRID):
            j = 0
            shades = [round(50 * min(k(s, t) / TOP, 1)) for t in GRID]
            while j < N:                                       # equal neighbours give one rectangle
                e = j
                while e + 1 < N and shades[e + 1] == shades[j]:
                    e += 1
                x0, x1 = s - H / 2, s + H / 2
                y0, y1 = GRID[j] - H / 2, GRID[e] + H / 2
                c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint("accent", 1 - shades[j] / 50),
                          color=tint("accent", 1 - shades[j] / 50), width=0.15)
                j = e + 1
        p = math.pi
        c.polygon([(-p, -p), (p, -p), (p, p), (-p, p)], color="ink", width=0.6)
        for x, name_x in ((-p, r"-\pi"), (0, "0"), (p, r"\pi")):
            c.label((x, -p), name_x, pos="below", size="footnotesize", gap=3)
            c.label((-p, x), name_x, pos="left", size="footnotesize", gap=3)
        c.label((p / 2, -p), "s", pos="below", size="footnotesize", gap=3)
        c.label((-p, p / 2), r"\sigma", pos="left", size="footnotesize", gap=3)
        c.label((0, p), name, pos="above", size="footnotesize", gap=4)
