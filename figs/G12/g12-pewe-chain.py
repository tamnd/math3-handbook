"""G12, Chapter 7, fig:pewe-chain.

A descending chain of closed subgroups of the torus U(1) x U(1), drawn as a square of side 1 for (z, w) = (exp(2 pi i s),
exp(2 pi i t)) with s, t in [-1/8, 7/8]: z = +-w, then z = w, then z = w with w^4 = 1, then (1, 1).

The program checks on a grid of 24 x 24 points which of them satisfy the equations, against the sets that it draws.
"""

from mhb.figlib import FULL, figure

N, LO, HI = 24, -1 / 8, 7 / 8
GRID = [(i, j) for i in range(N) for j in range(N)]
SETS = [{(i, j) for i, j in GRID if (2 * i - 2 * j) % N == 0}]
SETS.append({(i, j) for i, j in SETS[0] if (i - j) % N == 0})
SETS.append({(i, j) for i, j in SETS[1] if 4 * j % N == 0})
SETS.append({(i, j) for i, j in SETS[2] if i == 0})
assert [len(s) for s in SETS] == [2 * N, N, 4, 1]
assert all(u > v for u, v in zip(SETS, SETS[1:]))
assert SETS[0] == {(i, j) for i, j in GRID if (i - j) % N in (0, N // 2)}
assert SETS[2] == {(k * N // 4, k * N // 4) for k in range(4)}
ALT = ("Four squares. The first has the diagonal and a parallel closed curve in two pieces, the second has the diagonal, "
       "the third has four dots on the diagonal, and the fourth has one dot.")


@figure("g12-pewe-chain", size=(FULL, 1.65), panels=4, alt=ALT)
def picture(a, b, d, e):
    names = (r"$z = \pm w$", "$z = w$", "$z = w, \\; w^4 = 1$", "$z = w = 1$")
    for c, name in zip((a, b, d, e), names):
        c.path([(LO, LO), (HI, LO), (HI, HI), (LO, HI)], closed=True, color="muted", width=0.8)
        c.caption = name
    for c in (a, b):
        c.curve([(LO, LO), (HI, HI)])
        c.point((0, 0), color="ink", r=1.7)
    a.curve([(LO, LO + 0.5), (HI - 0.5, HI)])
    a.curve([(LO + 0.5, LO), (HI, HI - 0.5)])
    for k in range(4):
        d.point((k / 4, k / 4), color="accent" if k else "ink", r=2.1)
    e.point((0, 0), color="ink", r=2.1)
