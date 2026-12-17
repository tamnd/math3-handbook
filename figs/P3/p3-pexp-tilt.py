"""P3, Chapter 2, fig:pexp-tilt. A fair coin reweighted into a biased coin by a density Z.

Ten fair tosses, and Q with dQ/dP = Z = (2p)^H (2(1 - p))^{10 - H} for p = 0.7, where H is the number of heads.
(a) Z as a function of H, on a log scale, with the level 1 dashed: Z is below 1 for H <= 6 and above 1 for H >= 7.
(b) The law of H under P, binomial (10, 1/2), and under Q, binomial (10, 0.7); each bar of the second is the bar of
the first times Z. The program checks with fractions that Z times the first law is the second, and that E_P[Z] = 1.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

N, P = 10, Fr(7, 10)
fair = [Fr(math.comb(N, h), 2 ** N) for h in range(N + 1)]
z = [(2 * P) ** h * (2 * (1 - P)) ** (N - h) for h in range(N + 1)]
biased = [math.comb(N, h) * P ** h * (1 - P) ** (N - h) for h in range(N + 1)]
assert all(f * w == b for f, w, b in zip(fair, z, biased))
assert sum(f * w for f, w in zip(fair, z)) == 1
assert max(h for h in range(N + 1) if z[h] < 1) == 6

ALT = ("Two panels. (a) Eleven dots for the density Z at H = 0, ..., 10 on a log scale, rising along a line from "
       "about 0.006 to about 29, crossing the dashed level 1 between 6 and 7. (b) Two sets of bars over 0 to 10: "
       "the binomial law with p = 1/2, centred at 5, and the binomial law with p = 0.7, centred at 7.")


@figure("p3-pexp-tilt", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def tilt(a, b):
    lz = [math.log10(float(w)) for w in z]
    a.axes(-0.5, 10.5, -2.6, 1.8, xlabel="H", ylabel="", xticks=[0, 5, 10], yticks=[-2, -1, 0, 1],
           yticklabels=["10^{-2}", "10^{-1}", "1", "10"], origin=(-0.5, -2.6), over=0.1)
    a.helper((-0.5, 0), (10.5, 0))
    a.curve([(h, v) for h, v in enumerate(lz)], color="accent", width=0.6)
    for h, v in enumerate(lz):
        a.point((h, v), color="accent", r=1.4)
    a.caption = r"the density $Z$ against $H$"
    a.label((3.0, -0.6), "Z", size="footnotesize")
    b.axes(-0.5, 10.5, 0, 0.3, xlabel="H", ylabel="", xticks=[0, 5, 10], yticks=[0.1, 0.2, 0.3], origin=(-0.5, 0),
           over=0.02)
    for h in range(N + 1):
        f, q = float(fair[h]), float(biased[h])
        b.region([(h - 0.38, 0), (h - 0.02, 0), (h - 0.02, f), (h - 0.38, f)], color="muted", k=0.6)
        b.region([(h + 0.02, 0), (h + 0.38, 0), (h + 0.38, q), (h + 0.02, q)], color="accent", k=0.4)
    b.text((1.0, 0.27), "fair", size="footnotesize", color="muted", pos="right")
    b.text((1.0, 0.23), r"$p = 0.7$", size="footnotesize", color="accent", pos="right")
    b.caption = r"the laws of $H$ under $\mathbb{P}$ and $\mathbb{Q}$"
