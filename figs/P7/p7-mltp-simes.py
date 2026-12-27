"""P7, Chapter 9, fig:mltp-simes. The region of Simes for two p-values and alpha = 0.4: the smaller one is at most 0.2, or
the larger one is at most 0.4. The L-shaped part is Bonferroni's rule. The program checks the area 0.4.
"""

from mhb.figlib import figure

A = 0.4
H = A / 2
BONFERRONI = 1 - (1 - H) ** 2
EXTRA = (A - H) ** 2
assert abs(BONFERRONI - 0.36) < 1e-12 and abs(EXTRA - 0.04) < 1e-12 and abs(BONFERRONI + EXTRA - A) < 1e-12

ALT = ("The unit square. A light band along the left side and the bottom side has the width 0.2. In the corner between the two bands, a "
       "darker small square goes from 0.2 to 0.4 in both directions.")


@figure("p7-mltp-simes", size=(3.0, 2.8), alt=ALT)
def simes(c):
    c.region([(0, 0), (1, 0), (1, H), (H, H), (H, 1), (0, 1)])
    c.region([(H, H), (A, H), (A, A), (H, A)], k=0.45)
    c.axes(0, 1, 0, 1, xlabel="p_1", ylabel="p_2", xticks=[H, A, 1], yticks=[H, A, 1], over=0.08)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5)
    c.path([(1, H), (A, H), (A, A), (H, A), (H, 1)], color="accent", width=1.0)
    c.construction((0, 0), (1, 1), dash="dashed")
    c.label((0.6, H / 2), "0.36", pos="center", size="footnotesize")
    c.label((0.46, 0.31), "0.04", pos="right", size="footnotesize")
