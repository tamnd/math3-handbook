"""C21, Chapter 6, fig:bayg-opening. Bids of two bidders with uniform values.

Left: the equilibrium bids against the value, b = v in the second-price auction and b = v/2 in the first-price
auction. Right: the expected payoff (v - b) * min(2b, 1) of a bidder with the value v in the first-price auction when
the other bidder bids half her value, for v = 1/2 and v = 4/5; it is (v - b) * 2b for b <= 1/2, and v - b above
1/2, where the bid wins for sure. The program checks in exact arithmetic that on a fine grid of bids in [0, v] the
payoff is largest at b = v/2, with the maximum v^2/2: 1/8 for v = 1/2 and 8/25 for v = 4/5.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def payoff(v, b):
    """The expected payoff of the bid b >= 0 against a bidder who bids half of a uniform value: the bid wins with
    the probability min(2b, 1)."""
    return (v - b) * min(2 * b, 1)


VALUES = (F(1, 2), F(4, 5))
for v in VALUES:
    grid = [F(k, 1000) for k in range(int(1000 * v) + 1)]
    best = max(grid, key=lambda b: payoff(v, b))
    assert best == v / 2 and payoff(v, best) == v * v / 2
assert payoff(F(1, 2), F(1, 4)) == F(1, 8) and payoff(F(4, 5), F(2, 5)) == F(8, 25)
# Above b = 1/2 the bid wins for sure: at b = 0.65 the payoff is 0.8 - 0.65 = 0.15, and the curve ends at 0.
assert payoff(F(4, 5), F(13, 20)) == F(3, 20) and payoff(F(4, 5), F(4, 5)) == 0
assert payoff(F(4, 5), F(1, 2)) == F(3, 10) == (F(4, 5) - F(1, 2)) * 2 * F(1, 2)

ALT = ("Two graphs. Left, the value v across and the bid b up, both from 0 to 1: an ink diagonal b = v, labelled "
       "second price, and an accent line b = v/2 below it, labelled first price. Right, the bid b across from 0 "
       "to 0.8 and the expected payoff up from 0 to 0.35: two curves that start at b = 0, one for v = 0.5 that "
       "ends at b = 0.5 with a dot at its top (0.25, 0.125), and a higher one for v = 0.8 that rises to its top "
       "(0.4, 0.32), marked with a dot, and from b = 0.5 falls along the line 0.8 - b to 0 at b = 0.8.")


@figure("c21-bayg-opening", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def opening(a, b):
    a.view(-0.08, 1.2, -0.08, 1.22)
    a.axes(0, 1, 0, 1, xlabel="v", ylabel="b", xticks=(0.5, 1), yticks=(0.5, 1), over=0.12)
    a.segment((0, 0), (1, 1), color="ink", width=1.0)
    a.curve([(0, 0), (1, 0.5)])
    a.label((0.55, 0.55), r"\text{second price}", pos="above left", gap=3, size="footnotesize")
    a.label((0.7, 0.35), r"\text{first price}", pos="below right", gap=3, size="footnotesize", color="accent")

    b.view(-0.08, 1.0, -0.03, 0.42)
    b.axes(0, 0.8, 0, 0.35, xlabel="b", ylabel=r"\text{payoff}", xticks=(0.25, 0.4, 0.5, 0.8),
           yticks=(0.125, 0.32), xticklabels=("0.25", "0.4", "0.5", "0.8"), yticklabels=("0.125", "0.32"),
           over=0.06)
    for v, color in zip(VALUES, ("ink", "accent")):
        fv = float(v)
        b.function(lambda t, fv=fv: (fv - t) * min(2 * t, 1), 0, fv, color=color, width=1.2)
        top = (fv / 2, fv * fv / 2)
        b.helper((top[0], 0), top)
        b.point(top, r=1.9)
        b.label(top, rf"v = {fv:g}", pos="above", gap=4, size="footnotesize", color=color)
