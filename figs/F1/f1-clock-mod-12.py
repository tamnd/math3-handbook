"""F1, Chapter 6, fig:clock-mod-12. A clock face: the integers wound round a circle of twelve hours.

Each hour k carries the numbers k, k + 12, k + 24 and k - 12 that land on it; the hour 2 is in the accent with 2, 14,
26 and -10. The method: the program places the hour k at the angle 90 - 30k degrees and checks that each listed number
has remainder k on division by 12 (Python's % gives a remainder in 0..11 also for negative numbers).
"""

import math

from mhb.figlib import figure, style

R = 1.0
HOURS = list(range(12))
EXTRA = {2: [14, 26, -10]}
for k, ns in EXTRA.items():
    assert all(n % 12 == k for n in ns)


def at(k, r=R):
    t = math.radians(90 - 30 * k)
    return (r * math.cos(t), r * math.sin(t))


ALT = ("A circle with the hours 0 to 11 like a clock, 0 at the top. The hour 2 is in colour, and next to it stand the "
       "numbers 14, 26 and -10, which land on the same place.")


@figure("f1-clock-mod-12", size=(2.6, 2.4), alt=ALT)
def clock(c):
    c.circle((0, 0), R, color="ink", width=style.VECTOR)
    for k in HOURS:
        col = "accent" if k in EXTRA else "ink"
        c.point(at(k), color=col, r=2.0 if k in EXTRA else 1.5)
        c.label(at(k, 0.78), str(k), pos="center", color=col, size="footnotesize")
    c.label(at(2, 1.12), "2,\\ 14,\\ 26,\\ -10", pos="right", color="accent", size="footnotesize")
