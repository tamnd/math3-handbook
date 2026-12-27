"""A15, Chapter 4, fig:tnsf-cover. The orders of the matrices M and -M in SL_2(5) over the elements of A_5, and the universal property."""

from itertools import product

from mhb.figlib import FULL, figure, tint

ONE, NEG = (1, 0, 0, 1), (4, 0, 0, 4)
SL = [m for m in product(range(5), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 5 == 1]
assert len(SL) == 120


def mul(m, n):
    return ((m[0] * n[0] + m[1] * n[2]) % 5, (m[0] * n[1] + m[1] * n[3]) % 5,
            (m[2] * n[0] + m[3] * n[2]) % 5, (m[2] * n[1] + m[3] * n[3]) % 5)


def order(m, trivial):
    k, x = 1, m
    while x not in trivial:
        k, x = k + 1, mul(x, m)
    return k


OVER = {}
for m in SL:
    OVER.setdefault(order(m, (ONE, NEG)), set()).add(tuple(sorted((order(m, (ONE,)), order(mul(NEG, m), (ONE,))))))
assert OVER == {1: {(1, 2)}, 2: {(4, 4)}, 3: {(3, 6)}, 5: {(5, 10)}}
ALT = ("Left: four dots in the lower box A5 with the numbers 1, 2, 3 and 5. Over each of them stand two dots in the upper box SL2(5), joined to it by "
       "lines, with the numbers 1 and 2, 4 and 4, 3 and 6, 5 and 10. Right: a triangle with the hat group and E on top and G at the bottom. Arrows pi and "
       "epsilon go down to G, and a dashed arrow phi goes from the hat group to E.")


@figure("a15-tnsf-cover", size=(FULL, 2.4), alt=ALT)
def cover(c):
    dx = 1.55
    c.rounded_rect(-0.75, 1.55, 3 * dx + 0.75, 2.75, 0.2, color="muted", width=0.8, fill=tint("accent", 0.9))
    c.rounded_rect(-0.75, -0.65, 3 * dx + 0.75, 0.35, 0.2, color="muted", width=0.8)
    c.label((-0.85, 2.1), r"\mathrm{SL}_2(5)", pos="left", size="small")
    c.label((-0.85, -0.15), "A_5", pos="left", size="small")
    for i, k in enumerate(sorted(OVER)):
        (pair,) = OVER[k]
        x = i * dx
        for s, n in zip((-0.35, 0.35), pair):
            c.segment((x, 0), (x + s, 1.95), color="muted", width=0.8)
            c.point((x + s, 1.95), color="accent", r=2.8)
            c.label((x + s, 2.02), str(n), pos="above", size="small")
        c.point((x, 0), r=2.8)
        c.label((x, -0.05), str(k), pos="below", size="small")
    a, e, g = (6.9, 2.1), (9.7, 2.1), (8.3, 0)
    c.label(a, r"\hat G", pos="center")
    c.label(e, "E", pos="center")
    c.label(g, "G", pos="center")
    c.arrow((a[0] + 0.35, a[1]), (e[0] - 0.3, e[1]), color="accent", width=1.4, dash="dashed")
    c.arrow((a[0] + 0.2, a[1] - 0.32), (g[0] - 0.22, g[1] + 0.32), width=1.0)
    c.arrow((e[0] - 0.2, e[1] - 0.3), (g[0] + 0.22, g[1] + 0.32), width=1.0)
    c.label(((a[0] + e[0]) / 2, a[1] + 0.03), r"\varphi", pos="above", color="accent", size="small")
    c.label(((a[0] + g[0]) / 2 - 0.05, 1.05), r"\pi", pos="left", size="small")
    c.label(((e[0] + g[0]) / 2 + 0.05, 1.05), r"\varepsilon", pos="right", size="small")
