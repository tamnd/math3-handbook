"""P2, Chapter 7, fig:conj-opening (index.md). Prior, likelihood and posterior for 14 germinations in 20 seeds.

The prior is Beta(2, 2), the likelihood p^14 (1 - p)^6 scaled to area 1 is the Beta(15, 7) density, and the
posterior is Beta(16, 8). The program asserts the posterior mean 0.667, the chance P(p > 0.5) = 0.953 and the
maximum likelihood estimate 0.7 (the mode of the scaled likelihood).
"""

from conjkit import beta_cdf, beta_pdf, graph

from mhb.figlib import FULL, figure, style

assert abs(16 / 24 - 0.667) < 5e-4
assert round(1 - beta_cdf(0.5, 16, 8), 3) == 0.953
assert abs((15 - 1) / (15 + 7 - 2) - 0.7) < 1e-12

ALT = ("Three curves over p from 0 to 1. A low wide dashed hump centred at one half, the prior. A dotted hump "
       "peaking at 0.7, the likelihood. A solid hump, the tallest, peaking near 0.68, the posterior.")


@figure("p2-conj-opening", size=(FULL, 2.1), aspect="auto", alt=ALT)
def opening(a):
    a.axes(0, 1, 0, 4.4, xlabel="p", ylabel="density", xticks=[0, 0.5, 0.7, 1], yticks=[1, 2, 3, 4],
           origin=(0, 0), zero="", over=0.05, halo=True)
    a.curve(graph(lambda p: beta_pdf(p, 2, 2), 0, 1), color="muted", width=style.VECTOR, dash="dashed")
    a.curve(graph(lambda p: beta_pdf(p, 15, 7), 0, 1), color="ink", width=style.VECTOR, dash="dotted")
    a.curve(graph(lambda p: beta_pdf(p, 16, 8), 0, 1), color="accent", width=style.CURVE)
    a.text((0.2, 1.45), "prior", pos="center", halo=True)
    a.text((0.74, 3.6), "likelihood", pos="right", halo=True)
    a.text((0.6, 3.4), "posterior", pos="left", color="accent", halo=True)
