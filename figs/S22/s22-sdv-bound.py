"""S22, Chapter 3, fig:sdv-bound.

For k = 1, 1.5, 2, 2.5 and 3, the percent of the values at least k SDs from the mean, for the 299 geyser waits
(40.5, 12.7, 0.7, 0.3, 0.0) and the 116 ozone readings (27.6, 8.6, 6.0, 1.7, 0.9). The curve is the bound of
Chebyshev, 100/k^2 percent. Every point lies below the curve.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

from s22_dst_draw import OZONE, WAIT

K = [1, 1.5, 2, 2.5, 3]


def far(L):
    n = len(L)
    m = sum(L) / n
    s = sqrt(sum((x - m) ** 2 for x in L) / n)
    return [100 * sum(1 for x in L if abs(x - m) >= k * s) / n for k in K]


GW = far(WAIT)
OZ = far(OZONE)
assert [round(p, 1) for p in GW] == [40.5, 12.7, 0.7, 0.3, 0.0]
assert [round(p, 1) for p in OZ] == [27.6, 8.6, 6.0, 1.7, 0.9]
assert all(p <= 100 / k ** 2 for p, k in zip(GW + OZ, K + K))


@figure("s22-sdv-bound", size=(WIDE, 2.5), aspect="auto", alt="A graph of percent against k from 1 to 3.2. A falling curve shows the Chebyshev bound 100 over k squared, from 100 at k = 1 to about 11 at k = 3. Hollow points for the geyser waits and filled points for the ozone readings all lie well below the curve.")
def bound(c):
    c.axes(0.9, 3.3, 0, 105, xlabel="k", ylabel="", xticks=[1, 1.5, 2, 2.5, 3], yticks=[25, 50, 75, 100],
           xticklabels=["1", "1.5", "2", "2.5", "3"], origin=(0.9, 0), zero="")
    c.function(lambda k: 100 / k ** 2, 1, 3.2, color="accent", n=200)
    for k, g, o in zip(K, GW, OZ):
        c.point((k, g), hollow=True)
        c.point((k, o), color="ink")
    c.text((1.45, 47), r"bound $100/k^2$", pos="right", size="footnotesize")
    c.text((2.2, 85), "hollow: geyser waits", pos="right", size="footnotesize")
    c.text((2.2, 73), "filled: ozone", pos="right", size="footnotesize")
    c.text((0.9, 106), r"\% at least $k$ SDs away", pos="above right", size="footnotesize")
