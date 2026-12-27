"""N15, Chapter 9, fig:ochr-degree. The zeros of W_q in the disc D and the degrees in Step 3 for k = 5, k' = 2."""

import numpy as np

from mhb.figlib import FULL, figure

K, K1 = 5, 2
K2 = K - K1
C = np.array([0.35, 0.2])
OTHER = np.array([[-0.5, 0.35], [-0.25, -0.5], [0.4, -0.55]])
assert len(OTHER) == K2 and all(np.hypot(*p) < 1 for p in OTHER)
# the bounds: r_i, W''r_i and b_q W'' in z_n
BARS = [("W_q = W'W''", K), ("r_i", K1 - 1), ("W''r_i", K2 + K1 - 1), ("b_qW''", K1 - 1 + K - K1)]
assert BARS[2][1] == K - 1 and BARS[3][1] == K - 1

ALT = ("Two panels. On the left, a disc D with a point c n that has a ring around it and counts twice, and three other "
       "points. On the right, four horizontal bars for degrees. The first has length 5, made of 2 and 3. The second "
       "has length 1, the third and the fourth have length 4.")


@figure("n15-ochr-degree", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.9), alt=ALT)
def draw(a, b):
    a.view(-1.1, 1.1, -1.1, 1.1)
    a.circle((0, 0), 1, color="ink", width=0.9)
    a.point(tuple(C), color="accent", r=2.4)
    a.circle(tuple(C), 0.13, color="accent", width=0.9)
    a.label(tuple(C), "c_n", pos="right", gap=8)
    for p in OTHER:
        a.point(tuple(p), color="ink", r=2.2)
    a.label((-0.55, -0.1), "D", pos="left", gap=2)
    b.view(-2.1, 5.6, -0.2, 4.35)
    for i, (name, length) in enumerate(BARS):
        y = 3.4 - i
        b.label((-0.15, y + 0.22), name, pos="left", size="footnotesize", gap=2)
        if i == 0:
            b.polygon([(0, y), (K1, y), (K1, y + 0.45), (0, y + 0.45)], fill="accent", opacity=0.55)
            b.polygon([(K1, y), (K, y), (K, y + 0.45), (K1, y + 0.45)], fill="muted", opacity=0.45)
        else:
            b.polygon([(0, y), (length, y), (length, y + 0.45), (0, y + 0.45)], fill="accent", opacity=0.25)
    for x in (0, K1, K):
        b.segment((x, 0.1), (x, 4.0), color="muted", width=0.5, dash="dashed")
    for x, t in ((0, "0"), (K1, "k'"), (K, "k")):
        b.label((x, 4.0), t, pos="above", size="footnotesize", gap=2)
    a.caption = "zeros over one point"
    b.caption = "degrees"
