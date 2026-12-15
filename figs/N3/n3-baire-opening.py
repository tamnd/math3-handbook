"""N3, Chapter 9, fig:baire-opening.

Weierstrass's function W(x) = sum 2^(-k) cos(3^k pi x) near its maximum W(0) = 2, in three windows. The window
of each panel is the box of the panel before it: |x| <= 3^(-j) and 2 - 5.4 * 2^(-j) <= y <= 2 for j = 1, 2, 3. The
functional equation W(x) = cos(pi x) + W(3x)/2 says that the graph over |x| <= 3^(-j - 1) is the graph over
|x| <= 3^(-j), shrunk by 3 across and by 2 down, plus the small term cos(pi x) - 1. So the three panels look alike.

The method: the program sums 30 terms (the tail is at most 2^(-29)), checks the functional equation on the
samples, and checks that each panel's curve stays in its box.
"""

import math

from mhb.figlib import FULL, figure, style

N = 30


def W(x):
    return sum(2.0 ** -k * math.cos(3 ** k * math.pi * x) for k in range(N))


WINDOWS = []
for j in range(1, 4):
    w = 3.0 ** -j
    xs = [-w + 2 * w * i / 1200 for i in range(1201)]
    WINDOWS.append((w, 2 - 5.4 * 2.0 ** -j, [(x, W(x)) for x in xs]))
for x in (0.1, 0.23, -0.31, 0.017):
    assert abs(W(x) - math.cos(math.pi * x) - W(3 * x) / 2) < 2.0 ** -28
for w, lo, pts in WINDOWS:
    assert all(lo - 1e-9 <= y <= 2 + 1e-9 for _, y in pts)
assert abs(W(0) - 2) < 2.0 ** -28
ALT = ("Three panels of a jagged curve with a sharp peak at the top centre. The first panel spans x from -1/3 to 1/3, "
       "the second zooms into a box around the peak, a third as wide and half as high, and the third zooms in "
       "again by the same factors. The three curves look almost the same: each has a peak in the middle and "
       "jagged slopes on both sides.")


@figure("n3-baire-opening", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def opening(*cs):
    for j, (c, (w, lo, pts)) in enumerate(zip(cs, WINDOWS)):
        c.view(-w * 1.04, w * 1.04, lo - 0.04 * (2 - lo), 2 + 0.08 * (2 - lo))
        c.curve(pts, color="accent", width=0.6)
        c.polyline([(-w, lo), (w, lo), (w, 2), (-w, 2), (-w, lo)], color="muted", width=0.4)
        if j < 2:
            w2, lo2 = w / 3, 2 - 5.4 * 2.0 ** -(j + 2)
            c.polyline([(-w2, lo2), (w2, lo2), (w2, 2), (-w2, 2), (-w2, lo2)], color="ink", width=0.6,
                       dash="dashed")
        c.caption = ["$|x| \\le 1/3$", "$|x| \\le 1/9$", "$|x| \\le 1/27$"][j]
