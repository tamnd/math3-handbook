"""A15, Chapter 3, fig:schz-opening. The divisors of 60 and the orders of the subgroups of A_5 and of S_3 x D_5.

The program finds the orders of all subgroups with two generators of both groups as permutation groups."""

from math import gcd

from mhb.figlib import FULL, figure, tint


def mul(p, q):
    return tuple(p[i] for i in q)


def close(gens):
    one = tuple(range(len(gens[0])))
    out, todo = {one}, [one]
    while todo:
        g = todo.pop()
        for h in gens:
            x = mul(g, h)
            if x not in out:
                out.add(x)
                todo.append(x)
    return out


def orders(gens):
    group = sorted(close(gens))
    assert len(group) == 60
    return {len(close([a, b])) for a in group for b in group}


A5 = orders([(1, 2, 0, 3, 4), (0, 1, 3, 4, 2)])
S3D5 = orders([(1, 2, 0, 3, 4, 5, 6, 7), (1, 0, 2, 3, 4, 5, 6, 7), (0, 1, 2, 4, 5, 6, 7, 3), (0, 1, 2, 3, 7, 6, 5, 4)])
DIV = [d for d in range(1, 61) if 60 % d == 0]
assert A5 == {1, 2, 3, 4, 5, 6, 10, 12, 60} and S3D5 == set(DIV)
POS = {60: (0, 4), 12: (-1.35, 3), 20: (0, 3), 30: (1.35, 3), 4: (-2, 2), 6: (-0.68, 2), 10: (0.68, 2), 15: (2, 2),
       2: (-1.35, 1), 3: (0, 1), 5: (1.35, 1), 1: (0, 0)}
HALL = [d for d in DIV if gcd(d, 60 // d) == 1]
assert HALL == [1, 3, 4, 5, 12, 15, 20, 60]
ALT = ("Two copies of a diagram with the twelve divisors of 60 in five rows: 1 at the bottom, then 2, 3 and 5, then 4, 6, 10 and 15, then "
       "12, 20 and 30, and 60 at the top. The numbers 1, 3, 4, 5, 12, 15, 20 and 60 have thick frames. On the left, for A5, all boxes "
       "are filled but 15, 20 and 30. On the right, for the product of S3 and D5, all boxes are filled.")


@figure("a15-schz-opening", size=(FULL, 2.75), alt=ALT)
def opening(c):
    for x0, have, name in ((0, A5, "A_5"), (5.6, S3D5, r"S_3 \times D_5")):
        p = {d: (x0 + x, 0.95 * y) for d, (x, y) in POS.items()}
        for a in DIV:
            for b in DIV:
                if b % a == 0 and b // a in (2, 3, 5):
                    c.segment((p[a][0], p[a][1] + 0.25), (p[b][0], p[b][1] - 0.25), color="muted", width=0.7)
        for d, (x, y) in p.items():
            thick = d in HALL
            c.rounded_rect(x - 0.36, y - 0.25, x + 0.36, y + 0.25, 0.08, color="accent" if thick else "ink",
                           width=1.9 if thick else 0.6, fill=tint("accent", 0.65) if d in have else "white")
            c.label((x, y), str(d), pos="center", size="small")
        c.label((x0 - 1.9, 3.8), name, pos="center")
