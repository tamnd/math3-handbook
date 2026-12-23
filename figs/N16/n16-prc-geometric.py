"""N16, Chapter 2, fig:prc-geometric. The law of the return time r to the word 000 in fair coin tosses, against the
exponential law with the same mean 8.

Panel (a) has the probabilities P(r = n) and the density e^{-t/8}/8. Panel (b) has the tails P(r > n) and e^{-t/8}.
The program computes the law with fractions and checks the first eight values, the sum and the mean.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

ALT = ("Two panels. Left: bars for the return times 1 to 24 to the word 000. The bar at 1 has the height 0.5, the bars "
       "at 2 and 3 are 0, and the bars from 4 on go down slowly from 0.06. The density of the exponential law starts "
       "at 0.125. Right: the two tails cross; the tail of the word is 0.5 after one step and lies above the "
       "exponential from about 8 on.")

mass, law = {"000": F(1)}, [F(0)]
while len(law) < 500:
    new = {}
    for s, p in mass.items():
        for c in "01":
            new[s[1:] + c] = new.get(s[1:] + c, 0) + p / 2
    law.append(new.pop("000", F(0)))
    mass = new
assert law[1:9] == [F(1, 2), 0, 0, F(1, 16), F(1, 32), F(1, 32), F(1, 32), F(7, 256)]
assert abs(float(sum(law)) - 1) < 1e-12 and abs(float(sum(n * p for n, p in enumerate(law))) - 8) < 1e-12
TAIL = [float(1 - sum(law[:n + 1])) for n in range(25)]


@figure("n16-prc-geometric", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def geometric(a, b):
    ts = [24 * k / 120 for k in range(121)]
    a.axes(0, 24, 0, 0.5, "n", "", xticks=(4, 8, 12, 16, 20, 24), yticks=(0.1, 0.2, 0.3, 0.4, 0.5), over=0.03)
    for n in range(1, 25):
        if law[n]:
            p = float(law[n])
            a.polygon([(n - 0.4, 0), (n + 0.4, 0), (n + 0.4, p), (n - 0.4, p)], fill=tint("accent", 0.45),
                      color="accent", width=0.5)
    a.curve([(t, math.exp(-t / 8) / 8) for t in ts], color="ink", width=1.0, dash="dashed")
    a.label((8.5, math.exp(-1.06) / 8), r"\frac18 e^{-t/8}", pos="above right", gap=6)
    a.caption = "the probabilities"
    b.axes(0, 24, 0, 1, "n", "", xticks=(4, 8, 12, 16, 20, 24), yticks=(0.25, 0.5, 0.75, 1), over=0.06)
    steps = []
    for n in range(24):
        steps += [(n, TAIL[n]), (n + 1, TAIL[n])]
    b.curve(steps, color="accent", width=1.2)
    b.curve([(t, math.exp(-t / 8)) for t in ts], color="ink", width=1.0, dash="dashed")
    b.label((2.4, math.exp(-0.3)), "e^{-t/8}", pos="above right", gap=3)
    b.label((12, TAIL[12]), r"P(r > n)", pos="above right", gap=5, color="accent")
    b.caption = "the tails"
