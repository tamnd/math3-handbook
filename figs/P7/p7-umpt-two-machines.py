"""P7, Chapter 4, fig:umpt-two-machines. The binomial law with 32 trials and the chance 1/2, with the values up to 10
filled and the values from 22 on tinted. The program checks the two sums 0.0251.
"""

import math

from mhb.figlib import WIDE, figure, tint

N = 32
P = [math.comb(N, k) / 2 ** N for k in range(N + 1)]
assert abs(sum(P) - 1) < 1e-12
assert abs(sum(P[:11]) - 0.0251) < 5e-5 and abs(sum(P[22:]) - 0.0251) < 5e-5

ALT = ("A symmetric bar chart of the binomial chances for 0 to 32, with the largest bar 0.14 at 16. The bars up to 10 are "
       "filled, the bars from 22 on are tinted, and the bars between them are white.")


@figure("p7-umpt-two-machines", size=(WIDE, 1.8), aspect="auto", alt=ALT)
def two_machines(c):
    c.axes(0, 33, 0, 0.15, xlabel="x", ylabel="", xticks=[10, 16, 22, 32], yticks=[0.05, 0.1], over=0.006, zero="0")
    for k, v in enumerate(P):
        if v < 2e-5:
            continue
        fill, color = ("accent", "accent") if k <= 10 else (tint("accent", 0.7), "accent") if k >= 22 else (None, "muted")
        c.polygon([(k - 0.38, 0), (k + 0.38, 0), (k + 0.38, v), (k - 0.38, v)], fill=fill, color=color, width=0.6)
    c.label((8.6, 0.03), "0.0251", pos="above left", color="accent", size="footnotesize")
    c.label((23.4, 0.03), "0.0251", pos="above right", color="accent", size="footnotesize")
