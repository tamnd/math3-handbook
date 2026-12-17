"""P3, Chapter 2, fig:pexp-vallee-poussin. A test function G of de la Vallée-Poussin and two families.

(a) The convex functions G(x) = x log(1 + x) and G(x) = x^2 above the line y = x: G(x)/x tends to infinity, which is
what the criterion asks. (b) For the spikes X_n = n 1{U < 1/n}, E[G(X_n)] = G(n)/n = log(1 + n) grows without bound
for G(x) = x log(1 + x), and for each G with G(x)/x -> infinity it grows. For X_n = sqrt(n) 1{U < 1/n} and G(x) = x^2,
E[G(X_n)] = 1 for each n, so that family passes the test. The program checks these means by their formulas against
a direct sum over the two values of X_n.
"""

import math

from mhb.figlib import FULL, figure


def g_log(x):
    return x * math.log1p(x)


for n in range(1, 41):
    p = 1 / n
    assert abs(p * g_log(n) + (1 - p) * g_log(0) - math.log1p(n)) < 1e-12
    assert abs(p * math.sqrt(n) ** 2 - 1) < 1e-12

ALT = ("Two panels. (a) On [0, 4], the line y = x and two convex curves above it for large x, x log(1 + x) and "
       "x squared, which bend up away from the line. (b) Against n from 1 to 40, a curve log(1 + n) that keeps "
       "rising, for the spikes n 1{U < 1/n}, and a flat line at 1 for the spikes sqrt(n) 1{U < 1/n}.")


@figure("p3-pexp-vallee-poussin", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def vallee_poussin(a, b):
    a.axes(0, 4, 0, 8, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[2, 4, 6, 8], origin=(0, 0), over=0.1)
    xs = [i / 100 for i in range(401)]
    a.curve([(0, 0), (4, 4)], color="ink", width=0.8, dash="dashed")
    a.curve([(x, g_log(x)) for x in xs], color="accent")
    a.curve([(x, x * x) for x in xs if x * x <= 8], color="accent", dash="dashed")
    a.label((4, 4), "x", pos="right", size="footnotesize")
    a.label((4, g_log(4)), r"x \log(1 + x)", pos="above left", size="footnotesize")
    a.label((2.83, 8), "x^2", pos="left", size="footnotesize")
    a.caption = r"$G(x)/x \to \infty$"
    b.axes(0, 40, 0, 4, xlabel="n", ylabel="", xticks=[10, 20, 30, 40], yticks=[1, 2, 3, 4], origin=(0, 0),
           over=0.1)
    b.curve([(n, math.log1p(n)) for n in range(1, 41)], color="accent")
    b.curve([(1, 1), (40, 1)], color="accent", dash="dashed")
    b.text((1, 3.75), r"$n\,\mathbf{1}\{U < 1/n\}$, $G = x \log(1 + x)$", pos="right", size="footnotesize")
    b.text((12, 1), r"$\sqrt{n}\,\mathbf{1}\{U < 1/n\}$, $G = x^2$", pos="above right", size="footnotesize")
    b.caption = r"$\mathbb{E}[G(X_n)]$"
