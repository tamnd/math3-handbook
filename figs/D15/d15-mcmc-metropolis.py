"""D15, Chapter 9, fig:mcmc-metropolis. The Metropolis chain for the loaded die of ex:mcmc-die.

The program builds the chain with pi(i) = i/21 on the path 1, ..., 6 and M = 2, in exact fractions. It checks that
each row of P sums to 1, that P(i, i + 1) = 1/2, P(i, i - 1) = (i - 1)/(2i), that P(1, 1) = 1/2, P(i, i) = 1/(2i)
for 2 <= i <= 5 and P(6, 6) = 7/12, and that pi satisfies detailed balance, so that pi P = pi. The labels of the
arrows down are the accept chances (i - 1)/i, and the bars have the heights pi(i).
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

S = range(1, 7)
PI = {i: F(i, 21) for i in S}
assert sum(PI.values()) == 1
P = {}
for i in S:
    for j in (i - 1, i + 1):
        if j in PI:
            P[i, j] = F(1, 2) * min(F(1), PI[j] / PI[i])
    P[i, i] = 1 - sum(P.get((i, j), 0) for j in (i - 1, i + 1))
assert all(P[i, i + 1] == F(1, 2) for i in range(1, 6))
assert all(P[i, i - 1] == F(i - 1, 2 * i) for i in range(2, 7))
assert P[1, 1] == F(1, 2) and P[6, 6] == F(7, 12) and all(P[i, i] == F(1, 2 * i) for i in range(2, 6))
assert all(PI[i] * P[i, i + 1] == PI[i + 1] * P[i + 1, i] for i in range(1, 6))
assert all(sum(PI[i] * P.get((i, j), 0) for i in S) == PI[j] for j in S)

ALT = ("Six states 1 to 6 in a row. Between each pair of neighbouring states, an arrow above the row points right, "
       "up to the larger state, and an arrow below points left, down to the smaller state. The arrows down from 2, "
       "3, 4, 5 and 6 carry the labels 1/2, 2/3, 3/4, 4/5 and 5/6. Above the row, a bar over each state i has the "
       "height i/21, so the bars grow from left to right, and each bar carries its value.")

H = 3.5      # the height of a bar of value 1


@figure("d15-mcmc-metropolis", size=(0.8 * FULL, 2.4), aspect="auto", alt=ALT)
def draw(c):
    base = 0.55
    c.segment((0.6, base), (6.4, base), color="muted", width=style.CTRL)
    for i in S:
        h = H * float(PI[i])
        c.region([(i - 0.16, base), (i + 0.16, base), (i + 0.16, base + h), (i - 0.16, base + h)],
                 color="series2", edge="series2")
        c.label((i, base + h), rf"\tfrac{{{i}}}{{21}}", pos="above", size="footnotesize", gap=3.0)
    for i in S:
        c.point((i, 0.0), r=2.2)
        c.label((i, 0.0), str(i), pos="below", size="footnotesize", gap=4.0)
    for i in range(1, 6):
        c.arrow((i + 0.14, 0.15), (i + 0.86, 0.15), color="ink", width=style.CTRL)
        c.arrow((i + 0.86, -0.15), (i + 0.14, -0.15), color="series1", width=style.CTRL)
        c.label((i + 0.5, -0.15), rf"\tfrac{{{i}}}{{{i + 1}}}", pos="below", size="footnotesize",
                color="series1", gap=3.0)
