"""N3, Chapter 5, fig:mcont-sqrt-modulus.

The modulus of continuity of sqrt on [0, 1]. Over a step of length δ the graph rises the most at the left end, by
sqrt(δ). The figure shows δ = 0.16 at 0, where the rise is 0.4, and at 0.6, where it is about 0.097. Since sqrt(δ)/δ
grows without bound as δ shrinks, the function is not Lipschitz.

The method: the program checks on a grid of starting points that sqrt(a + δ) - sqrt(a) is largest at a = 0.
"""

import math

from mhb.figlib import FULL, figure

D = 0.16
A2 = 0.6
RISES = [math.sqrt(a + D) - math.sqrt(a) for a in [k / 1000 * (1 - D) for k in range(1001)]]
assert max(RISES) == RISES[0] and abs(RISES[0] - 0.4) < 1e-12
assert abs(math.sqrt(A2 + D) - math.sqrt(A2) - 0.0972) < 1e-3
ALT = ("The graph of the square root on [0, 1]. Two steps of the same width delta are marked on the x-axis, one "
       "at 0 and one at 0.6. Above the first the graph rises by square root of delta, a tall bar; above the second "
       "it rises only a little.")


@figure("n3-mcont-sqrt-modulus", size=(FULL * 0.7, 2.2), alt=ALT)
def sq(c):
    c.view(-0.2, 1.3, -0.2, 1.2)
    c.axes(0, 1.08, 0, 1.08, xticks=(1,), yticks=(1,), over=0.05)
    c.function(math.sqrt, 0, 1, n=400, color="accent")
    for a, col in ((0, "accent"), (A2, "accent")):
        lo, hi = math.sqrt(a), math.sqrt(a + D)
        c.region([(a, lo), (a + D, lo), (a + D, hi), (a, hi)], color=col)
        c.segment((a + D, lo), (a + D, hi), color=col, width=0.9)
        c.segment((a, 0), (a, lo), color="muted", width=0.4, dash="dotted")
        c.segment((a + D, 0), (a + D, lo), color="muted", width=0.4, dash="dotted")
        c.brace((a + D, -0.02), (a, -0.02), label=r"\delta", size="scriptsize", amplitude=3)
    c.label((D, 0.2), r"\sqrt{\delta}", pos="right", size="footnotesize", color="accent")
