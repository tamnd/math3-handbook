"""A10, Chapter 4, fig:drvf-universal. One step of the proof that effaceable delta functors are universal.

Two rows of the long exact sequences of T and S for 0 -> A -> B -> C -> 0 with T^{i+1}(A) -> T^{i+1}(B) equal to 0.
"""

from mhb.figlib import FULL, figure

ALT = ("Two rows. Top: T of degree i at B, then at C, then T of degree i plus 1 at A, then 0. Bottom: the same three "
       "groups for S. Vertical arrows f of degree i join the first two columns. A dashed colored arrow f of degree i "
       "plus 1 joins the third column.")

X = [0.0, 2.0, 4.2]


@figure("a10-drvf-universal", size=(FULL, 1.9), alt=ALT)
def universal(c):
    for y, t in ((1.4, "T"), (0.0, "S")):
        for x, s in zip(X, ("^i(B)", "^i(C)", "^{i+1}(A)")):
            c.label((x, y), t + s, pos="center")
        c.arrow((X[0] + 0.5, y), (X[1] - 0.5, y), color="ink", width=0.6)
        c.arrow((X[1] + 0.5, y), (X[2] - 0.65, y), color="ink", width=0.6, label=r"\delta_u", pos="above", at=0.5)
    c.arrow((X[2] + 0.65, 1.4), (5.7, 1.4), color="ink", width=0.6)
    c.label((5.9, 1.4), "0", pos="center")
    for x in X[:2]:
        c.arrow((x, 1.12), (x, 0.28), color="ink", width=0.6, label="f^i", pos="right", at=0.5)
    c.arrow((X[2], 1.12), (X[2], 0.28), color="accent", width=0.8, dash="dashed", label="f^{i+1}", pos="right", at=0.5)
