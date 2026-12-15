"""D1, Chapter 3, fig:vandermonde. Vandermonde's identity for 4 women, 3 men and committees of 3.

(a) The club as two groups, women as circles and men as squares, with the committee {W2, W3, M1} filled. (b) The 35
committees of 3 sorted by the number j of women, one bar for each j with height binom(4, j) binom(3, 3 - j). The
method: the program lists all 3-subsets of the 7 members, sorts them by the number of women, checks the class sizes
1, 12, 18, 4 against the products of binomial coefficients and their sum against binom(7, 3) = 35.
"""

from itertools import combinations
from math import comb

from mhb.figlib import FULL, figure, tint

WOMEN = ["W1", "W2", "W3", "W4"]
MEN = ["M1", "M2", "M3"]
K = 3
CLASS = [0] * (K + 1)
for s in combinations(WOMEN + MEN, K):
    CLASS[sum(1 for x in s if x in WOMEN)] += 1
assert CLASS == [comb(4, j) * comb(3, K - j) for j in range(K + 1)] == [1, 12, 18, 4]
assert sum(CLASS) == comb(7, 3) == 35
CHOSEN = {"W2", "W3", "M1"}

ALT = ("Two panels. (a) Four circles labelled W1 to W4 inside a box headed 4 women, and three squares labelled M1 to "
       "M3 inside a box headed 3 men; W2, W3 and M1 are filled. (b) A bar chart over j = 0, 1, 2, 3 with bars of "
       "heights 1, 12, 18 and 4, each labelled with its product of binomial coefficients, and the total 35.")


@figure("d1-vandermonde", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def vandermonde(a, b):
    a.rounded_rect(-0.1, -0.15, 2.3, 0.55, 0.08, color="muted", fill=tint("muted", 0.9))
    a.rounded_rect(-0.1, -1.25, 1.75, -0.55, 0.08, color="muted", fill=tint("muted", 0.9))
    a.label((1.1, 0.55), r"\text{4 women}", pos="above", size="footnotesize")
    a.label((0.82, -0.55), r"\text{3 men}", pos="above", size="footnotesize")
    for i, w in enumerate(WOMEN):
        p = (0.3 + 0.55 * i, 0.2)
        a.circle(p, 0.19, color="accent" if w in CHOSEN else "ink", width=0.8,
                 fill=tint("accent", 0.55) if w in CHOSEN else "white")
        a.label(p, r"\mathrm{W}_%d" % (i + 1), pos="center", size="footnotesize")
    for i, m in enumerate(MEN):
        x, y = 0.3 + 0.55 * i, -0.9
        a.polygon([(x - 0.17, y - 0.17), (x + 0.17, y - 0.17), (x + 0.17, y + 0.17), (x - 0.17, y + 0.17)],
                  color="accent" if m in CHOSEN else "ink", width=0.8,
                  fill=tint("accent", 0.55) if m in CHOSEN else "white")
        a.label((x, y), r"\mathrm{M}_%d" % (i + 1), pos="center", size="footnotesize")
    a.caption = r"a committee with $j = 2$ women"
    u, w = 0.075, 0.55            # height of one committee, width of a bar
    for j, h in enumerate(CLASS):
        x = 0.8 * j
        b.polygon([(x, 0), (x + w, 0), (x + w, h * u), (x, h * u)], color="accent", width=0.6,
                  fill=tint("accent", 0.6))
        b.label((x + w / 2, h * u), r"\tbinom{4}{%d}\tbinom{3}{%d} = %d" % (j, K - j, h), pos="above",
                size="footnotesize")
        b.label((x + w / 2, 0), r"j = %d" % j, pos="below", size="footnotesize")
    b.segment((-0.15, 0), (3.25, 0), color="ink", width=0.5)
    b.caption = r"$1 + 12 + 18 + 4 = 35 = \binom{7}{3}$"
