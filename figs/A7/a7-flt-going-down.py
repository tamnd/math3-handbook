"""A7, Chapter 12, fig:flt-going-down. Going down for k[t] -> k[x, y], t -> xy.

The primes (0) and (t) below, the prime (x, y) over (t), and the prime (0) of k[x, y] that lies under (x, y) and
over (0). The program works with polynomials as dictionaries over F_5 and checks for all polynomials f(t) of degree at
most 3 that f(xy) lies in (x, y) exactly when t divides f, and that f(xy) = 0 only for f = 0.
"""

from itertools import product

from mhb.figlib import WIDE, figure

for f in product(range(5), repeat=4):
    image = {(i, i): a for i, a in enumerate(f) if a}   # f(xy): the monomials x^i y^i
    assert ((0, 0) not in image) == (f[0] == 0)        # in (x, y) exactly when t divides f
    assert (image == {}) == (not any(f))               # the contraction of (0) is (0)

ALT = ("A square of four primes. Below, filled dots (0) and (t) of k[t], joined by a solid line. Above them, a hollow dot "
       "q_0 = (0) and a filled dot q_1 = (x, y) of k[x, y], joined by a dashed line. Vertical grey lines join each "
       "upper dot to the dot below it.")

W, T = 3.2, 1.5


@figure("a7-flt-going-down", size=(WIDE * 0.7, 2.0), alt=ALT)
def going_down(c):
    for x in (0, W):
        c.arrow((x, T - 0.18), (x, 0.18), color="muted", width=0.6)
    c.segment((0.15, 0), (W - 0.15, 0), color="ink", width=1.0)
    c.segment((0.15, T), (W - 0.15, T), color="accent", width=1.0, dash="dashed")
    c.label((W / 2, 0), r"\subset", pos="above", size="footnotesize")
    c.label((W / 2, T), r"\subset", pos="above", size="footnotesize", color="accent")
    c.point((0, 0), color="ink", r=2.4)
    c.point((W, 0), color="ink", r=2.4)
    c.point((W, T), color="ink", r=2.4)
    c.point((0, T), color="accent", r=2.6, hollow=True)
    c.label((0, 0), "(0)", pos="below", size="footnotesize")
    c.label((W, 0), "(t)", pos="below", size="footnotesize")
    c.label((0, T), r"\mathfrak{q}_0 = (0)", pos="above", size="footnotesize", color="accent")
    c.label((W, T), r"\mathfrak{q}_1 = (x, y)", pos="above", size="footnotesize")
    c.label((W + 1.0, 0), "k[t]", pos="right", size="footnotesize")
    c.label((W + 1.0, T), "k[x, y]", pos="right", size="footnotesize")
