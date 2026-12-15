"""P1, Chapter 1, fig:ps-interval-lengths. The probability of a union of intervals is the sum of their lengths.

For a point uniform in [0, 1] the event A = [0.1, 0.3] ∪ [0.55, 0.6] ∪ [0.8, 0.95] has probability
0.2 + 0.05 + 0.15 = 0.4. The program checks that the intervals are disjoint and adds the lengths in fractions.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

IV = [(F(1, 10), F(3, 10)), (F(55, 100), F(6, 10)), (F(8, 10), F(95, 100))]
assert all(IV[k][1] < IV[k + 1][0] for k in range(len(IV) - 1))
assert sum(b - a for a, b in IV) == F(2, 5)

ALT = ("A number line from 0 to 1 with ticks at the tenths. Three pieces are thick and in the accent: from 0.1 to "
       "0.3, from 0.55 to 0.6 and from 0.8 to 0.95. Braces under them give their lengths 0.2, 0.05 and 0.15.")

S = 4.8


@figure("p1-interval-lengths", size=(FULL, 1.1), alt=ALT)
def lengths(c):
    c.segment((0, 0), (S, 0), color="ink", width=0.6)
    for k in range(11):
        c.tick((k * S / 10, 0), (0, 1), length=4 if k % 5 == 0 else 2.5)
        if k in (0, 5, 10):
            c.label((k * S / 10, 0), {0: "0", 5: r"\tfrac12", 10: "1"}[k], pos="above", size="footnotesize", gap=4)
    for a, b in IV:
        x0, x1 = float(a) * S, float(b) * S
        c.segment((x0, 0), (x1, 0), color="accent", width=2.4)
        c.point((x0, 0), color="accent", r=1.6)
        c.point((x1, 0), color="accent", r=1.6)
        c.brace((x1, -0.12), (x0, -0.12), f"{float(b - a):g}", size="footnotesize")
    for x in (0.1, 0.3, 0.55, 0.6, 0.8, 0.95):
        c.label((x * S, 0), f"{x:g}", pos="above", size="scriptsize", gap=4)
