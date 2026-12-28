"""A15, Chapter 7, fig:gfit-components. Two components SL_2(5) with a common center, and the quotient A_5 x A_5.

The program makes SL_2(5) and checks the orders, the center and the intersection of the left and the right multiplications."""

from itertools import product

from mhb.figlib import FULL, figure

SL = [m for m in product(range(5), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 5 == 1]


def mul(a, b):
    return ((a[0] * b[0] + a[1] * b[2]) % 5, (a[0] * b[1] + a[1] * b[3]) % 5,
            (a[2] * b[0] + a[3] * b[2]) % 5, (a[2] * b[1] + a[3] * b[3]) % 5)


CENTER = [z for z in SL if all(mul(z, g) == mul(g, z) for g in SL)]
assert len(SL) == 120 and sorted(CENTER) == [(1, 0, 0, 1), (4, 0, 0, 4)]
UNIT = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
LEFT = {tuple(mul(g, u) for u in UNIT) for g in SL}      # the maps X -> gX on the matrices, by the images of a basis
RIGHT = {tuple(mul(u, g) for u in UNIT) for g in SL}
assert len(LEFT) == len(RIGHT) == 120 and len(LEFT & RIGHT) == 2
ORDER = 120 * 120 // len(LEFT & RIGHT)
assert ORDER == 7200 and ORDER // 2 == 60 * 60

ALT = ("Two diagrams of subgroups. Left: at the top G = K1 K2 of order 7200, below it at the same height K1 and K2 of order 120. "
       "Lines go down from both to the common center Z of order 2, and one more line goes from Z to 1. Right: at the top G/Z of "
       "order 3600, below it K1/Z and K2/Z of order 60 with the words isomorphic to A5, and lines from both down to 1. The 1 on "
       "the right is at the height of Z on the left, and a dashed line joins the two.")


@figure("a15-gfit-components", size=(FULL, 2.7), alt=ALT)
def components(c):
    def diamond(x, names, orders):
        top, a, b, low = (x, 3.2), (x - 1.15, 2), (x + 1.15, 2), (x, 0.8)
        for p, q in ((top, a), (top, b), (a, low), (b, low)):
            c.segment(p, q, width=0.9)
        for p, n, o, pos in zip((top, a, b, low), names, orders, ("above", "left", "right", None)):
            c.point(p, rf"{n}\;({o})" if pos else None, pos=pos or "auto", r=2.2)
        return low

    low = diamond(0, ("G = K_1K_2", "K_1", "K_2", ""), (ORDER, 120, 120, 2))
    c.segment(low, (0, 0), width=0.9)
    c.label(low, r"Z\;(2)", pos="left", gap=4.5)
    c.point((0, 0), "1", pos="left", r=2.2)
    one = diamond(5.9, ("G/Z", r"K_1/Z \cong A_5", r"K_2/Z \cong A_5", ""), (ORDER // 2, 60, 60, 1))
    c.label(one, "1", pos="below", gap=4)
    c.segment((0.15, 0.8), (5.75, 0.8), color="muted", width=0.6, dash="dashed")
