"""A2, Chapter 13, fig:man-perron-cone. A positive matrix squeezes the positive quadrant onto the Perron ray.

Panel (a): A = [[1, 1], [1/4, 1]] has the eigenvalues 3/2 and 1/2, and the Perron vector (2, 1). The image A(Q)
of the quadrant Q is the cone between the columns (1, 1/4) and (1, 1), and A^2(Q) and A^3(Q) are thinner cones; all
of them contain the Perron ray. Panel (b): the power method x_{k+1} = B x_k / sum(B x_k) for the 4 x 4
matrix B below, from x_0 = (1, 1, 1, 1) / 4. The smallest and the largest of the ratios (B x_k)_i / (x_k)_i are the
two curves, and they close in on the Perron root r = 3.548 from both sides. At k = 0 they are the smallest and the
largest row sums, 3 and 4. The program checks these numbers and that each pair of bounds holds r between them.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

A = np.array([[1.0, 1.0], [0.25, 1.0]])
PERRON = np.array([2.0, 1.0]) / np.sqrt(5)
assert np.allclose(A @ PERRON, 1.5 * PERRON)
R0 = 2.4                                            # the length of the drawn rays

B = np.array([[1, 2, 0, 1], [0, 1, 2, 0], [1, 0, 1, 2], [2, 0, 1, 0]], float)
ROOT = max(abs(np.linalg.eigvals(B)))
assert abs(ROOT - 3.548) < 5e-4
LO, HI = [], []
x = np.ones(4) / 4
for k in range(13):
    q = (B @ x) / x
    LO.append(q.min())
    HI.append(q.max())
    x = B @ x
    x /= x.sum()
assert LO[0] == 3 and HI[0] == 4
assert all(lo <= ROOT + 1e-12 <= hi + 2e-12 for lo, hi in zip(LO, HI, strict=True))
assert HI[12] - LO[12] < 5e-4


def cone(m):
    """The two edge directions of the cone m(Q), as unit vectors."""
    return [m[:, j] / np.linalg.norm(m[:, j]) for j in range(2)]


CONES = [cone(np.linalg.matrix_power(A, k)) for k in (1, 2, 3)]
SLOPES = [sorted(e[1] / e[0] for e in c) for c in CONES]
assert all(s[0] < 0.5 < s[1] for s in SLOPES)
assert all(SLOPES[k][0] < SLOPES[k + 1][0] and SLOPES[k + 1][1] < SLOPES[k][1] for k in range(2))

ALT = ("Two panels. Left: the first quadrant of the plane, with three nested shaded wedges from the origin, each "
       "thinner and darker than the one before, around a ray in the direction (2, 1), the Perron vector. Right: "
       "two curves against k from 0 to 12, one falling from 4 and one rising from 3, which meet at the dashed line "
       "at height 3.548.")


@figure("a2-man-perron-cone", size=(FULL, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def perron_cone(a, b):
    a.axes(0, 2.6, 0, 2.6, xlabel="", ylabel="", xticks=[], yticks=[], zero="")
    for (u, v), k in zip(CONES, [0.88, 0.76, 0.6], strict=True):
        a.polygon([(0, 0), tuple(R0 * u), tuple(R0 * v)], fill=tint("accent", k), color="accent",
                  width=style.CONSTR)
    a.arrow((0, 0), tuple(2.5 * PERRON), color="ink", width=style.VECTOR)
    a.label(tuple(2.5 * PERRON), "x = (2, 1)", pos="right", size="footnotesize")
    a.label(tuple(R0 * CONES[0][1]), "A(Q)", pos="above right", size="footnotesize")
    a.label((2.4, 2.4), "Q", pos="below left", size="footnotesize")
    b.axes(0, 12, 2.8, 4.2, xlabel="k", ylabel="", xticks=[0, 4, 8, 12], yticks=[3, 3.548, 4],
           yticklabels=["3", "r", "4"], origin=(0, 2.8), zero="", over=0.3)
    b.segment((0, ROOT), (12, ROOT), color="muted", width=style.VECTOR, dash="dashed")
    b.polyline(list(enumerate(HI)), color="accent", width=style.CURVE)
    b.polyline(list(enumerate(LO)), color="accent", width=style.CURVE)
    for k in range(13):
        b.point((k, HI[k]), color="accent", r=1.3)
        b.point((k, LO[k]), color="accent", r=1.3)
    b.label((2, HI[2]), r"\max_i \frac{(Bx)_i}{x_i}", pos="above right", size="footnotesize")
    b.label((2, LO[2]), r"\min_i \frac{(Bx)_i}{x_i}", pos="below right", size="footnotesize")
    a.caption = r"$A(Q) \supset A^2(Q) \supset A^3(Q)$"
    b.caption = r"the bounds of Collatz and Wielandt"
