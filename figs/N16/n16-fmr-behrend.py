"""N16, Chapter 11, fig:fmr-behrend. Behrend's set for d = 6 and n = 2: the best circle in the square of the digits, and
the integers 1 + v_1 + 11 v_2.

The program finds the circle with the most points, and asserts that it is unique, that it has the points of the text,
and that the four integers have no progression of three terms.
"""

import math
from collections import Counter

from mhb.figlib import FULL, figure, tint

D, B = 6, 11
COUNT = Counter(a * a + b * b for a in range(D) for b in range(D))
BEST = max(COUNT.values())
assert [r for r, k in COUNT.items() if k == BEST] == [25] and BEST == 4
ON = sorted((a, b) for a in range(D) for b in range(D) if a * a + b * b == 25)
SET = sorted(1 + a + B * b for a, b in ON)
assert ON == [(0, 5), (3, 4), (4, 3), (5, 0)] and SET == [6, 38, 48, 56]
assert not any(2 * b - a in SET for a in SET for b in SET if a < b)

ALT = ("Left, the 36 points with both digits from 0 to 5, and a quarter of the circle with the radius 5 through the "
       "points (0, 5), (3, 4), (4, 3) and (5, 0). Right, eleven rows with eleven boxes for the numbers 1 to 121, with "
       "the row of 1 to 11 at the bottom. The boxes of 6, 38, 48 and 56 are filled.")


@figure("n16-fmr-behrend", size=(FULL * 0.95, 2.5), panels=2, share=False, alt=ALT)
def behrend(left, right):
    left.axes(0, 5.5, 0, 5.5, xlabel="v_1", ylabel="v_2", xticks=[1, 2, 3, 4, 5], xticklabels=list("12345"),
              yticks=[1, 2, 3, 4, 5], yticklabels=list("12345"), over=0.2)
    left.polyline([(5 * math.cos(t * math.pi / 120), 5 * math.sin(t * math.pi / 120)) for t in range(61)],
                  color="accent", width=0.9)
    for a in range(D):
        for b in range(D):
            on = (a, b) in ON
            left.point((a, b), color="accent" if on else "muted", r=3.0 if on else 1.2)
    for k in range(1, B * B + 1):
        x, y = (k - 1) % B, (k - 1) // B
        low = x < D and y < D            # the numbers with both digits below 6
        fill = "accent" if k in SET else tint("accent", 0.85) if low else "white"
        right.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=fill, color="muted", width=0.3)
        if k in SET:
            right.label((x + 0.5, y + 0.5), str(k), pos="center", size="scriptsize", color="white")
    for k in (1, 111):
        right.label((0, (k - 1) // B + 0.5), str(k), pos="left", size="scriptsize", gap=3)
    for k in (11, 121):
        right.label((B, (k - 1) // B + 0.5), str(k), pos="right", size="scriptsize", gap=3)
