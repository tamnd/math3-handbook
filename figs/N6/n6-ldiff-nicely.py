"""N6, Chapter 10, fig:ldiff-nicely. Sets that shrink nicely, and sets that do not.

Left: for x = 0.3 and k = 1, ..., 5, the dyadic interval I_k = (j 2^-k, (j + 1) 2^-k] that holds x, on row k,
inside the window B(x, 2^(1-k)). Right: the rectangles [0, h] x [0, h^2] for h = 1, 0.7, 0.45, and the quarter
circles about 0 through their far corners (h, h^2).

The program checks that each I_k holds x and lies in its window with a quarter of its length, and that each
rectangle fills at most h / pi of the smallest disc about 0 that holds it.
"""

import math

from mhb.figlib import FULL, figure


def fmt(h):
    return f"{h:g}"

X = 0.3
ROWS = []
for k in range(1, 6):
    j = math.ceil(X * 2 ** k) - 1
    lo, hi = j / 2 ** k, (j + 1) / 2 ** k
    w = 2 ** (1 - k)
    assert lo < X <= hi and X - w <= lo and hi <= X + w and abs((hi - lo) / (2 * w) - 0.25) < 1e-12
    ROWS.append((k, lo, hi, w))

HS = [1, 0.7, 0.45]
for h in HS:
    r = math.hypot(h, h * h)
    assert h * h ** 2 / (math.pi * r * r) <= h / math.pi

ALT = ("Two panels. Left: five rows. On row k a grey segment, the window of half width 2 to the power 1 - k about "
       "the point 0.3, holds a thick accent segment, the dyadic interval of length 2 to the power -k that holds "
       "0.3; a dotted vertical line marks 0.3. Right: three rectangles with a corner at the origin, of width h and "
       "height h squared for h = 1, 0.7 and 0.45, each under a quarter circle about the origin through its far "
       "corner. The smaller rectangles are flat and fill little of their quarter discs.")


@figure("n6-ldiff-nicely", size=(FULL, 2.2), panels=2, share=False, ratios=(1.35, 1), aspect="auto", alt=ALT)
def nicely(a, b):
    for k, lo, hi, w in ROWS:
        y = -k
        a.segment((X - w, y), (X + w, y), color="muted", width=1.0)
        for e in (X - w, X + w):
            a.segment((e, y - 0.12), (e, y + 0.12), color="muted", width=0.8)
        a.segment((lo, y), (hi, y), color="accent", width=3.0)
        a.label((-0.75, y), rf"k = {k}", pos="left", size="footnotesize")
    a.segment((X, -5.5), (X, -0.5), color="ink", width=0.5, dash="dotted")
    a.label((X, -5.5), r"x = 0.3", pos="below", size="footnotesize")
    a.view(-1.2, 1.35, -6.0, -0.5)
    a.caption = r"$I_k \subseteq B(x, 2^{1-k})$"
    b.aspect = "equal"
    b.segment((0, 0), (1.55, 0), color="ink", width=0.5)
    b.segment((0, 0), (0, 1.55), color="ink", width=0.5)
    for h in HS:
        b.region([(0, 0), (h, 0), (h, h * h), (0, h * h)], color="accent", k=0.9)
        b.polygon([(0, 0), (h, 0), (h, h * h), (0, h * h)], color="accent", width=0.9)
        b.arc((0, 0), math.hypot(h, h * h), 0, 90, color="muted", width=0.7, dash="dashed")
        b.label((h, 0), fmt(h), pos="below", size="footnotesize")
    b.view(-0.1, 1.55, -0.1, 1.55)
    b.caption = r"$[0, h] \times [0, h^2]$"
