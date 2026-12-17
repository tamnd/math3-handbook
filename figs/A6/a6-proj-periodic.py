"""A6, Chapter 3, fig:proj-periodic. The periodic resolution ... -> R -> R -> R -> k -> 0 of k over R = k[x]/(x^2).

Each copy of R is drawn as its basis 1, x (over k). Multiplication by x sends 1 to x and x to x^2 = 0, and the
augmentation R -> k sends 1 to 1 and x to 0. The program checks, with the matrix of x on the basis (1, x) and the
row of the augmentation, that x^2 = 0, that x has rank 1, that its kernel and its image are both the line of x,
and that the kernel of the augmentation is that line too, so the sequence is exact at every place and never stops.
"""

import numpy as np

from mhb.figlib import FULL, figure

MX = np.array([[0, 0], [1, 0]])                  # columns: x * 1 = x, x * x = 0, on the basis (1, x)
EPS = np.array([[1, 0]])                         # 1 -> 1, x -> 0
assert (MX @ MX == 0).all() and np.linalg.matrix_rank(MX) == 1
LINE = np.array([0, 1])                          # the line of x
assert (MX @ LINE == 0).all() and (MX @ np.array([1, 0]) == LINE).all()        # ker x = im x = k x
assert (EPS @ LINE == 0).all() and np.linalg.matrix_rank(EPS) == 1 and (EPS @ MX == 0).all()
# exact at each R: dim ker x (= 2 - 1) equals rank x; at the R before k: dim ker eps (= 2 - 1) equals rank x

ALT = ("A row of four boxes, each a copy of R with two dots, 1 at the top and x at the bottom, then k with one dot 1, "
       "then 0. Dots of ellipsis stand at the left end, with an arrow in the accent colour into the x of the first "
       "box. Between two neighbouring boxes an arrow in the accent colour goes from the 1 of the left box down to "
       "the x of the right box: multiplication by x. The x dots are drawn in the accent colour; each is the kernel "
       "and the image at its place. From the last copy of R a plain arrow goes from 1 to the 1 of k, the "
       "augmentation.")


STEP = 2.0


@figure("a6-proj-periodic", size=(FULL, 1.5), alt=ALT)
def periodic(c):
    xs = [STEP * k for k in range(4)]
    for k, x in enumerate(xs):
        c.rounded_rect(x - 0.45, -0.4, x + 0.45, 1.4, 0.15, color="muted", width=0.5)
        c.point((x, 1.0), "1", pos="right", r=2.0)
        c.point((x, 0.0), "x", pos="right", color="accent", lcolor="accent", r=2.0)
        c.label((x, -0.75), "R", pos="center")
        if k + 1 < len(xs):
            c.arrow((x + 0.12, 0.92), (xs[k + 1] - 0.12, 0.08), color="accent", width=0.8)
            c.label((x + STEP / 2, 0.5), r"\cdot x", pos="above right", color="accent", size="footnotesize")
    c.label((-1.25, 0.75), r"\cdots", pos="center")
    c.arrow((-0.95, 0.6), (-0.12, 0.08), width=0.8, color="accent")
    xk = xs[-1] + STEP
    c.rounded_rect(xk - 0.45, 0.6, xk + 0.45, 1.4, 0.15, color="muted", width=0.5)
    c.point((xk, 1.0), "1", pos="right", r=2.0)
    c.label((xk, -0.75), "k", pos="center")
    c.arrow((xs[-1] + 0.3, 1.0), (xk - 0.12, 1.0), width=0.8)
    c.label((xs[-1] + STEP / 2, 1.15), r"\varepsilon", pos="above", size="footnotesize")
    c.label((xk + 1.2, 1.0), "0", pos="center")
    c.arrow((xk + 0.55, 1.0), (xk + 1.0, 1.0), width=0.6)
    c.label((xs[1] + STEP / 2, -1.25), r"\ker(\cdot x) = \operatorname{im}(\cdot x) = k\,x", pos="center",
            color="accent", size="footnotesize")
