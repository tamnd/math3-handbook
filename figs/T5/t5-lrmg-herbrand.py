"""T5, Chapter 7, fig:lrmg-herbrand. The Herbrand function of Q_2(zeta_8)/Q_2.

The program integrates |G_t|/|G_0| over t, with the orders 4, 4, 2, 2, 1 of G_0, ..., G_4.
"""

import math

from mhb.figlib import FULL, figure

NUMBERS = [math.gcd(a - 1, 8) for a in (3, 5, 7)]
G = [1 + sum(i >= u + 1 for i in NUMBERS) for u in range(7)]
assert G == [4, 4, 2, 2, 1, 1, 1]
PHI = [0.0]
for u in range(1, 7):
    PHI.append(PHI[-1] + G[u] / G[0])
assert PHI == [0, 1, 1.5, 2, 2.25, 2.5, 2.75]

ALT = ("The graph of a function of u from -1 to 6. It is a line with slope 1 from (-1, -1) to (1, 1), then a line with "
       "slope 1/2 to (3, 2), then a line with slope 1/4. The points (1, 1) and (3, 2) are marked, with dashed lines to "
       "the breaks 1 and 3 on the u-axis and 1 and 2 on the v-axis.")


@figure("t5-lrmg-herbrand", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.7, 7.0, -1.35, 3.35)
    c.arrow((-1.3, 0), (6.6, 0), color="ink", width=0.7)
    c.arrow((0, -1.2), (0, 3.1), color="ink", width=0.7)
    c.label((6.75, 0), "u", pos="right", size="small", gap=0)
    c.label((0.12, 3.1), r"v = \varphi(u)", pos="right", size="small", gap=0)
    for u in (1, 2, 3, 4, 5, 6):
        c.tick((u, 0))
        c.label((u, -0.33), str(u), pos="center", size="scriptsize", color="accent" if u in (1, 3) else "muted", gap=0)
    for v in (1, 2):
        c.tick((0, v), direction=(1, 0))
        c.label((-0.15, v), str(v), pos="left", size="scriptsize", color="accent", gap=0)
    for u in (1, 3):
        c.segment((u, 0), (u, PHI[u]), color="muted", width=0.6, dash="dashed")
        c.segment((0, PHI[u]), (u, PHI[u]), color="muted", width=0.6, dash="dashed")
    c.polyline([(-1, -1), *[(u, PHI[u]) for u in range(7)]], color="accent", width=1.4)
    for u in (1, 3):
        c.point((u, PHI[u]), color="accent")
    c.label((-0.75, -0.35), "1", pos="center", size="footnotesize", gap=0)
    c.label((1.85, 1.85), r"\frac12", pos="center", size="footnotesize", gap=0)
    c.label((4.7, 2.8), r"\frac14", pos="center", size="footnotesize", gap=0)
