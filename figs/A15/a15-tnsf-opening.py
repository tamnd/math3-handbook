"""A15, Chapter 4, fig:tnsf-opening. The pairs {g, xg} for an element x of order 2 in groups of the orders 90 and 60.

The program takes D_45 and A_5 as examples, and it counts the cycles of the left multiplication by x."""

from itertools import permutations

from mhb.figlib import FULL, figure, tint


def mul(p, q):
    return tuple(p[i] for i in q)


def pairs(group, x):
    done, out = set(), 0
    for g in group:
        if g not in done:
            assert mul(x, g) != g and mul(x, mul(x, g)) == g
            done |= {g, mul(x, g)}
            out += 1
    return out


D45 = [tuple((s * i + b) % 45 for i in range(45)) for s in (1, -1) for b in range(45)]
A5 = [p for p in permutations(range(5)) if sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5)) % 2 == 0]
assert len(D45) == 90 and len(A5) == 60
NUM = {90: pairs(D45, tuple(-i % 45 for i in range(45))), 60: pairs(A5, (1, 0, 3, 2, 4))}
assert NUM == {90: 45, 60: 30}
ALT = ("Two blocks of pairs. Each pair is two dots, one above the other, with a double arrow between them. The left block, for a group "
       "of order 90, has five rows of nine pairs, and below it stands minus one to the power 45 equals minus one. The right block, for a "
       "group of order 60, has five rows of six pairs, and below it stands minus one to the power 30 equals one.")


@figure("a15-tnsf-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    for x0, n, cols, sign in ((0, 90, 9, "-1"), (6.6, 60, 6, "1")):
        k = NUM[n]
        assert k % cols == 0 and k // cols == 5 and (-1) ** k == int(sign)
        w = 0.62 * (cols - 1)
        c.rounded_rect(x0 - 0.35, -0.35, x0 + w + 0.35, 4.45, 0.12, color="muted", width=0.6, fill=tint("accent", 0.9))
        for i in range(k):
            x, y = x0 + 0.62 * (i % cols), 0.9 * (i // cols)
            c.arrow((x, y + 0.07), (x, y + 0.43), both=True, color="accent", width=0.7)
            c.point((x, y), r=1.6)
            c.point((x, y + 0.5), r=1.6)
        c.label((x0 + w / 2, 4.75), f"|G| = {n}", pos="center", size="small")
        c.label((x0 + w / 2, -0.72), f"(-1)^{{{k}}} = {sign}", pos="center", size="small")
