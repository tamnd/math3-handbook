"""A3, Chapter 4, fig:act-orbit-stabilizer. The cosets of a stabilizer matched to the points of an orbit.

D4 acts on the corners 1, 2, 3, 4 of a square, with r = (1 2 3 4) and s = (2 4). The stabilizer of corner 1 is
{e, s}. The program checks that the left cosets {e, s}, {r, rs}, {r^2, r^2 s}, {r^3, r^3 s} each send 1 to one
corner, and that different cosets send 1 to different corners.
"""

from mhb.figlib import WIDE, figure, tint

R = (1, 2, 3, 0)   # 0-based: corner i goes to R[i]
S = (0, 3, 2, 1)
E = (0, 1, 2, 3)


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def rp(k):
    p = E
    for _ in range(k):
        p = mul(R, p)
    return p


COSETS = [[rp(k), mul(rp(k), S)] for k in range(4)]
NAMES = [["e", "s"], ["r", "rs"], ["r^2", "r^2 s"], ["r^3", "r^3 s"]]
for k, cos in enumerate(COSETS):
    assert {g[0] for g in cos} == {k}
assert {g[0] for g in [E, S]} == {0} and S[0] == 0
COLS = ["series1", "series2", "series3", "series4"]
CORNER = {0: (0, 0), 1: (1.6, 0), 2: (1.6, 1.6), 3: (0, 1.6)}
BOX = {0: (-1.5, -0.45), 1: (3.1, -0.45), 2: (3.1, 2.05), 3: (-1.5, 2.05)}

ALT = ("A square with corners 1, 2, 3, 4 in the middle, and "
       "four boxes round it, each holding two elements of D4: e and s, r and rs, r squared and r squared s, r cubed "
       "and r cubed s. An arrow goes from each box to the corner to which both of its elements send corner 1.")


@figure("a3-act-orbit-stabilizer", size=(WIDE, 2.0), alt=ALT)
def match(c):
    c.polygon([CORNER[i] for i in range(4)], color="ink", width=0.8)
    for k in range(4):
        x, y = BOX[k]
        q = CORNER[k]
        c.rounded_rect(x - 0.7, y - 0.22, x + 0.7, y + 0.22, 0.1, color=COLS[k], width=0.8, fill=tint(COLS[k], 0.85))
        c.label((x - 0.33, y), NAMES[k][0], pos="center", size="footnotesize")
        c.label((x + 0.33, y), NAMES[k][1], pos="center", size="footnotesize")
        sx = x + 0.75 if x < 0 else x - 0.75
        tx = q[0] - 0.1 if x < 0 else q[0] + 0.1
        ty = q[1] - 0.06 if y < 0 else q[1] + 0.06
        c.arrow((sx, y), (tx, ty), color=COLS[k], width=0.7)
        c.point(q, color=COLS[k], r=2.6)
        c.label(q, str(k + 1), pos="left" if x < 0 else "right", size="footnotesize", gap=4)
    c.text((0.8, 0.8), r"$g\{e, s\} \mapsto g(1)$", pos="center", size="scriptsize")
