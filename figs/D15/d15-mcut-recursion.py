"""D15, Chapter 1, fig:mcut-recursion. The tree of calls of the algorithm of Karger and Stein for n = 16.

Each call with n >= 7 vertices contracts its multigraph twice, each time to t = ceil(1 + n/sqrt 2) groups, and calls
itself on both results. A call with at most 6 vertices runs the contraction algorithm down to 2 groups. The program
computes the sizes 16, 13, 11, 9, 8, 7, 6 with integers (t is the least integer with 2(t - 1)^2 >= n^2), checks that
each contraction keeps a fixed minimum cut with probability at least 1/2 by the bound t(t - 1)/(n(n - 1)), and
checks the 2^6 = 64 leaves.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def ks_size(n):
    t = 1
    while 2 * (t - 1) ** 2 < n * n:
        t += 1
    return t


SIZES = [16]
while SIZES[-1] > 6:
    SIZES.append(ks_size(SIZES[-1]))
assert SIZES == [16, 13, 11, 9, 8, 7, 6]
RATIO = [Fraction(t * (t - 1), n * (n - 1)) for n, t in zip(SIZES, SIZES[1:])]
assert RATIO == [Fraction(13, 20), Fraction(55, 78), Fraction(36, 55), Fraction(7, 9), Fraction(3, 4),
                 Fraction(5, 7)] and min(RATIO) >= Fraction(1, 2)
DEPTH = len(SIZES) - 1
assert 2 ** DEPTH == 64

ALT = ("A binary tree drawn from the top down, with seven levels. The top level has one dot, and each dot has two "
       "children in the level below, so the levels have 1, 2, 4, 8, 16, 32 and 64 dots. At the left of each level "
       "is the number of vertices of the multigraphs at that level: 16, 13, 11, 9, 8, 7 and 6. At the right is the "
       "number of calls at that level. Below each of the 64 dots of the last level a short line goes down to the "
       "words: contract to 2 vertices.")

WIDTH, STEP = 4.4, 0.4


@figure("d15-mcut-recursion", size=(FULL, 2.9), aspect="auto", alt=ALT)
def draw(c):
    for k, n in enumerate(SIZES):
        y = -k * STEP
        m = 2 ** k
        xs = [(j + 0.5) * WIDTH / m for j in range(m)]
        if k < DEPTH:
            m2 = 2 * m
            for j, x in enumerate(xs):
                for h in (2 * j, 2 * j + 1):
                    c.segment((x, y), ((h + 0.5) * WIDTH / m2, y - STEP), width=style.CONSTR)
        r = 2.2 if k < 4 else (1.6 if k < 6 else 1.2)
        for x in xs:
            c.point((x, y), r=r, color="series1")
        c.label((-0.25, y), str(n), pos="left", size="footnotesize")
        c.label((WIDTH + 0.2, y), str(m), pos="right", size="footnotesize", color="muted")
    y = -DEPTH * STEP
    for j in range(64):
        x = (j + 0.5) * WIDTH / 64
        c.segment((x, y), (x, y - 0.18), width=style.CONSTR)
    c.text((WIDTH / 2, y - 0.3), "contract to 2 vertices", pos="below", size="footnotesize")
    c.text((-0.25, 0.35), "vertices", pos="left", size="footnotesize")
    c.text((WIDTH + 0.2, 0.35), "calls", pos="right", size="footnotesize", color="muted")
