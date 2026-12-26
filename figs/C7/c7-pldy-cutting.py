"""C7, Chapter 2, fig:pldy-cutting. The cutting plane loop for 2 x1 + 3 x2 on a small polytope.

The start system is x >= 0, -x1 + 2 x2 <= 3, 2 x1 + x2 <= 7. In exact arithmetic the program finds the corners and
the optimal corner of each relaxation, and adds the most violated of the rows -x1 + x2 <= 1, x2 <= 2, x1 + x2 <= 4,
x1 <= 3. It checks the values 61/5, 31/3 and 10 and the two rows that the loop adds."""

from fractions import Fraction as F
from itertools import combinations

from mhb.figlib import FULL, figure, tint

START = [((-1, 0), 0), ((0, -1), 0), ((-1, 2), 3), ((2, 1), 7)]
FAMILY = [((-1, 1), 1), ((0, 1), 2), ((1, 1), 4), ((1, 0), 3)]


def dot(a, x):
    return a[0] * x[0] + a[1] * x[1]


def corners(rows):
    out = set()
    for (a, p), (b, q) in combinations(rows, 2):
        d = a[0] * b[1] - a[1] * b[0]
        if d:
            x = (F(p * b[1] - q * a[1], d), F(a[0] * q - b[0] * p, d))
            if all(dot(r, x) <= s for r, s in rows):
                out.add(x)
    m = (sum(x for x, _ in out) / len(out), sum(y for _, y in out) / len(out))
    up = sorted((v for v in out if v[1] >= m[1]), key=lambda v: (v[0], v[1]))
    low = sorted((v for v in out if v[1] < m[1]), key=lambda v: (-v[0], v[1]))
    return up + low


ROUNDS, rows = [], list(START)
while True:
    pts = corners(rows)
    best = max(pts, key=lambda v: dot((2, 3), v))
    assert sum(dot((2, 3), v) == dot((2, 3), best) for v in pts) == 1
    bad = max(FAMILY, key=lambda r: dot(r[0], best) - r[1])
    cut = bad if dot(bad[0], best) > bad[1] else None
    ROUNDS.append((pts, best, dot((2, 3), best), cut))
    if cut is None:
        break
    rows.append(cut)
assert [r[1] for r in ROUNDS] == [(F(11, 5), F(13, 5)), (F(5, 3), F(7, 3)), (2, 2)]
assert [r[2] for r in ROUNDS] == [F(61, 5), F(31, 3), 10]
assert [r[3] for r in ROUNDS] == [((1, 1), 4), ((0, 1), 2), None]

ALT = ("Three panels with a polygon and a dashed line of slope -2/3 through its optimal corner. (a) The corner "
       "(11/5, 13/5) lies above a dotted line x_1 + x_2 = 4. (b) That line is now a side; the corner (5/3, 7/3) lies "
       "above a dotted line x_2 = 2. (c) The optimal corner is the integer point (2, 2).")


@figure("c7-pldy-cutting", size=(FULL, 1.95), panels=3, share=True, alt=ALT)
def cutting(a, b, c):
    names = (r"value $61/5$", r"value $31/3$", r"value $10$")
    for p, (pts, best, _, cut), name in zip((a, b, c), ROUNDS, names):
        p.view(-0.45, 4.0, -0.4, 3.75)
        p.axes(0, 3.8, 0, 3.4, xticks=[1, 2, 3], yticks=[1, 2, 3])
        p.polygon([(float(x), float(y)) for x, y in pts], fill=tint("accent", 0.88), color="ink", width=1.0)
        p.points([(i, j) for i in range(4) for j in range(3)
                  if all(dot(r, (i, j)) <= s for r, s in START)], color="ink", r=1.2)
        x, y = float(best[0]), float(best[1])
        p.segment((x - 1.35, y + 0.9), (x + 1.35, y - 0.9), color="accent", width=1.0, dash="dashed")
        if cut == ((1, 1), 4):
            p.segment((0.7, 3.3), (3.6, 0.4), color="ink", width=1.1, dash="dotted")
        elif cut == ((0, 1), 2):
            p.segment((0, 2), (3.6, 2), color="ink", width=1.1, dash="dotted")
        p.point((x, y), color="accent", r=2.4)
        p.caption = name
