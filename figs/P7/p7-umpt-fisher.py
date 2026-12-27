"""P7, Chapter 4, fig:umpt-fisher. The hypergeometric law of the successes in the first of two groups of 20, with 17
successes in all. The values from 12 on are filled and the values up to 5 are tinted. The program checks the sums.
"""

import math

from mhb.figlib import WIDE, figure, tint

P = [math.comb(20, x) * math.comb(20, 17 - x) / math.comb(40, 17) for x in range(18)]
assert abs(sum(P) - 1) < 1e-12 and abs(P[11] - 0.0734) < 5e-5
assert abs(sum(P[12:]) - 0.0268) < 5e-5 and abs(sum(P[:6]) - 0.0268) < 5e-5

ALT = ("A symmetric bar chart of the chances for 0 to 17 successes, with the two largest bars 0.24 at 8 and 9. The bars from 12 "
       "on are filled and the bars up to 5 are tinted. The bars at 6 to 11 are white.")


@figure("p7-umpt-fisher", size=(WIDE, 1.8), aspect="auto", alt=ALT)
def fisher(c):
    c.axes(0, 17.6, 0, 0.26, xlabel="x", ylabel="", xticks=[5, 12, 17], yticks=[0.1, 0.2], over=0.01, zero="0")
    for k, v in enumerate(P):
        if v < 2e-5:
            continue
        fill, color = ("accent", "accent") if k >= 12 else (tint("accent", 0.7), "accent") if k <= 5 else (None, "muted")
        c.polygon([(k - 0.38, 0), (k + 0.38, 0), (k + 0.38, v), (k - 0.38, v)], fill=fill, color=color, width=0.6)
    c.label((12.6, 0.03), "0.0268", pos="above right", color="accent", size="footnotesize")
    c.label((4.4, 0.03), "0.0268", pos="above left", color="accent", size="footnotesize")
