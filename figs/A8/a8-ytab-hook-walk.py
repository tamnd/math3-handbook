"""A8, Chapter 9, fig:ytab-hook-walk. One hook walk on (4, 3, 2, 1).

The program computes the hooks of (4, 3, 2, 1). It checks that the walk (1, 1) -> (1, 3) -> (2, 3) moves inside the
hook of the box it leaves at each step, that it ends at a corner, and that its probability is 1/10 * 1/6 * 1/2 = 1/120.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

LAM = (4, 3, 2, 1)
CELLS = [(i, j) for i, r in enumerate(LAM) for j in range(r)]
N = len(CELLS)


def hook_cells(i, j):
    return [(i, jj) for jj in range(j, LAM[i])] + [(ii, j) for ii in range(i + 1, len(LAM)) if LAM[ii] > j]


WALK = [(0, 0), (0, 2), (1, 2)]
assert all(q in hook_cells(*p) and q != p for p, q in zip(WALK, WALK[1:]))
assert hook_cells(*WALK[-1]) == [WALK[-1]]
P = Fraction(1, N)
for p in WALK[:-1]:
    P /= len(hook_cells(*p)) - 1
assert P == Fraction(1, 10) * Fraction(1, 6) * Fraction(1, 2) == Fraction(1, 120)

ALT = ("The diagram of 4 3 2 1. The hook of the first box is lightly tinted. An arrow goes from the first box of the "
       "first row to the third box of that row, and a second arrow goes down from there to the third box of the "
       "second row, which is a corner and is tinted darker.")


@figure("a8-ytab-hook-walk", size=(FULL, 2.0), alt=ALT)
def hook_walk(c):
    b = 0.5
    first = set(hook_cells(0, 0))
    for (i, j) in CELLS:
        x, y = j * b, -i * b
        fill = None
        if (i, j) in first:
            fill = tint("accent", 0.85)
        if (i, j) == WALK[-1]:
            fill = tint("accent", 0.55)
        c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)], fill=fill, color="ink", width=0.6)

    def center(p):
        return (p[1] * b + b / 2, -p[0] * b - b / 2)

    for p, q in zip(WALK, WALK[1:]):
        (x0, y0), (x1, y1) = center(p), center(q)
        dx, dy = x1 - x0, y1 - y0
        s = 0.12 / max(abs(dx), abs(dy))
        c.arrow((x0 + s * dx, y0 + s * dy), (x1 - s * dx, y1 - s * dy), color="ink", width=1.0)
    c.point(center(WALK[0]), r=2.2)
    c.label((-0.1, -b / 2), r"\text{start}", pos="left", size="footnotesize")
    c.label((3 * b + 0.1, -1.5 * b), r"\text{corner}", pos="right", size="footnotesize")
