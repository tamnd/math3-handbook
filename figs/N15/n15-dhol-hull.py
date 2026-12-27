"""N15, Chapter 3, fig:dhol-hull. Two hulls of the same torus, in the plane of |z| and |w|.

The program checks with monomials z^j w^k that the points of the rectangle satisfy the inequalities for j, k >= 0, and
that a negative k leaves only the segment |w| = 2.
"""

import numpy as np

from mhb.figlib import WIDE, figure

rng = np.random.default_rng(3)
p = np.column_stack([rng.random(300), 2 * rng.random(300)])
J, K = np.meshgrid(np.arange(6), np.arange(6))
for x, y in p:
    assert np.all(x**J * y**K <= 2.0**K + 1e-12)
assert np.all(1 / p[:, 1] > 1 / 2)
assert np.all(rng.random(50)[:, None] ** np.arange(6) * 2.0 ** np.arange(6) <= 2.0 ** np.arange(6))

ALT = ("Two charts with the axes |z| and |w|. In both the point K has the coordinates (1, 2). Left: the filled "
       "rectangle from the origin to K is the hull. Right: the hull is the horizontal segment from (0, 2) to K. The "
       "axis |w| = 0 is dashed in this chart, and its label is w = 0.")


@figure("n15-dhol-hull", size=(WIDE, 2.2), panels=2, alt=ALT)
def hull(a, b):
    a.view(-0.35, 2.1, -0.45, 2.75)
    b.view(-0.35, 2.1, -0.45, 2.75)
    a.region([(0, 0), (1, 0), (1, 2), (0, 2)], k=0.75, edge="accent", width=1.2)
    a.axes(0, 1.7, 0, 2.4, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(1,), yticks=(1, 2), zero="",
           over=0.08)
    a.label((0.5, 1), r"\hat K", pos="center", color="accent")
    b.axes(0, 1.7, 0, 2.4, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(1, 2), zero="",
           over=0.08)
    b.segment((0, 0), (1.62, 0), color="white", width=2.4)
    b.segment((0, 0), (1.62, 0), color="ink", width=1.2, dash="dashed")
    b.label((0.8, 0), "w = 0", pos="above", size="footnotesize")
    b.segment((0, 2), (1, 2), color="accent", width=2.2)
    b.label((0.5, 2), r"\hat K_\Omega", pos="below", color="accent")
    for c in (a, b):
        c.point((1, 2), "K", pos="right", r=2.4)
    a.caption, b.caption = "in the whole space", "without the line"
