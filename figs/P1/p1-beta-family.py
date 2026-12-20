"""P1, Chapter 6, fig:cl-beta. Beta densities with several shapes.

Panel (a): the symmetric laws Beta(a, a) for a = 0.5, 1, 2 and 8: U-shaped, flat, a hump and a narrow hump around 1/2.
Panel (b): Beta(2, 5) and Beta(5, 2), mirror images under x -> 1 - x, with the means 2/7 and 5/7 marked. The density
is x^{a-1} (1 - x)^{b-1} / B(a, b) with B(a, b) = Gamma(a) Gamma(b) / Gamma(a + b). The program checks the means by
Simpson's rule against a / (a + b).
"""

import math

from mhb.figlib import FULL, figure, style


def beta_pdf(a, b):
    c = math.gamma(a + b) / (math.gamma(a) * math.gamma(b))
    return lambda x: c * x ** (a - 1) * (1 - x) ** (b - 1) if 0 < x < 1 else 0.0


def simpson(f, a, b, n=20000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if j % 2 else 2) * f(a + j * h) for j in range(1, n)))


for a, b in ((2, 5), (5, 2), (2, 2), (8, 8)):
    f = beta_pdf(a, b)
    assert abs(simpson(f, 0, 1) - 1) < 1e-9 and abs(simpson(lambda x: x * f(x), 0, 1) - a / (a + b)) < 1e-9

ALT = ("Two panels on 0 to 1. (a) Four symmetric curves: a U that rises to infinity at both ends, a flat line at 1, "
       "a hump of height 1.5 and a narrow hump of height about 3.1 at one half. (b) Two humps that are mirror images, "
       "one with its peak at one fifth and one with its peak at four fifths, with their means marked.")


@figure("p1-beta-family", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def beta_family(p, q):
    p.function(beta_pdf(0.5, 0.5), 0.005, 0.995, n=400, ymax=3.4, color="muted", width=style.VECTOR, dash="dashed")
    p.function(beta_pdf(1, 1), 0.001, 0.999, color="muted", width=style.VECTOR)
    p.function(beta_pdf(2, 2), 0, 1, color="accent", width=style.VECTOR, dash="dashed")
    p.function(beta_pdf(8, 8), 0, 1, color="accent", width=style.CURVE)
    p.label((0.96, beta_pdf(0.5, 0.5)(0.96)), r"a = \tfrac12", pos="left", size="scriptsize")
    p.label((1, 1), r"a = 1", pos="right", size="scriptsize")
    p.label((0.3, beta_pdf(2, 2)(0.3)), r"a = 2", pos="above left", size="scriptsize")
    p.label((0.5, beta_pdf(8, 8)(0.5)), r"a = 8", pos="above right", size="scriptsize")
    p.axes(0, 1, 0, 3.4, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], zero="0")
    p.caption = r"$\operatorname{Beta}(a, a)$"
    for (a, b), kw in (((2, 5), dict(color="accent", width=style.CURVE)),
                       ((5, 2), dict(color="accent", width=style.VECTOR, dash="dashed"))):
        f = beta_pdf(a, b)
        q.function(f, 0, 1, **kw)
        m = a / (a + b)
        q.segment((m, 0), (m, f(m)), color="muted", width=style.CONSTR, dash="dashed")
    q.label((0.2, beta_pdf(2, 5)(0.2)), r"(2, 5)", pos="above left", size="scriptsize")
    q.label((0.8, beta_pdf(5, 2)(0.8)), r"(5, 2)", pos="above right", size="scriptsize")
    q.axes(0, 1, 0, 2.8, xlabel="x", ylabel="", xticks=[2 / 7, 0.5, 5 / 7, 1],
           xticklabels=[r"\tfrac27", "", r"\tfrac57", "1"], yticks=[1, 2], zero="0")
    q.caption = r"$\operatorname{Beta}(2, 5)$ and $\operatorname{Beta}(5, 2)$"
