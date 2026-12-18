"""N6, Chapter 3, fig:omeas-cantor-measure. The Cantor function and the measure it gives.

Left: the Cantor function c of N3 (prop:bv-cantor-function), drawn from its value at 2001 points, computed from the
ternary digits of x to 30 places. Right: the Lebesgue-Stieltjes measure mu_c gives each of the 2^4 = 16 intervals of
the stage C_4 of the Cantor set the mass 1/16, and gives the gaps mass 0, since c is constant on them. Spread over
an interval of length 1/81, the mass 1/16 has the average density 81/16 = 5.0625; the bars have this height. At
stage n the bars have the height (3/2)^n, which grows without bound while their total width (2/3)^n tends to 0: the
measure lives on the Cantor set, a set of Lebesgue measure 0.

The program checks that c(x) of the left end and the right end of each interval of C_4 differ by 1/16, and that
c is constant on each gap.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def c(x, places=30):
    """The Cantor function at x in [0, 1], from the first `places` ternary digits."""
    if x >= 1:
        return 1.0
    val, scale = 0.0, 0.5
    for _ in range(places):
        x *= 3
        d = int(x)
        x -= d
        if d == 1:
            return val + scale
        val += scale * (d // 2)
        scale /= 2
    return val


STAGE = [(Fr(0), Fr(1))]
for _ in range(4):
    STAGE = [q for a, b in STAGE for q in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
assert len(STAGE) == 16
for a, b in STAGE:
    assert abs(c(float(b)) - c(float(a)) - 1 / 16) < 1e-9
for (a0, b0), (a1, b1) in zip(STAGE, STAGE[1:]):
    assert abs(c(float(b0)) - c(float(a1))) < 1e-9
HEIGHT = Fr(81, 16)

ALT = ("Two panels. Left: the Cantor function, an increasing staircase from 0 to 1 that is flat on the removed "
       "middle thirds. Right: sixteen thin bars of the same height, about 5, standing on the sixteen intervals of "
       "the fourth stage of the Cantor set.")


@figure("n6-omeas-cantor-measure", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def cantor_measure(a, b):
    a.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="c", xticks=[1 / 3, 2 / 3, 1], yticks=[0.5, 1],
           xticklabels=[r"\tfrac13", r"\tfrac23", "1"], yticklabels=[r"\tfrac12", "1"], over=0.1)
    xs = [j / 2000 for j in range(2001)]
    a.curve([(x, c(x)) for x in xs], color="accent", width=1.0)
    b.axes(0, 1.05, 0, 6.1, xlabel="x", ylabel="", xticks=[1 / 3, 2 / 3, 1], yticks=[1, float(HEIGHT)],
           xticklabels=[r"\tfrac13", r"\tfrac23", "1"], yticklabels=["1", r"\tfrac{81}{16}"], over=0.1)
    for lo, hi in STAGE:
        b.region([(float(lo), 0), (float(hi), 0), (float(hi), float(HEIGHT)), (float(lo), float(HEIGHT))],
                 color="accent", k=0.45, edge="accent", width=0.3)
    b.segment((0, 1), (1, 1), color="muted", width=0.5, dash="dashed")
