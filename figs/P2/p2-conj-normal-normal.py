"""P2, Chapter 7, fig:conj-normal-normal (03-conj-families.md). Normal prior, normal likelihood, normal posterior.

Known sigma = 4, prior N(1000, 9), nine bags with the mean 1004.2. The posterior precision is 1/9 + 9/16, so the
posterior variance is 1.485 and the mean is 1003.51 with the data weight 0.835. The program asserts these values.
"""

import math

from conjkit import graph, norm_pdf

from mhb.figlib import FULL, figure, style

PRIOR_M, PRIOR_V, SIGMA2, N, XBAR = 1000, 9, 16, 9, 1004.2
POST_V = 1 / (1 / PRIOR_V + N / SIGMA2)
WD = (N / SIGMA2) * POST_V
POST_M = (1 - WD) * PRIOR_M + WD * XBAR
assert round(POST_V, 3) == 1.485 and round(POST_M, 2) == 1003.51 and round(WD, 3) == 0.835

ALT = ("Grams from 990 to 1010 across. A low wide dashed bell centred at 1000, a dotted bell centred at 1004.2, and a "
       "taller solid bell centred at 1003.5, the narrowest of the three.")


@figure("p2-conj-normal-normal", size=(FULL, 2.0), aspect="auto", alt=ALT)
def normal_normal(a):
    a.axes(990, 1011, 0, 0.36, xlabel=r"\mu", ylabel="density", xticks=[990, 1000, 1004.2, 1010],
           xticklabels=["990", "1000", "1004.2", "1010"], yticks=[0.1, 0.2, 0.3], origin=(990, 0), zero="",
           over=0.02)
    a.curve(graph(lambda x: norm_pdf(x, PRIOR_M, 3), 990, 1010), color="muted", width=style.VECTOR, dash="dashed")
    a.curve(graph(lambda x: norm_pdf(x, XBAR, 4 / 3), 990, 1010), color="ink", width=style.VECTOR, dash="dotted")
    a.curve(graph(lambda x: norm_pdf(x, POST_M, math.sqrt(POST_V)), 990, 1010), color="accent", width=style.CURVE)
    a.text((995.2, 0.135), "prior", pos="left")
    a.text((1006.2, 0.27), "likelihood", pos="right")
    a.text((1001.6, 0.3), "posterior", pos="left", color="accent")
