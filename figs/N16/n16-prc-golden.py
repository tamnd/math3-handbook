"""N16, Chapter 2, fig:prc-golden. The induced transformation of the golden rotation on A = [0, 0.1).

The upper bar is A, cut into the intervals with the return times 5, 13 and 8. The lower bar shows their images under
T_A. The program checks the return times by the rotation itself, computes the images, and checks that they fill A in
the opposite order.
"""

import math

from mhb.figlib import FULL, figure, tint

ALT = ("Two bars for the interval from 0 to 0.1. The upper bar is cut at 0.0098 and 0.0557 into parts with the return "
       "times 5, 13 and 8. Arrows lead to the lower bar, where the same three parts lie in the opposite order, with "
       "cuts at 0.0443 and 0.0902.")
GOLD = (math.sqrt(5) - 1) / 2
A = 0.1
CUTS = [0, A - (5 * GOLD - 3), 5 - 8 * GOLD, A]
PARTS = list(zip(CUTS, CUTS[1:], (5, 13, 8), (0.55, 0.92, 0.75)))


def back(x):
    n, y = 1, (x + GOLD) % 1
    while y >= A:
        n, y = n + 1, (y + GOLD) % 1
    return n, y


IMAGES = []
for a, b, r, k in PARTS:
    assert all(back(a + (b - a) * s)[0] == r for s in (1e-9, 0.5, 1 - 1e-9))
    lo = back(a + 1e-12)[1] - 1e-12
    assert abs(back(b - 1e-12)[1] + 1e-12 - (lo + b - a)) < 1e-9   # a translation on each part
    IMAGES.append((lo, lo + b - a, r, k))
order = sorted(IMAGES)
assert [r for _, _, r, _ in order] == [8, 13, 5]
assert abs(order[0][0]) < 1e-9 and abs(order[2][1] - A) < 1e-9
assert abs(order[0][1] - order[1][0]) < 1e-9 and abs(order[1][1] - order[2][0]) < 1e-9
assert [f"{b:.4f}" for _, b, _, _ in order] == ["0.0443", "0.0902", "0.1000"]


@figure("n16-prc-golden", size=(FULL * 0.9, 1.9), aspect="auto", alt=ALT)
def golden(c):
    for parts, y in ((PARTS, 2.0), (IMAGES, 0.0)):
        for a, b, r, k in parts:
            c.polygon([(a, y), (b, y), (b, y + 0.5), (a, y + 0.5)], fill=tint("accent", k), color="accent", width=0.8)
            c.label(((a + b) / 2, y + 0.25), str(r), pos="center", size="footnotesize")
    for (a, b, _, _), (p, q, _, _) in zip(PARTS, IMAGES):
        c.arrow(((a + b) / 2, 1.94), ((p + q) / 2, 0.56), color="ink", width=0.7)
    for x, s in zip(CUTS, ("0", "0.0098", "0.0557", "0.1")):
        c.label((x, 2.5), s, pos="above", size="footnotesize", gap=3)
    for x, s in zip([0] + [b for _, b, _, _ in order], ("0", "0.0443", "0.0902", "0.1")):
        c.label((x, 0), s, pos="below", size="footnotesize", gap=3)
    c.label((0, 2.25), "A", pos="left", gap=5)
    c.label((0, 0.25), "T_A(A)", pos="left", gap=5)
