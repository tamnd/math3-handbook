"""P2, Chapter 7, fig:conj-gamma-poisson (03-conj-families.md). Prior and posterior for the horse-kick rate.

Bortkiewicz's data (conjkit.HORSE) have 122 deaths in 200 corps-years. From the prior Gamma(2, 2) the posterior is
Gamma(124, 202). The program asserts its mean 0.614 and standard deviation 0.055, and draws the prior density times 10
so that both curves have peaks of about the same height.
"""

import math

from conjkit import HORSE_N, HORSE_SUM, gamma_pdf, graph

from mhb.figlib import FULL, figure, style

A, R = 2 + HORSE_SUM, 2 + HORSE_N
assert (A, R) == (124, 202)
assert round(A / R, 3) == 0.614 and round(math.sqrt(A) / R, 3) == 0.055
MLE = HORSE_SUM / HORSE_N
assert MLE == 0.61

ALT = ("The rate lambda from 0 to 3 across. A dashed wide hump with its top at 0.5 spreads over the whole range. A tall "
       "solid narrow peak sits at 0.614, next to a thin vertical line at 0.61.")


@figure("p2-conj-gamma-poisson", size=(FULL, 2.0), aspect="auto", alt=ALT)
def gamma_poisson(a):
    a.axes(0, 3, 0, 8.5, xlabel=r"\lambda", ylabel="density", xticks=[0, 0.61, 1, 2, 3], yticks=[2, 4, 6, 8],
           origin=(0, 0), zero="", over=0.1)
    a.curve(graph(lambda x: 10 * gamma_pdf(x, 2, 2), 0, 3), color="muted", width=style.VECTOR, dash="dashed")
    a.segment((MLE, 0), (MLE, 7.6), color="ink", width=style.CONSTR)
    a.curve(graph(lambda x: gamma_pdf(x, A, R), 0, 3, 1500), color="accent", width=style.CURVE)
    a.label((2.0, 2.4), r"10 \times \operatorname{Gamma}(2, 2)", pos="above", color="muted")
    a.label((0.72, 1.4), r"\operatorname{Gamma}(124, 202)", pos="right", color="accent")
