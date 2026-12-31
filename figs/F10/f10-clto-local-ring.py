"""F10, Chapter 10, fig:clto-local-ring. A function f on [0, 1], the function 1 - f, and the cover they give.

f(t) = 1/2 + 3/5 sin(3 pi t). The open set where f is not 0 and the open set where 1 - f is not 0 cover [0, 1],
since f and 1 - f cannot both vanish. On the first set f has an inverse, on the second 1 - f has one. The program
finds the zeros of f and of 1 - f on a fine grid by sign changes, checks that each function has zeros (so neither
set is all of [0, 1]), and checks that no zero of f is near a zero of 1 - f.
"""

import math

from mhb.figlib import FULL, figure


def f(t):
    return 0.5 + 0.6 * math.sin(3 * math.pi * t)


def g(t):
    return 1 - f(t)


GRID = [i / 20000 for i in range(20001)]


def zeros(h):
    out = []
    for a, b in zip(GRID, GRID[1:]):
        if h(a) == 0 or h(a) * h(b) < 0:
            lo, hi = a, b
            for _ in range(60):
                mid = (lo + hi) / 2
                if h(lo) * h(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            out.append((lo + hi) / 2)
    return out


ZF, ZG = zeros(f), zeros(g)
assert len(ZF) == 2 and len(ZG) == 4
assert all(abs(f(z)) < 1e-9 for z in ZF) and all(abs(g(z)) < 1e-9 for z in ZG)
assert min(abs(a - b) for a in ZF for b in ZG) > 0.05
assert all(abs(f(t) + g(t) - 1) < 1e-12 for t in GRID)

ALT = ("Axes with t from 0 to 1. A solid curve f oscillates between about minus 0.1 and 1.1 and crosses zero twice. "
       "A dashed curve 1 minus f is its mirror image about one half and crosses zero four times. "
       "Below the axes two bars: the set where f is not zero and the set where 1 minus f is not zero, each with gaps "
       "at the zeros, which lie at different places, so the bars together cover the interval.")

SY = 1.4
Y1, Y2 = -0.55, -0.85


@figure("f10-clto-local-ring", size=(FULL * 0.85, 2.1), alt=ALT)
def local_ring(c):
    c.view(-0.3, 4.6, -1.05, 1.85)
    sx = 4.0
    c.segment((0, 0), (sx, 0), color="muted", width=0.5)
    c.segment((0, -0.15), (0, 1.75), color="muted", width=0.5)
    c.label((0, SY), "1", pos="left", size="scriptsize")
    c.tick((0, SY), direction=(1, 0))
    c.label((sx, 0), "t", pos="right", size="scriptsize")
    c.curve([(sx * t, SY * f(t)) for t in GRID[::100]], color="accent")
    c.curve([(sx * t, SY * g(t)) for t in GRID[::100]], color="ink", dash="dashed", width=0.8)
    c.label((sx * 0.17, SY * f(0.17)), "f", pos="above", size="footnotesize", color="accent")
    c.label((sx * 0.5, SY * g(0.5)), "1 - f", pos="above", size="footnotesize")
    for zs, y, name, col in ((ZF, Y1, "f \\ne 0", "accent"), (ZG, Y2, "1 - f \\ne 0", "ink")):
        cuts = [0.0] + zs + [1.0]
        for a, b in zip(cuts, cuts[1:]):
            c.segment((sx * a + (0.04 if a > 0 else 0), y), (sx * b - (0.04 if b < 1 else 0), y), color=col,
                      width=1.6)
        for z in zs:
            c.point((sx * z, y), hollow=True, r=1.8, color=col)
            c.helper((sx * z, 0), (sx * z, y))
        c.label((sx, y), name, pos="right", size="scriptsize", color=col)
