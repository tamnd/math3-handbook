"""D5, Chapter 13, fig:ldec-tradeoff. The fraction of corrected errors against the rate R for long codes.

Unique decoding (1 - R)/2, the estimate 1 - sqrt(2R) and the exact radius max over l of l/(l+1) - lR/2 of Sudan's
algorithm, 1 - sqrt(R) of Guruswami and Sudan, and the capacity 1 - R for large q. The program checks the order of the
curves, that Sudan's algorithm is better than unique decoding exactly for R < 1/3, and the crossing at 3 - 2 sqrt(2).
"""

from math import sqrt

from mhb.figlib import FULL, figure


def unique(r):
    return (1 - r) / 2


def estimate(r):
    return 1 - sqrt(2 * r)


def exact(r):
    return max(m / (m + 1) - m * r / 2 for m in range(1, 200))


for i in range(1, 1000):
    x = i / 1000
    assert (exact(x) > unique(x) + 1e-12) == (x < 1 / 3)
    assert max(unique(x), estimate(x)) <= exact(x) + 1e-12 and exact(x) < 1 - sqrt(x) < 1 - x
    assert (estimate(x) > unique(x)) == (x < 3 - 2 * sqrt(2))
XS = [(k / 200) ** 2 for k in range(1, 201)]
LOW = [x for x in XS if x >= 0.0001]

ALT = ("The rate from 0 to 1 across and the fraction of errors from 0 to 1 upward. From the top at rate 0.1: the straight "
       "line of capacity from (0, 1) to (1, 0), the curve of Guruswami and Sudan, the curve of the exact radius of Sudan's "
       "algorithm, which joins the line of unique decoding at rate one third, the dashed curve of its estimate, which "
       "reaches 0 at rate one half, and the straight line of unique decoding from (0, 0.5) to (1, 0).")


@figure("d5-ldec-tradeoff", size=(FULL * 0.8, 3.2), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 1.03, 0, 1.05, xlabel="R", ylabel="", xticks=[0, 1 / 3, 0.5, 1], xticklabels=["0", "1/3", "1/2", "1"],
           yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"], over=0.03)
    c.curve([(0, 1), (1, 0)], color="ink", width=1.0)
    c.curve([(0, 1)] + [(x, 1 - sqrt(x)) for x in XS], color="series1", width=1.6)
    c.curve([(x, estimate(x)) for x in LOW if x <= 0.5], color="series2", width=0.9, dash="dashed")
    c.curve([(x, exact(x)) for x in LOW if x <= 1 / 3] + [(1 / 3, 1 / 3)], color="series2", width=1.4)
    c.curve([(0, 0.5), (1, 0)], color="muted", width=1.0)
    rows = [("capacity, large $q$", "ink", "solid"), ("Guruswami-Sudan", "series1", "solid"),
            ("Sudan, exact radius", "series2", "solid"), ("Sudan, estimate", "series2", "dashed"),
            ("unique decoding", "muted", "solid")]
    for i, (name, col, dash) in enumerate(rows):
        y = 0.98 - 0.085 * i
        c.segment((0.56, y), (0.64, y), color=col, width=1.3, dash=dash)
        c.text((0.655, y), name, pos="right", size="footnotesize")
