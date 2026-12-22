"""G7, Chapter 8, fig:cdiv-hurwitz. The real points of y^2 = x(x^2 - 1)(x^2 - 4) over the line, with six branch points.

The program checks that the five roots are simple, that the degree 5 is odd, so that there is one point over infinity, and
that 2g - 2 = 2(-2) + 6 gives the genus 2.
"""

import math

from mhb.figlib import WIDE, figure, style


def h(x):
    return x * (x * x - 1) * (x * x - 4)


ROOTS = [-2, -1, 0, 1, 2]
assert all(h(a) == 0 and 5 * a**4 - 15 * a**2 + 4 != 0 for a in ROOTS)
BRANCH = len(ROOTS) + 1
assert (2 * -2 + BRANCH + 2) / 2 == 2
assert h(-2.5) < 0 < h(-1.5) and h(-0.5) < 0 < h(0.5) and h(1.5) < 0 < h(2.5)
INF, LOW = 3.7, -5.2

ALT = ("Two ovals and a branch of a real curve above a horizontal line. Dashed vertical lines join the ends of the ovals and "
       "of the branch to the five points -2, -1, 0, 1, 2 of the line. A sixth point over infinity stands apart on the right.")


@figure("g7-cdiv-hurwitz", size=(WIDE * 0.9, 2.6), alt=ALT, aspect="auto")
def hurwitz(c):
    c.view(-2.9, 4.2, LOW - 1.1, 4.4)
    c.segment((-2.7, LOW), (4.0, LOW), color="ink", width=style.VECTOR)
    for a in ROOTS + [INF]:
        c.segment((a, LOW), (a, 0), color="muted", width=style.CONSTR, dash="dashed")
        c.point((a, LOW), color="ink")
        c.label((a, LOW), r"\infty" if a == INF else str(a), pos="below", size="footnotesize", gap=4)
    n = 100
    for u, v in ((-2, -1), (0, 1)):
        xs = [(u + v) / 2 + (v - u) / 2 * math.cos(math.pi * i / n) for i in range(n + 1)]
        ys = [math.sqrt(max(h(x), 0)) for x in xs]
        c.polygon(list(zip(xs, ys)) + [(x, -y) for x, y in zip(reversed(xs), reversed(ys))], color="ink", width=style.CURVE)
    xs = [2 + 0.38 * (i / n)**2 for i in range(n + 1)]
    ys = [math.sqrt(max(h(x), 0)) for x in xs]
    c.curve([(x, y) for x, y in zip(reversed(xs), reversed(ys))] + [(x, -y) for x, y in zip(xs, ys)], color="ink")
    for a in ROOTS + [INF]:
        c.point((a, 0), color="accent")
    c.label((INF, 0), "O", pos="above", size="footnotesize", gap=4)
    c.label((-2.6, 2.6), "C", pos="center", size="footnotesize")
    c.label((-2.6, LOW), r"\mathbb{P}^1", pos="above", size="footnotesize", gap=4)
