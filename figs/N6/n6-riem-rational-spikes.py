"""N6, Chapter 1, fig:riem-rational-spikes. Step by step to the Dirichlet function.

The rationals of [0, 1] in the order of their denominators: r_1 = 0, r_2 = 1, r_3 = 1/2, r_4 = 1/3, r_5 = 2/3,
r_6 = 1/4, r_7 = 3/4, r_8 = 1/5, and so on. The function f_n is 1 at r_1, ..., r_n and 0 elsewhere.
The panels show f_3, f_7 and f_23 (all rationals with denominator at most 2, 4 and 8), each with integral 0, and
the pointwise limit D, which is 1 on the rationals and 0 on the irrationals. D is drawn as two dotted lines.

The program lists the rationals in lowest terms and checks the counts 3, 7, 23 and the first eight terms.
"""

from fractions import Fraction
from math import gcd

from mhb.figlib import FULL, figure


def heights(qmax):
    out = [Fraction(0), Fraction(1)]
    for q in range(2, qmax + 1):
        out += [Fraction(p, q) for p in range(1, q) if gcd(p, q) == 1]
    return out


R = heights(8)
assert len(heights(2)) == 3 and len(heights(4)) == 7 and len(R) == 23
assert R[:8] == [Fraction(0), Fraction(1), Fraction(1, 2), Fraction(1, 3), Fraction(2, 3), Fraction(1, 4),
                 Fraction(3, 4), Fraction(1, 5)]
NS = [3, 7, 23]
ALT = ("Four small panels over [0, 1]. The first three show functions that are 0 except at 3, 7 and 23 points, "
       "where a dot sits at height 1 above a hole in the line y = 0. The last panel shows two dotted horizontal "
       "lines at heights 0 and 1, for the Dirichlet function.")


@figure("n6-riem-rational-spikes", size=(FULL, 1.45), panels=4, share=False, aspect="auto", alt=ALT)
def spikes(*ps):
    for p in ps:
        p.axes(0, 1.1, 0, 1.15, xlabel="", ylabel="", xticks=[1], yticks=[1], xticklabels=["1"],
               yticklabels=["1"], over=0.12)
    for p, n in zip(ps, NS):
        pts = sorted(float(r) for r in R[:n])
        p.segment((0, 0), (1, 0), color="accent", width=1.1)
        for x in pts:
            p.helper((x, 0), (x, 1))
            p.point((x, 1), color="accent", r=1.4)
            p.point((x, 0), color="accent", hollow=True, r=1.2)
        p.caption = f"$f_{{{n}}}$"
    d = ps[3]
    d.segment((0, 1), (1, 1), color="accent", width=1.1, dash="dotted")
    d.segment((0, 0), (1, 0), color="accent", width=1.1, dash="dotted")
    d.caption = r"$D = \lim f_n$"
