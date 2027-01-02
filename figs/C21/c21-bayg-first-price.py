"""C21, Chapter 6, fig:bayg-first-price. Equilibrium bids of the first-price auction with uniform values.

By thm:bayg-first-price with F(v) = v, G(v) = v^(n-1) and beta(v) = v - (integral of G over [0, v]) / G(v) =
(n - 1) v / n. The program checks this formula in exact arithmetic at the points v = k/20 for n = 2, 3 and 5, with
the integral of t^(n-1) over [0, v] equal to v^n / n, and checks that every bid lies below the diagonal b = v.
"""

from fractions import Fraction as F

from mhb.figlib import figure

NS = (2, 3, 5)


def beta(n, v):
    """The bid of thm:bayg-first-price for uniform values: v minus the integral of G divided by G."""
    if v == 0:
        return F(0)
    integral = v ** n / n
    return v - integral / v ** (n - 1)


for n in NS:
    for k in range(21):
        v = F(k, 20)
        assert beta(n, v) == F(n - 1, n) * v
        assert beta(n, v) <= v

ALT = ("A graph with the value v across and the bid b up, both from 0 to 1. A thin dashed diagonal b = v, and "
       "below it three accent lines from the origin: b = v/2 for n = 2, b = 2v/3 for n = 3 and b = 4v/5 for n = 5, "
       "each labelled at its right end. The more bidders, the closer the line to the diagonal.")


@figure("c21-bayg-first-price", size=(3.4, 2.7), alt=ALT)
def first_price(p):
    p.view(-0.08, 1.35, -0.08, 1.15)
    p.axes(0, 1, 0, 1, xlabel="v", ylabel="b", xticks=(0.5, 1), yticks=(0.5, 1), over=0.1)
    p.segment((0, 0), (1, 1), color="muted", width=0.6, dash="dashed")
    p.label((1, 1), "b = v", pos="right", gap=3, size="footnotesize", color="muted")
    for n in NS:
        top = float(beta(n, F(1)))
        p.curve([(0, 0), (1, top)], width=1.2)
        p.label((1, top), rf"n = {n}", pos="right", gap=3, size="footnotesize", color="accent")
