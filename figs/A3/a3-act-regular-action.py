"""A3, Chapter 4, fig:act-regular-action. S3 acting on itself by left multiplication.

The elements of S3 are e, r, r^2, s, rs, r^2 s with r = (1 2 3) and s = (1 2). For each g the program draws the
permutation x -> gx of the six elements as arrows. It checks that only e fixes an element, so each g other than e
moves all six dots: r and r^2 make two cycles of length 3, and each reflection makes three cycles of length 2.
"""

import math

from mhb.figlib import FULL, figure


def mul(p, q):
    return tuple(p[q[i]] for i in range(3))


E, R, S = (0, 1, 2), (1, 2, 0), (1, 0, 2)
R2 = mul(R, R)
ELEMS = [E, R, R2, S, mul(R, S), mul(R2, S)]
NAMES = ["e", "r", "r^2", "s", "rs", "r^2 s"]
IDX = {g: i for i, g in enumerate(ELEMS)}
assert len(IDX) == 6
LEFT = [[IDX[mul(g, x)] for x in ELEMS] for g in ELEMS]
for i, row in enumerate(LEFT):
    fixed = sum(1 for j in range(6) if row[j] == j)
    assert fixed == (6 if i == 0 else 0)
POS = [(math.cos(math.pi / 2 - k * math.pi / 3), math.sin(math.pi / 2 - k * math.pi / 3)) for k in range(6)]

def shrink(p, q, t=0.1):
    d = (q[0] - p[0], q[1] - p[1])
    return (p[0] + t * d[0], p[1] + t * d[1]), (q[0] - t * d[0], q[1] - t * d[1])


ALT = ("Six small pictures, one for each element g of S3. Each shows six dots on a hexagon named e, r, r squared, s, "
       "rs and r squared s, and an arrow from each dot x to the dot gx. For e there are no arrows. For r and r "
       "squared the arrows make two triangles. For each of the three reflections they make three two-way arrows.")


@figure("a3-act-regular-action", size=(FULL, 3.6), panels=6, cols=3, alt=ALT)
def regular(*cs):
    for i, c in enumerate(cs):
        for j in range(6):
            c.point(POS[j], color="ink", r=2.0)
            p = POS[j]
            c.label((1.32 * p[0], 1.32 * p[1]), NAMES[j], pos="center", size="scriptsize")
        for j in range(6):
            k = LEFT[i][j]
            if k == j:
                continue
            p, q = shrink(POS[j], POS[k])
            if LEFT[i][k] == j:
                if j < k:
                    c.arrow(p, q, color="accent", width=0.6, both=True)
                continue
            c.arrow(p, q, color="accent", width=0.6)
        c.caption = rf"$g = {NAMES[i]}$"
