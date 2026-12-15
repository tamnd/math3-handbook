"""P1, Chapter 10, fig:lln-modes. The implications between the three modes of convergence.

Three boxes: almost surely, in probability, in distribution. Solid arrows from left to right are the implications of
prop:as-implies-probability and prop:lln-probability-implies-distribution. Crossed arrows from right to left are
the implications that fail, labelled by the examples ex:lln-typewriter and ex:lln-flip. A dashed arrow above goes
from convergence in probability back to almost sure convergence, under the summable condition of
lem:lln-fast-convergence. The layout is fixed by hand; the program checks that the boxes do not overlap.
"""

from mhb.figlib import FULL, figure, style

W, H = 2.3, 0.8
X = [0.0, 3.6, 7.2]
assert all(X[i + 1] - X[i] > W + 0.8 for i in range(2))
NAMES = ["almost surely", "in probability", "in distribution"]

ALT = ("Three boxes in a row: almost surely, in probability, in distribution. Solid arrows go from each box to the "
       "next one on its right. Crossed arrows go back from right to left, labelled typewriter and flip. A dashed "
       "arrow above goes from in probability back to almost surely, labelled: if the sum of the probabilities is "
       "finite.")


@figure("p1-modes-of-convergence", size=(FULL * 0.9, 1.7), aspect="equal", alt=ALT)
def modes(a):
    for x, name in zip(X, NAMES):
        a.rounded_rect(x - W / 2, -H / 2, x + W / 2, H / 2, 0.12, color="ink", width=style.VECTOR)
        a.text((x, 0), name, size="small")
    for i in range(2):
        x0, x1 = X[i] + W / 2 + 0.1, X[i + 1] - W / 2 - 0.1
        a.arrow((x0, 0.15), (x1, 0.15), width=style.VECTOR)
        a.arrow((x1, -0.15), (x0, -0.15), color="muted", width=style.VECTOR)
        m = (x0 + x1) / 2
        a.segment((m - 0.12, -0.27), (m + 0.12, -0.03), color="muted", width=style.VECTOR)
        a.segment((m - 0.12, -0.03), (m + 0.12, -0.27), color="muted", width=style.VECTOR)
        a.text((m, -0.3), ["typewriter", "flip"][i], pos="below", size="scriptsize", color="muted")
    a.path([(X[1], H / 2 + 0.08), (X[1] - 0.6, H / 2 + 0.6), (X[0] + 0.6, H / 2 + 0.6), (X[0], H / 2 + 0.08)],
           color="accent", width=style.VECTOR, dash="dashed", arrow="->", smooth=True)
    a.label(((X[0] + X[1]) / 2, H / 2 + 0.6), r"\text{if } \textstyle\sum_n \mathbb{P}(|X_n - X| > \varepsilon) < \infty",
            pos="above", size="scriptsize", color="accent")
