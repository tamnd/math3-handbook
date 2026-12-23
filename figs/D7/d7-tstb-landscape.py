"""D7, Chapter 1, fig:tstb-landscape. The largest number D(m) of deletions that a graph with 10 vertices, m edges and
no triangle needs to become bipartite, with the bounds 25 - m and min(m/2, m - m^2/25).

The values D(m) are the result of the search over all 12172 graphs without a triangle on 10 vertices; the function
Landscape in examples/D7/stability does this search. The program checks that every value satisfies both bounds, and
it computes the number of deletions for the three marked graphs: the blow-up of the pentagon, the graph made from
K_{4,5} and K_{5,5}.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from tstbkit import blowup, distance, has_clique  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

N = 10
D = [0] * 5 + [1] * 5 + [2] * 5 + [3] * 5 + [4, 1] + [0] * 4
assert len(D) == 26


def efps(m):
    return min(m / 2, m - 4 * m * m / N ** 2)


assert all(d <= 25 - m and d <= efps(m) + 1e-9 for m, d in enumerate(D))
assert math.isclose(efps(12.5), 6.25) and math.isclose(efps(20), 4) and math.isclose(efps(25), 0, abs_tol=1e-9)


def check(vertices, edges, m):
    assert len(vertices) == N and len(edges) == m and not has_clique(vertices, edges, 3)
    assert distance(vertices, edges) == D[m]


PARTS, PENT = blowup(2)
check([v for p in PARTS for v in p], PENT, 20)
K45 = [(i, 4 + j) for i in range(4) for j in range(5)]
check(list(range(10)), [e for e in K45 if e != (0, 4)] + [(9, 0), (9, 4)], 21)
check(list(range(10)), [(i, 5 + j) for i in range(5) for j in range(5)], 25)

ALT = ("A plot with the number m of edges from 0 to 25 across and the number of deletions from 0 to 10 up. The dots "
       "form steps of height 0, 1, 2 and 3 and reach 4 at m equal to 20, then fall to 1 at 21 and to 0 from 22 on. A "
       "dashed line falls to 0 at 25. A curve rises to 6.25 at 12.5 and falls to 0 at 25, and touches the dot at 20.")


@figure("d7-tstb-landscape", size=(FULL, 2.7), aspect="auto", alt=ALT)
def landscape(c):
    c.axes(0, 25, 0, 10, xlabel="m", ylabel="D", xticks=[5, 10, 15, 20, 25], yticks=[2, 4, 6, 8, 10])
    c.path([(15, 10), (25, 0)], color="series2", width=style.CURVE, dash="dashed")
    c.curve([(12.5 * k / 100, efps(12.5 * k / 100)) for k in range(101)]
            + [(12.5 + 12.5 * k / 100, efps(12.5 + 12.5 * k / 100)) for k in range(1, 101)], color="series1")
    c.label((16.6, 8.4), "25-m", pos="right", color="series2")
    c.label((7.0, 3.5), "m/2", pos="above left", color="series1")
    c.label((16.4, efps(16.4)), r"m-\frac{m^2}{25}", pos="below left", color="series1")
    marks = {20: ("A", "above right"), 21: ("B", "below left"), 25: ("C", "above right")}
    for m, d in enumerate(D):
        c.point((m, d), r=2.6 if m in marks else 1.7)
    for m, (t, pos) in marks.items():
        c.text((m, D[m]), t, pos=pos)
