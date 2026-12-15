"""T1, Chapter 5, fig:arf-convolution. The pairs (d, 12/d) on the hyperbola xy = 12.

The Dirichlet product (f * g)(12) adds f(d) g(e) over the pairs (d, e) with de = 12. These are the six lattice points
(1, 12), (2, 6), (3, 4), (4, 3), (6, 2), (12, 1) on the hyperbola xy = 12. The program lists the pairs and checks
that their number is tau(12) = 6.
"""

from mhb.figlib import figure

PAIRS = [(d, 12 // d) for d in range(1, 13) if 12 % d == 0]
assert len(PAIRS) == 6 and all(d * e == 12 for d, e in PAIRS)

ALT = ("The hyperbola xy = 12 in the first quadrant for x and y from about 0.9 to 13, with six lattice points on it "
       "marked and labelled: (1, 12), (2, 6), (3, 4), (4, 3), (6, 2) and (12, 1).")


@figure("t1-arf-convolution", size=(2.6, 2.6), alt=ALT)
def hyp(c):
    c.axes(0, 13, 0, 13, xlabel="d", ylabel="e", xticks=[1, 2, 3, 4, 6, 12], yticks=[1, 2, 3, 4, 6, 12], over=0.8)
    c.function(lambda x: 12 / x, 12 / 13, 13, color="series1")
    for d, e in PAIRS:
        c.point((d, e), color="series2", r=2.0)
        c.label((d, e), f"({d}, {e})", pos="above right", size="scriptsize")
    c.label((9, 12 / 9), "de = 12", pos="above right", size="scriptsize", color="series1")
