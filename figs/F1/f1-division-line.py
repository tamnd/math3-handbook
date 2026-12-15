"""F1, Chapter 8, fig:division-line. Division with remainder on the number line.

(a) a = 23 and b = 5: four jumps of 5 from 0 reach 20, the largest multiple of 5 that is at most 23, and the rest
from 20 to 23 is the remainder r = 3. (b) a = -7 and b = 5: two jumps of 5 to the left reach -10, the largest
multiple of 5 that is at most -7, and the remainder is again 3, not -2. The method: the program computes q and r
with Python's floor division, which gives 0 <= r < b, and checks a = q b + r in both panels.
"""

import math

from mhb.figlib import FULL, figure

B = 5
CASES = [(23, 0, 25), (-7, -15, 5)]
for a, _, _ in CASES:
    q, r = divmod(a, B)
    assert a == q * B + r and 0 <= r < B
assert divmod(23, 5) == (4, 3) and divmod(-7, 5) == (-2, 3)

ALT = ("Two number lines. On the first, four arcs of length 5 go from 0 to 20, and a thick piece from 20 to 23 is "
       "marked r = 3. On the second, two arcs of length 5 go left from 0 to -10, and a thick piece from -10 to -7 is "
       "marked r = 3.")


def hop(c, x0, x1, h=1.1):
    pts = [(x0 + (x1 - x0) * t, h * math.sin(math.pi * t) + 0.15) for t in [i / 24 for i in range(25)]]
    c.path(pts, color="ink", width=0.7, arrow="->")


def panel(c, a, lo, hi):
    q, r = divmod(a, B)
    c.number_line(lo, hi, 1, every=5, size="scriptsize")
    step = 1 if q > 0 else -1
    for k in range(0, q, step):
        hop(c, k * B, (k + step) * B)
    c.path([(q * B, 0), (a, 0)], color="accent", width=2.4)
    c.point((q * B, 0), r=2.2)
    c.point((a, 0), color="accent", r=2.4)
    if a > 0:
        c.label((a, 0), f"a = {a}", pos="above", color="accent", size="footnotesize", gap=5)
        c.label(((q * B + a) / 2, 0), f"r = {r}", pos="below", color="accent", size="footnotesize", gap=11)
    else:
        c.label((a + 0.6, 0), f"a = {a}", pos="below", color="accent", size="footnotesize", gap=15)
        c.label((q * B - 0.4, 0), f"r = {r}", pos="below", color="accent", size="footnotesize", gap=15)


@figure("f1-division-line", size=(FULL, 2.0), panels=2, cols=1, alt=ALT)
def division(a, b):
    panel(a, 23, 0, 25)
    a.caption = r"$23 = 4 \cdot 5 + 3$"
    panel(b, -7, -15, 5)
    b.caption = r"$-7 = (-2) \cdot 5 + 3$"
