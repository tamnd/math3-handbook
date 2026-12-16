"""D12, Chapter 3, fig:dac-opening. The recursion tree of T(n) = 3T(n/2) + n, with the work of each level.

The root costs n, its three children cost n/2 each, the nine grandchildren n/4 each, and the 3^k leaves of size 1
cost 1 each, for n = 2^k. The column at the right gives the work of each level, (3/2)^j n. The method: the program
checks for k = 0, ..., 20 that the sum of the levels, n((3/2)^k - 1)/(1/2) + 3^k, equals the solution T(2^k) =
3^(k+1) - 2^(k+1) of the recurrence with T(1) = 1, and that 3^k = n^(log2 3) for n = 2^k.
"""

import math

from mhb.figlib import FULL, figure, style, tint


def T(k):
    return 1 if k == 0 else 3 * T(k - 1) + 2 ** k


for k in range(21):
    n = 2 ** k
    levels = sum(3 ** j * (n // 2 ** j) for j in range(k)) + 3 ** k
    assert levels == T(k) == 3 ** (k + 1) - 2 ** (k + 1), k
    assert abs(math.log2(3 ** k) - k * math.log2(3)) < 1e-9

ALT = ("A tree drawn from the top down. The root box holds n. Below it three boxes hold n/2, and below each of them "
       "three boxes hold n/4, nine in all. A row of dots follows, and at the bottom a long row of small boxes holds 1. "
       "At the right of each row its total is written: n, 3n/2, 9n/4, and at the bottom 3^k = n^(log2 3) for the "
       "leaves. A note says that the totals grow by the factor 3/2 from each level to the next.")

W = 9.0
DY = 0.95


def box(c, x, y, w, text, fill="white"):
    h = 0.42
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)],
              color="ink", width=style.CTRL, fill=fill)
    if text:
        c.label((x, y), text, pos="center", size="footnotesize")


@figure("d12-dac-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    xs1 = [W * (i + 0.5) / 3 for i in range(3)]
    xs2 = [W * (i + 0.5) / 9 for i in range(9)]
    for x in xs1:
        c.segment((W / 2, -0.21), (x, -DY + 0.21), color="muted", width=style.CTRL)
    for i, x in enumerate(xs2):
        c.segment((xs1[i // 3], -DY - 0.21), (x, -2 * DY + 0.21), color="muted", width=style.CTRL)
    box(c, W / 2, 0, 0.7, "n", tint("accent", 0.6))
    for x in xs1:
        box(c, x, -DY, 0.8, "n/2", tint("accent", 0.75))
    for x in xs2:
        box(c, x, -2 * DY, 0.8, "n/4", tint("accent", 0.88))
    for x in xs2:
        c.label((x, -2.75 * DY), r"\vdots", pos="center", size="footnotesize", color="muted")
    m = 27
    for i in range(m):
        box(c, W * (i + 0.5) / m, -3.5 * DY, 0.26, "")
        c.label((W * (i + 0.5) / m, -3.5 * DY), "1", pos="center", size="tiny")
    xr = W + 0.45
    for j, t in enumerate(["n", r"\tfrac32\, n", r"\tfrac94\, n"]):
        c.label((xr, -j * DY), t, pos="right", size="footnotesize", gap=1)
    c.label((xr, -2.75 * DY), r"\times \tfrac32 \text{ per level}", pos="right", size="footnotesize",
            color="muted", gap=1)
    c.label((xr, -3.5 * DY), r"3^k = n^{\log_2 3}", pos="right", size="footnotesize", color="accent", gap=1)
    c.label((-0.15, -3.5 * DY), r"\text{leaves}", pos="left", size="footnotesize", gap=1)
    c.label((-0.15, 0), r"\text{level } 0", pos="left", size="footnotesize", gap=1)
    c.label((-0.15, -DY), r"1", pos="left", size="footnotesize", gap=1)
    c.label((-0.15, -2 * DY), r"2", pos="left", size="footnotesize", gap=1)
