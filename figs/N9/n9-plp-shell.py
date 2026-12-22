"""N9, Chapter 3, fig:plp-shell. The mean of 1/|x - a| over the sphere |x| = r in R^3, for |a| = 1.

It is 1/max(r, 1) by eq:plp-newton. The dots are means by the product rule of alg:plp-means with 8 Gauss heights and
16 angles. The program checks the Gauss rule on t^14 and checks that each dot is within 0.003 of the curve.
"""

import math

from mhb.figlib import WIDE, figure

M = 8
A = (0.0, 0.6, 0.8)


def gauss(m):
    """Nodes and weights of the Gauss-Legendre rule, by Newton's method for the Legendre polynomial."""
    out = []
    for i in range(m):
        t = math.cos(math.pi * (i + 0.75) / (m + 0.5))
        for _ in range(50):
            p, q = 1.0, t
            for k in range(2, m + 1):
                p, q = q, ((2 * k - 1) * t * q - (k - 1) * p) / k
            d = m * (t * q - p) / (t * t - 1)
            t -= q / d
        out.append((t, 2 / ((1 - t * t) * d * d)))
    return out


RULE = gauss(M)
assert abs(sum(w for _, w in RULE) - 2) < 1e-13
assert abs(sum(w * t ** 14 for t, w in RULE) - 2 / 15) < 1e-13


def mean(r):
    s = 0.0
    for t, w in RULE:
        for j in range(2 * M):
            f = math.pi * j / M
            x = (r * math.sqrt(1 - t * t) * math.cos(f), r * math.sqrt(1 - t * t) * math.sin(f), r * t)
            s += w / math.dist(x, A)
    return s / (4 * M)


assert f"{mean(0.5):.7f}" == "1.0000008" and f"{mean(2):.7f}" == "0.5000004"
DOTS = [0.2, 0.4, 0.6, 1.6, 2.0, 2.5, 3.0, 3.5]
assert all(abs(mean(r) - 1 / max(r, 1)) < 0.003 for r in DOTS)

ALT = ("A graph of the mean against the radius r from 0 to 4. It is constant at 1 up to r = 1, and then it falls like "
       "1/r: it is 1/2 at r = 2 and 1/4 at r = 4. Eight computed dots lie on the graph.")


@figure("n9-plp-shell", size=(WIDE * 0.85, 1.9), aspect="auto", alt=ALT)
def shell(c):
    c.axes(0, 4, 0, 1.25, xlabel="r", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1],
           yticklabels=[r"\frac12", "1"], over=0.15)
    c.helper((1, 0), (1, 1))
    c.path([(0, 1), (1, 1)] + [(1 + i / 60, 1 / (1 + i / 60)) for i in range(1, 181)], color="accent", width=1.1)
    for r in DOTS:
        c.point((r, mean(r)), color="ink", r=1.5)
    c.label((2.25, 1 / 2.25), r"\frac1r", pos="above right", size="footnotesize", color="accent", gap=3)
