"""N16, Chapter 2, fig:prc-rokhlin. A tower of height 6 for the golden rotation, made from the columns over
A = [0, 0.1).

Panel (a) cuts each column into blocks of 6 floors from the bottom. The floors that are left over are the error set.
Panel (b) puts the blocks side by side: the base B' and its images up to T^5 B', with the error set beside. The program
checks the widths, that 6 mu(B') + mu(E) = 1, and that mu(E) is below 5 mu(A).
"""

import math

from mhb.figlib import FULL, figure, tint

ALT = ("Left: columns of 5, 13 and 8 floors over the interval A, with blocks of six floors shaded and the floors left "
       "over in grey. Right: a tower of six equal floors from B prime to T to the 5 of B prime, and a grey box E for the error set.")
GOLD = (math.sqrt(5) - 1) / 2
A = 0.1
CUTS = [0, A - (5 * GOLD - 3), 5 - 8 * GOLD, A]
COLS = list(zip(CUTS, CUTS[1:], (5, 13, 8)))
N = 6
BASE = sum((b - a) * (r // N) for a, b, r in COLS)
ERR = sum((b - a) * (r % N) for a, b, r in COLS)
assert abs(N * BASE + ERR - 1) < 1e-12 and ERR < (N - 1) * A
assert f"{BASE:.4f}" == "0.1361" and f"{ERR:.4f}" == "0.1836"


@figure("n16-prc-rokhlin", size=(FULL * 0.95, 2.9), panels=2, aspect="auto", share=False, alt=ALT)
def rokhlin(c, d):
    for a, b, r in COLS:
        for k in range(r):
            full = k < N * (r // N)
            fill = tint("accent", 0.5 if k % N == 0 else 0.85) if full else tint("ink", 0.8)
            c.polygon([(a, k), (b, k), (b, k + 1), (a, k + 1)], fill=fill, color="accent" if full else "muted",
                      width=0.5)
    c.segment((0, 0), (A, 0), color="ink", width=1.0)
    c.label((0.05, 0), "A", pos="below", gap=4)
    c.caption = "blocks of six floors"
    for k in range(N):
        y = 2 * k
        d.polygon([(0, y), (BASE, y), (BASE, y + 1.3), (0, y + 1.3)], fill=tint("accent", 0.5 if k == 0 else 0.85),
                  color="accent", width=0.6)
        name = "B'" if k == 0 else "TB'" if k == 1 else f"T^{k}B'"
        d.label((0, y + 0.65), name, pos="left", gap=5, size="footnotesize")
        if k:
            d.arrow((BASE / 2, y - 0.62), (BASE / 2, y - 0.06), color="ink", width=0.6)
    side = 0.045
    h = 1.3 * ERR / side    # the same area for the same measure as in the floors
    d.polygon([(BASE + 0.025, 0), (BASE + 0.025 + side, 0), (BASE + 0.025 + side, h), (BASE + 0.025, h)],
              fill=tint("ink", 0.8), color="muted", width=0.6)
    d.label((BASE + 0.025 + side / 2, h / 2), "E", pos="center")
    d.caption = "the tower and the error set"
