"""N16, Chapter 11, fig:fmr-compact-extension. The functions U^j f on one fiber of the skew product, and their colors.

The data are fixed by the text: alpha = sqrt(2) - 1, x = 0, n = 1 and r = 7. The function g_i has the angle i/7, so g_7
is at the bottom. The angle of U^j f is j(j-1) alpha / 2 modulo 1, and the color of j is the nearest of the angles i/7.
The first progression of three terms with one color is the one with the smallest last term, and then with the smallest
difference. The picture has j = 0, ..., 34.
"""

import math

from mhb.figlib import FULL, figure, tint

ALPHA = math.sqrt(2) - 1
R, J = 7, 34
ANGLE = [(j * (j - 1) * ALPHA / 2) % 1 for j in range(J + 1)]
y = 0.0                                  # the same angles from the orbit of (0, 0) under (x, y) -> (x + alpha, y + x)
for j in range(J + 1):
    d = y - ANGLE[j]
    assert abs(d - round(d)) < 1e-9
    y = (y + j * ALPHA) % 1
COLOR = [round(R * a) % R for a in ANGLE]
for a, i in zip(ANGLE, COLOR):           # the distance of the two functions is at most 2 sin(pi/14) < 1/2
    t = abs(a - i / R)
    assert 2 * math.sin(math.pi * min(t, 1 - t)) <= 2 * math.sin(math.pi / (2 * R)) + 1e-9 < 0.5
FIRST = next((c - 2 * d, c - d, c) for c in range(J + 1) for d in range(1, c // 2 + 1)
             if COLOR[c] == COLOR[c - d] == COLOR[c - 2 * d])
assert FIRST == (4, 18, 32)
LOW = -1 / (2 * R)                       # the band of the color 0 begins below 0


def height(a):
    return a if a < 1 + LOW else a - 1


ALT = ("A strip with seven bands, one for each function of the net, over the times j from 0 to 34. Each j has one "
       "dot at the angle of its function, in the band of the nearest function. Three dots at equal distances in the "
       "same band have rings.")


@figure("n16-fmr-compact-extension", size=(FULL * 0.95, 2.5), aspect="auto", alt=ALT)
def compact_extension(s):
    for i in range(R):
        lo, hi = (i - 0.5) / R, (i + 0.5) / R
        s.polygon([(-0.6, lo), (J + 0.6, lo), (J + 0.6, hi), (-0.6, hi)],
                  fill=tint("accent", 0.9) if i % 2 else "white", color=None)
        s.segment((-0.6, i / R), (J + 0.6, i / R), color="muted", width=0.4, dash="dashed")
        s.label((-0.6, i / R), f"g_{i or R}", pos="left", size="footnotesize", gap=3)
    for j in range(J + 1):
        s.point((j, height(ANGLE[j])), color="accent", r=2.1)
        if j in FIRST:
            s.point((j, height(ANGLE[j])), color="ink", hollow=True, r=4.4)
            s.point((j, height(ANGLE[j])), color="accent", r=2.1)
        if j % 4 == 0:
            s.label((j, LOW), str(j), pos="below", size="footnotesize", gap=4)
    s.label((J + 0.6, LOW), "j", pos="right", size="footnotesize", gap=4)
