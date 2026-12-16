"""P2, Chapter 7, fig:conj-credible (04-conj-summaries.md). Equal-tailed and HPD intervals for Beta(3, 11).

The program finds the 95% equal-tailed interval from the quantiles and the HPD interval by golden section (conjkit.hpd,
the method of alg:conj-hpd). It asserts [0.050, 0.454], [0.032, 0.421], the lengths 0.404 and 0.389, and the equal
densities at the two ends of the HPD interval.
"""

from conjkit import beta_pdf, beta_q, graph, hpd

from mhb.figlib import FULL, figure, style

A, B = 3, 11
ET = (beta_q(0.025, A, B), beta_q(0.975, A, B))
HPD = hpd(lambda u: beta_q(u, A, B), 0.95)
assert [round(v, 3) for v in ET] == [0.050, 0.454] and round(ET[1] - ET[0], 3) == 0.404
assert [round(v, 3) for v in HPD] == [0.032, 0.421] and round(HPD[1] - HPD[0], 3) == 0.389
H = beta_pdf(HPD[0], A, B)
assert abs(H - beta_pdf(HPD[1], A, B)) < 1e-4

ALT = ("Two copies of a right-skewed density over p from 0 to 0.7 with its peak near 0.17. Left, the region from 0.050 "
       "to 0.454 is shaded. Right, the region from 0.032 to 0.421 is shaded, and a horizontal line meets the curve at "
       "both ends of the shaded region.")


def panel(a, lo, hi):
    a.axes(0, 0.7, 0, 4.4, xlabel="p", ylabel="", xticks=[round(lo, 3), round(hi, 3), 0.7],
           xticklabels=[f"{lo:.3f}", f"{hi:.3f}", "0.7"], yticks=[2, 4], origin=(0, 0), zero="", over=0.03)
    a.region([(lo, 0)] + graph(lambda p: beta_pdf(p, A, B), lo, hi) + [(hi, 0)], color="accent",
             k=style.REGION)
    a.curve(graph(lambda p: beta_pdf(p, A, B), 0, 0.7), color="ink", width=style.CURVE)


@figure("p2-conj-credible", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def credible(a, b):
    panel(a, *ET)
    a.caption = "equal-tailed, length 0.404"
    panel(b, *HPD)
    b.segment((0, H), (0.6, H), color="muted", width=style.CTRL, dash="dashed")
    b.caption = "HPD, length 0.389"
