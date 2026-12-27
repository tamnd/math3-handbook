"""A15, Chapter 2, fig:pgrp-involutions. The squares of the elements r^i s in D_8, SD_16 and Q_16.

The program computes in the group with r^8 = 1, s r s^(-1) = r^u and s^2 = r^e, whose elements are the pairs (i, j) for r^i s^j."""

from mhb.figlib import FULL, figure

GROUPS = {"D_8": (-1, 0), "SD_{16}": (3, 0), "Q_{16}": (-1, 4)}


def square(name, i):     # (r^i s)^2 = r^i (s r^i s^-1) s^2
    u, e = GROUPS[name]
    return (i + u * i + e) % 8


TO = {g: [square(g, i) for i in range(8)] for g in GROUPS}
assert TO == {"D_8": [0] * 8, "SD_{16}": [0, 4] * 4, "Q_{16}": [4] * 8}
DX = 1.45     # the distance of two points in the upper row
NAMES = ["s", "rs"] + [f"r^{i}s" for i in range(2, 8)]
ALT = ("Three pictures. Each has the eight elements s, rs, up to r to the 7 s in an upper row, and the elements 1 and z in a lower row. In D8 "
       "all eight arrows go to 1. In SD16 the four arrows from s, r squared s, r to the 4 s and r to the 6 s go to 1, and the four "
       "others go to z. In Q16 all eight arrows go to z.")


def squares(c, g, y0):
    low = {0: 2.2 * DX, 4: 4.8 * DX}
    for i, t in enumerate(TO[g]):
        same = [k for k in range(8) if TO[g][k] == t]
        dx = (same.index(i) - (len(same) - 1) / 2) * 0.09
        c.arrow((i * DX, y0 + 1.1), (low[t] + dx, y0 + 0.13), color="accent" if t else "ink", width=0.8)
    for i, name in enumerate(NAMES):
        c.point((i * DX, y0 + 1.2), name, pos="above", r=2, size="footnotesize")
    c.point((low[0], y0), "1", pos="left", r=2.2, size="footnotesize", gap=7)
    c.point((low[4], y0), "z", pos="right", r=2.2, size="footnotesize", gap=7)
    c.label((-1.5, y0 + 0.6), g, pos="center")


@figure("a15-pgrp-involutions", size=(FULL, 3.4), alt=ALT)
def involutions(c):
    for k, g in enumerate(GROUPS):
        squares(c, g, -2.15 * k)
