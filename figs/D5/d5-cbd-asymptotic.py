"""D5, Chapter 4, fig:cbd-asymptotic. The asymptotic bounds for binary codes in the plane of delta and R.

Curves for q = 2 and 0 < delta < 1/2: the lower bound 1 - h(delta) of Gilbert and Varshamov, and the upper bounds of
Singleton, 1 - delta, Hamming, 1 - h(delta/2), Plotkin, 1 - 2 delta, Elias and Bassalygo,
1 - h((1 - sqrt(1 - 2 delta))/2), and McEliece, Rodemich, Rumsey and Welch, h(1/2 - sqrt(delta(1 - delta))). The
program checks at 499 points that the lower bound is below all upper bounds, that Elias-Bassalygo is below Hamming and
Plotkin, and that the last bound is the least upper bound exactly for delta above 0.1498. It checks the crossing of
Hamming and Plotkin at 0.3128.
"""

from math import log2, sqrt

from mhb.figlib import FULL, figure


def h(x):
    return 0.0 if x <= 0 or x >= 1 else -x * log2(x) - (1 - x) * log2(1 - x)


def elias(d):
    return 1 - h((1 - sqrt(max(0.0, 1 - 2 * d))) / 2)


def mrrw(d):
    return h(max(0.0, 0.5 - sqrt(d * (1 - d))))


XS = [k / 1000 for k in range(1, 500)]
for d in XS:
    gv = 1 - h(d)
    assert gv < min(1 - d, 1 - h(d / 2), 1 - 2 * d, elias(d), mrrw(d))
    assert elias(d) < min(1 - h(d / 2), 1 - 2 * d)
    assert (mrrw(d) < elias(d)) == (d > 0.1498)
    assert (1 - 2 * d < 1 - h(d / 2)) == (d > 0.3128)
PTS = [0.0] + [k / 10000 for k in range(1, 200)] + [k / 1000 for k in range(20, 501)]

ALT = ("The plane with the relative distance from 0 to 0.5 across and the rate from 0 to 1 upward. Six curves start at "
       "the point (0, 1). The lowest, the Gilbert-Varshamov curve, falls to 0 at 0.5, and the area below it is shaded. "
       "Above it are the curves of McEliece and others, Elias and Bassalygo, Hamming, the straight line of Plotkin that "
       "ends at 0.5, and the straight line of Singleton on top that ends at height 0.5.")


@figure("d5-cbd-asymptotic", size=(FULL, 3.3), aspect="auto", alt=ALT)
def asymptotic(c):
    gv = [(d, 1 - h(d)) for d in PTS]
    c.region([(0, 0)] + gv, color="series1", k=0.85)
    c.axes(0, 0.52, 0, 1.05, xlabel=r"\delta", ylabel="R", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], yticks=[0, 0.25, 0.5, 0.75, 1],
           yticklabels=["0", "0.25", "0.5", "0.75", "1"], over=0.03)
    c.curve(gv, color="series1", width=1.6)
    c.curve([(d, 1 - d) for d in PTS], color="muted", width=0.9)
    c.curve([(d, 1 - 2 * d) for d in PTS], color="series3", width=0.9)
    c.curve([(d, 1 - h(d / 2)) for d in PTS], color="series2", width=0.9)
    c.curve([(d, elias(d)) for d in PTS], color="series4", width=0.9, dash="dashed")
    c.curve([(d, mrrw(d)) for d in PTS], color="ink", width=0.9, dash="dash dot")
    c.text((0.055, 0.2), "codes exist", pos="right", size="footnotesize")
    rows = [("Singleton", "muted", "solid"), ("Plotkin", "series3", "solid"), ("Hamming", "series2", "solid"),
            ("Elias-Bassalygo", "series4", "dashed"), ("McEliece and others", "ink", "dash dot"),
            ("Gilbert-Varshamov", "series1", "solid")]
    for k, (name, col, dash) in enumerate(rows):
        y = 1.03 - 0.056 * k
        c.segment((0.315, y), (0.350, y), color=col, width=1.6 if col == "series1" else 0.9, dash=dash)
        c.text((0.355, y), name, pos="right", size="scriptsize")
