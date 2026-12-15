"""D1, Chapter 15, fig:binomial-bars. The binomial distributions for n = 10 and q = 0.2, 0.5, 0.8.

Each panel shows the bars P(X = k) = C(10, k) q^k (1 - q)^(10 - k) for k = 0, ..., 10, and a triangle over the bars
at the mean nq. The method: the program computes the probabilities with fractions, checks that each row adds up to
1, that the mean is nq and the variance nq(1 - q), that the panel for 0.8 is the panel for 0.2 in a mirror, and that
the largest bar sits at k = 2, 5 and 8.
"""

from fractions import Fraction as F
from math import comb

from mhb.figlib import FULL, figure, style, tint

N = 10
QS = [F(1, 5), F(1, 2), F(4, 5)]
DIST = {q: [comb(N, k) * q**k * (1 - q) ** (N - k) for k in range(N + 1)] for q in QS}
for q, d in DIST.items():
    assert sum(d) == 1
    assert sum(k * p for k, p in enumerate(d)) == N * q
    assert sum(k * k * p for k, p in enumerate(d)) - (N * q) ** 2 == N * q * (1 - q)
assert DIST[QS[2]] == DIST[QS[0]][::-1]
assert [max(range(N + 1), key=lambda k: DIST[q][k]) for q in QS] == [2, 5, 8]

ALT = ("Three bar charts side by side for n = 10. For q = 0.2 the bars peak at k = 2 with about 0.30 and fall off to "
       "the right. For q = 0.5 they are symmetric about k = 5, where the peak is about 0.25. For q = 0.8 the picture is "
       "the mirror image of the first, with the peak at k = 8. A small triangle over each chart marks the mean nq.")


@figure("d1-binomial-bars", size=(FULL, 1.9), panels=3, aspect="auto", alt=ALT)
def bars(*panels):
    for c, q in zip(panels, QS):
        c.axes(-0.7, 10.5, 0, 0.33, xlabel="k", ylabel="", xticks=[0, 2, 4, 6, 8, 10], yticks=[0.1, 0.2, 0.3],
               yticklabels=["0.1", "0.2", "0.3"], over=0.03)
        for k, p in enumerate(DIST[q]):
            c.polygon([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, float(p)), (k - 0.35, float(p))],
                      fill=tint("accent", 0.5), color="accent", width=style.AXIS)
        m = float(N * q)
        c.polygon([(m, 0.315), (m - 0.3, 0.335), (m + 0.3, 0.335)], fill="ink", color="ink", width=0.3)
        c.label((m, 0.335), rf"nq = {float(N * q):g}", pos="above", size="scriptsize")
        c.caption = rf"$q = {float(q):g}$"
