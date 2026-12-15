"""P1, Chapter 3, fig:rv-pushforward. The distribution of the sum of two dice.

(a) The 36 outcomes of a red and a blue die, each with probability 1/36; the six outcomes with the sum 7 are in the
accent. (b) The sum S carries the mass of each outcome to the point S(omega) of the line, so the point k gets
(6 - |k - 7|)/36. The program adds the masses outcome by outcome and checks the formula and the total 1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style, tint

OUT = [(r, b) for r in range(1, 7) for b in range(1, 7)]
MASS = {k: Fraction(0) for k in range(2, 13)}
for r, b in OUT:
    MASS[r + b] += Fraction(1, 36)
assert all(MASS[k] == Fraction(6 - abs(k - 7), 36) for k in MASS) and sum(MASS.values()) == 1

ALT = ("Two panels. On the left a 6 by 6 grid of the outcomes of two dice; the six squares on the diagonal with sum 7 "
       "are in the accent. On the right a bar chart over the numbers 2 to 12, with heights 1, 2, 3, 4, 5, 6, 5, 4, 3, "
       "2, 1 in 36ths; the bar at 7, of height 6/36, is in the accent.")

H = 30.0          # the height of the unit mass in the bar chart


@figure("p1-distribution-pushforward", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.7), alt=ALT)
def push(a, b):
    g = 0.06
    for r, bl in OUT:
        fill = tint("accent", 0.35) if r + bl == 7 else "white"
        a.polygon([(r - 1 + g, bl - 1 + g), (r - g, bl - 1 + g), (r - g, bl - g), (r - 1 + g, bl - g)], fill=fill,
                  color="muted", width=style.GRID)
    for k in range(1, 7):
        a.label((k - 0.5, 0), str(k), pos="below", size="footnotesize")
        a.label((0, k - 0.5), str(k), pos="left", size="footnotesize")
    a.caption = r"the outcomes $\omega$"
    for k, m in MASS.items():
        h = float(m) * H
        x = k - 2
        b.polygon([(x - 0.32, 0), (x + 0.32, 0), (x + 0.32, h), (x - 0.32, h)],
                  fill=tint("accent", 0.35) if k == 7 else tint("muted", 0.75), color="ink", width=style.GRID)
        b.label((x, 0), str(k), pos="below", size="footnotesize")
    b.segment((-0.7, 0), (10.7, 0), color="ink", width=style.AXIS)
    b.label((5, 6 / 36 * H), r"\tfrac{6}{36}", pos="above", size="footnotesize", color="accent")
    b.label((0, 1 / 36 * H), r"\tfrac{1}{36}", pos="above", size="footnotesize")
    b.label((10, 1 / 36 * H), r"\tfrac{1}{36}", pos="above", size="footnotesize")
    b.caption = r"the distribution of $S$"
