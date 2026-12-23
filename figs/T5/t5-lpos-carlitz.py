"""T5, Chapter 10, fig:lpos-carlitz. The four zeros of C_P for q = 2 and P = t^2 + t + 1 with the action of t.

The zeros are the multiples b * lambda with b in A/(P). The program multiplies by t in A/(P).
"""

import math

from mhb.figlib import FULL, figure


def times_t(b):
    """t(b0 + b1 t) = b0 t + b1 t^2, and t^2 = t + 1."""
    b0, b1 = b
    return (b1, (b0 + b1) % 2)


NAMES = {(1, 0): r"\lambda", (0, 1): r"C_t(\lambda)", (1, 1): r"C_{t+1}(\lambda)"}
ORBIT = [(1, 0)]
while len(ORBIT) < 3:
    ORBIT.append(times_t(ORBIT[-1]))
assert ORBIT == [(1, 0), (0, 1), (1, 1)] and times_t(ORBIT[-1]) == ORBIT[0] and times_t((0, 0)) == (0, 0)

ANGLES = [90, 210, 330]
RADIUS = 1.0

ALT = ("Three points on a circle, lambda at the top, C_t(lambda) at the lower left and C_{t+1}(lambda) at the lower "
       "right. Arrows with the letter t lead from each to the next one and back to lambda. The point 0 lies in the "
       "middle with a small arrow from 0 to 0.")


def on(angle, r=RADIUS):
    return (r * math.cos(math.radians(angle)), r * math.sin(math.radians(angle)))


@figure("t5-lpos-carlitz", size=(FULL * 0.8, 2.5), aspect="equal", alt=ALT)
def plot(c):
    c.view(-2.1, 2.1, -0.95, 1.4)
    for a, b in zip(ANGLES, [210, 330, 450]):
        c.arc((0, 0), RADIUS, a + 9, b - 14, color="accent", width=1.0)
        c.arrow(on(b - 15), on(b - 8), color="accent")
        c.label(on((a + b) / 2, 1.14), "t", pos="center", size="footnotesize", color="accent", gap=0)
    for b, angle, pos in zip(ORBIT, ANGLES, ("above", "left", "right")):
        c.point(on(angle), color="ink", r=2.2)
        c.label(on(angle), NAMES[b], pos=pos, size="footnotesize", gap=4)
    c.point((0, 0), color="ink", r=2.2)
    c.label((0, 0), "0", pos="left", size="footnotesize", gap=4)
    c.arc((0.2, 0), 0.2, -150, 140, color="accent", width=1.0)
    c.arrow((0.2 + 0.2 * math.cos(math.radians(138)), 0.2 * math.sin(math.radians(138))), (0.03, 0.06), color="accent")
    c.label((0.52, 0), "t", pos="center", size="footnotesize", color="accent", gap=0)
