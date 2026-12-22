"""D5, Chapter 9, fig:rmc-recursion. The triangle of the codes RM(r, m) for m <= 5.

RM(r, m) with 1 <= r <= m - 1 is the (u, u + v) code of RM(r, m - 1) and RM(r - 1, m - 1). The program checks the
parameters of each step.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

M = 5
PAR = {(r, m): (2**m, sum(comb(m, i) for i in range(r + 1)), 2 ** (m - r)) for m in range(M + 1) for r in range(m + 1)}
STEPS = [(r, m) for m in range(2, M + 1) for r in range(1, m)]
for r, m in STEPS:
    u, v = PAR[r, m - 1], PAR[r - 1, m - 1]
    assert PAR[r, m] == (2 * u[0], u[1] + v[1], min(2 * u[2], v[2]))
assert len(STEPS) == 10

ALT = ("A triangle of boxes, one for each code RM(r, m), with m = 0 at the top and m = 5 at the bottom. In each row the "
       "order r grows from left to right. Two lines go from each inner box up to the two boxes above it. The line to the "
       "upper right box has the mark u and the line to the upper left box has the mark v.")

W, H = 3.0, 2.0


def at(r, m):
    return ((r - m / 2) * W, -m * H)


@figure("d5-rmc-recursion", size=(FULL, 3.5), alt=ALT)
def draw(c):
    for r, m in STEPS:
        x, y = at(r, m)
        for (s, name, side) in ((r, "u", 1), (r - 1, "v", -1)):
            p, q = at(s, m - 1)
            c.segment((x + side * 0.35, y + 0.55), (p - side * 0.35, q - 0.55), color="accent", width=0.8)
            c.label(((x + p) / 2 + side * 0.35, (y + q) / 2), name, pos="center", size="scriptsize", gap=0)
    for (r, m), par in PAR.items():
        x, y = at(r, m)
        side = r in (0, m)
        c.polygon([(x - 1.32, y - 0.55), (x + 1.32, y - 0.55), (x + 1.32, y + 0.55), (x - 1.32, y + 0.55)],
                  color="muted", width=0.5, fill=tint("accent", 0.75) if side else "white")
        c.label((x, y + 0.24), f"\\operatorname{{RM}}({r}, {m})", pos="center", size="scriptsize", gap=0)
        c.label((x, y - 0.26), "[%d, %d, %d]" % par, pos="center", size="scriptsize", gap=0)
