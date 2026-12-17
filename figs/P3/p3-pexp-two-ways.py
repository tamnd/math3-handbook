"""P3, Chapter 2, fig:pexp-two-ways. One mean, E[X^2] = 2 for an exponential X, as two integrals.

(a) On the sample space (0, 1) with Lebesgue measure, X(ω) = -log(1 - ω) is exponential, and E[X^2] is the area
under ω -> X(ω)^2; the graph is cut at height 6, and the area above the cut, near ω = 1, is part of the mean. (b)
Against the law, E[X^2] is the area under x -> x^2 e^{-x} on [0, ∞). The program checks both areas by the midpoint
rule: the first with 10^6 cells is within 10^-3 of 2, and the second on [0, 40] is within 10^-6 of 2.
"""

import math

from mhb.figlib import FULL, figure

N = 10 ** 6
over_omega = sum(math.log1p(-(i + 0.5) / N) ** 2 for i in range(N)) / N
h = 40 / N
against_law = sum(((i + 0.5) * h) ** 2 * math.exp(-(i + 0.5) * h) * h for i in range(N))
assert abs(over_omega - 2) < 1e-3 and abs(against_law - 2) < 1e-6
# the part of the first area above the cut at 6, where X^2 > 6, that is ω > 1 - e^{-sqrt 6}
CUT = 6.0
w_cut = 1 - math.exp(-math.sqrt(CUT))

ALT = ("Two panels. (a) On the unit interval, a curve that starts at 0 and rises slowly, then steeply near 1, "
       "cut at height 6; the area under it is shaded. (b) On [0, 10], a hump that rises from 0 to a top of about "
       "0.54 at x = 2 and falls slowly; the area under it is shaded. Both areas are 2.")


def g_omega(w):
    return math.log1p(-w) ** 2


def g_law(x):
    return x * x * math.exp(-x)


@figure("p3-pexp-two-ways", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def two_ways(a, b):
    a.axes(0, 1, 0, CUT, xlabel=r"\omega", ylabel="", xticks=[0.5, 1], yticks=[2, 4, 6], origin=(0, 0),
           over=0.06)
    pts = [(i / 400 * w_cut, g_omega(i / 400 * w_cut)) for i in range(401)]
    a.region([(0, 0)] + pts + [(1, CUT), (1, 0)], color="accent")
    a.curve(pts + [(1, CUT)], color="accent")
    a.label((0.45, 3.6), r"X(\omega)^2", size="footnotesize")
    a.caption = r"over $\Omega = (0, 1)$"
    b.axes(0, 10, 0, 0.6, xlabel="x", ylabel="", xticks=[2, 4, 6, 8], yticks=[0.2, 0.4], origin=(0, 0),
           over=0.06)
    pts = [(i / 40, g_law(i / 40)) for i in range(401)]
    b.region([(0, 0)] + pts + [(10, 0)], color="accent")
    b.curve(pts, color="accent")
    b.label((5.2, 0.42), r"x^2 e^{-x}", size="footnotesize")
    b.caption = "against the law"
