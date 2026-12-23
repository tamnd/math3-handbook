"""D7, Chapter 2, fig:esst-average. The quotient of ex(n, H) and the number of pairs for three graphs.

The method: ex(n, K_4) = t_3(n) and ex(n, K_3) = t_2(n) are computed from the sizes of the parts of the Turán graph,
and ex(n, K_{1,3}) = n for n >= 4. The program checks with fractions that each quotient does not increase and stays
above its limit 2/3, 1/2 or 0.
"""

from fractions import Fraction as F
from math import comb

from mhb.figlib import FULL, figure


def turan(n, r):
    parts = [(n + i) // r for i in range(r)]
    return comb(n, 2) - sum(comb(p, 2) for p in parts)


NS = range(4, 31)
DATA = {"K_4": ([F(turan(n, 3), comb(n, 2)) for n in NS], F(2, 3), "series1"),
        "K_3": ([F(turan(n, 2), comb(n, 2)) for n in NS], F(1, 2), "series2"),
        "K_{1,3}": ([F(n, comb(n, 2)) for n in NS], F(0), "series3")}
assert turan(8, 3) == 21 and turan(8, 2) == 16
for q, lim, _ in DATA.values():
    assert all(x >= y for x, y in zip(q, q[1:])) and q[-1] > lim

ALT = ("Three falling sequences of points for n from 4 to 30. The quotient for the graph with 4 vertices and all pairs "
       "falls from 0.83 to 0.69, near its dashed limit 2/3. The one for the triangle falls from 0.67 to 0.52, near "
       "1/2. The one for the star falls from 0.67 to 0.07, near 0.")


@figure("d7-esst-average", size=(FULL, 2.7), aspect="auto", alt=ALT)
def average(c):
    c.axes(4, 31, 0, 0.6, xlabel="n", ylabel=r"\operatorname{ex}(n, H) / \binom{n}{2}", xticks=[5, 10, 15, 20, 25, 30],
           yticks=[0, 0.5, 2 / 3], yticklabels=["0", "1/2", "2/3"], origin=(4, 0))
    for name, (q, lim, col) in DATA.items():
        if lim > 0:
            c.segment((4, float(lim)), (31, float(lim)), color=col, dash="dashed", width=0.8)
        pts = [(n, float(x)) for n, x in zip(NS, q)]
        c.curve(pts, color=col, width=0.8)
        for p in pts:
            c.point(p, color=col, r=1.4)
    c.label((12, float(DATA["K_4"][0][8])), "K_4", pos="above right", size="footnotesize", color="series1")
    c.label((12, float(DATA["K_3"][0][8])), "K_3", pos="above right", size="footnotesize", color="series2")
    c.label((12, float(DATA["K_{1,3}"][0][8])), "K_{1,3}", pos="above right", size="footnotesize", color="series3")
