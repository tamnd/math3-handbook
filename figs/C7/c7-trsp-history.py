"""C7, Chapter 12, fig:trsp-history. The gain over the ratio 3/2 by year, on a logarithmic scale.

The numbers are those of the sources in Section 12.9: 10^-36 (2021), 2.18 * 10^-34 (2024), and the claim 2.78 * 10^-18
of a preprint of 2026 for an algorithm and the integrality gap. The line at the top is 3/2 - 4/3 = 1/6."""

from fractions import Fraction as Q
from math import log10

from mhb.figlib import figure

RESULT = [(2021, 1e-36), (2024, 2.18e-34)]
CLAIM = (2026, 2.78e-18)
TOP = float(Q(3, 2) - Q(4, 3))
assert abs(TOP - 1 / 6) < 1e-15 and RESULT[0][1] < RESULT[1][1] < CLAIM[1] < TOP
FLOOR = -41
Y = lambda e: (log10(e) - FLOOR) / 6
assert Y(RESULT[0][1]) > 0

ALT = ("A diagram with the years 1976 to 2026 on the horizontal axis and the gain on a logarithmic vertical axis with the "
       "marks 10^-36, 10^-24, 10^-12 and 1. A dashed line at the bottom, marked 3/2, goes from 1976 to 2021. Two filled "
       "squares are at 10^-36 in 2021 and at 2.18 times 10^-34 in 2024. A hollow circle is at 2.78 times 10^-18 in "
       "2026. A dotted horizontal line at the top is at 1/6.")


@figure("c7-trsp-history", size=(5.3, 2.7), aspect="auto", alt=ALT)
def history(c):
    c.segment((1974, 0), (2029, 0), color="ink", width=0.6)
    c.segment((1974, 0), (1974, 7.3), color="ink", width=0.6)
    for x in (1976, 1986, 1996, 2006, 2016, 2026):
        c.tick((x, 0))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=4)
    for k in (-36, -24, -12, 0):
        c.tick((1974, (k - FLOOR) / 6), direction=(1, 0))
        c.label((1974, (k - FLOOR) / 6), "1" if k == 0 else rf"10^{{{k}}}", pos="left", size="footnotesize", gap=4)
    c.segment((1976, 0.32), (2021, 0.32), color="accent", width=1.5, dash="dashed")
    c.text((1996, 0.75), r"only the ratio $\frac32$", size="footnotesize")
    c.segment((1976, Y(TOP)), (2028, Y(TOP)), color="ink", width=1.2, dash="dotted")
    c.text((1990, Y(TOP) - 0.42), r"gain $\frac16$, the ratio $\frac43$", size="footnotesize")
    for (x, e), tag, pos in zip(RESULT, ("10^{-36}", r"2.18 \cdot 10^{-34}"), ("left", "above left")):
        y = Y(e)
        c.polygon([(x - 0.45, y - 0.11), (x + 0.45, y - 0.11), (x + 0.45, y + 0.11), (x - 0.45, y + 0.11)],
                  fill="accent", color="accent", width=0.4)
        c.label((x, y), tag, pos=pos, size="footnotesize", gap=5)
    c.point((CLAIM[0], Y(CLAIM[1])), r"2.78 \cdot 10^{-18}", pos="left", hollow=True, r=2.6,
            color="accent", size="footnotesize")
