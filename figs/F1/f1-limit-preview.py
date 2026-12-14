"""F1, Chapter 2, fig:quant-limit-preview. The points 1/n, the band of half-width 0.15 around 0, and the index N = 7.

The program computes N as the least index from which every plotted point lies in the band, and checks it is 7,
the least natural number greater than 1/0.15.
"""

import math

from mhb.figlib import BACK, WIDE, figure, tint

EPS, NMAX = 0.15, 20
SX, SY = 0.2, 2.4
A = {n: 1 / n for n in range(1, NMAX + 1)}
N = min(n for n in A if all(A[m] < EPS for m in A if m >= n))
assert N == 7 == math.floor(1 / EPS) + 1

ALT = ("Axes with n across from 0 to 20 and the value up from minus 0.15 to 1. Dots at the heights 1 over n. A "
       "shaded band between minus epsilon and epsilon, with epsilon 0.15. A dashed vertical line at n equals 7; "
       "from there on every dot lies in the band, and those dots are in the accent colour.")


@figure("f1-limit-preview", size=(WIDE, 2.2), alt=ALT)
def limit(c):
    x1 = SX * (NMAX + 0.8)
    c.polygon([(0, -EPS * SY), (x1, -EPS * SY), (x1, EPS * SY), (0, EPS * SY)], color=None,
              fill=tint("accent", 0.8), layer=BACK)
    c.axes(0, x1, -0.5, SY * 1.05, xlabel="n", ylabel="a_n", xticks=[SX * k for k in (1, 5, 10, 15, 20)],
           xticklabels=["1", "5", "10", "15", "20"], yticks=[SY * 1], yticklabels=["1"])
    c.segment((SX * N, -0.5), (SX * N, SY * 0.7), color="muted", dash="dashed", width=0.6)
    c.label((SX * N, SY * 0.7), "N = 7", pos="above", size="footnotesize")
    c.label((x1, EPS * SY), r"\varepsilon", pos="right", size="footnotesize")
    c.label((x1, -EPS * SY), r"-\varepsilon", pos="right", size="footnotesize")
    for n, a in A.items():
        c.point((SX * n, SY * a), color="accent" if n >= N else "ink", r=2.0)
