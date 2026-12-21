"""P2, Chapter 7, fig:conj-jeffreys (07-conj-priors.md). The Jeffreys prior for a binomial p beside the uniform prior.

The Fisher information of one trial is 1 / (p(1 - p)), so the Jeffreys prior is proportional to p^(-1/2) (1 - p)^(-1/2),
the Beta(1/2, 1/2) density 1 / (pi sqrt(p (1 - p))). The program asserts that this density equals the normalized root of
the information and that its value at 1/2 is 2/pi; the curve is cut where it passes the height 4.
"""

import math

from conjkit import beta_pdf, graph

from mhb.figlib import FULL, figure, style

for p in (0.1, 0.3, 0.5, 0.8):
    assert abs(beta_pdf(p, 0.5, 0.5) - math.sqrt(1 / (p * (1 - p))) / math.pi) < 1e-12
assert abs(beta_pdf(0.5, 0.5, 0.5) - 2 / math.pi) < 1e-12
X0 = (1 - math.sqrt(1 - 4 / (16 * math.pi ** 2))) / 2
assert abs(beta_pdf(X0, 0.5, 0.5) - 4) < 1e-9

ALT = ("Over p from 0 to 1, a dashed flat line at height 1 and a solid U-shaped curve, lowest at 0.64 in the middle "
       "and rising steeply near 0 and near 1.")


@figure("p2-conj-jeffreys", size=(FULL, 1.9), aspect="auto", alt=ALT)
def jeffreys(a):
    a.axes(0, 1, 0, 4.3, xlabel="p", ylabel="density", xticks=[0, 0.5, 1], yticks=[1, 2, 3, 4], origin=(0, 0),
           zero="", over=0.05, halo=True)
    a.segment((0, 1), (1, 1), color="muted", width=style.VECTOR, dash="dashed")
    a.curve(graph(lambda p: beta_pdf(p, 0.5, 0.5), X0, 1 - X0, 400), color="accent", width=style.CURVE)
    a.label((0.3, 2 / math.pi), r"\operatorname{Beta}(\tfrac12, \tfrac12)", pos="below", color="accent", halo=True)
    a.text((0.5, 1.0), "uniform", pos="above", halo=True)
