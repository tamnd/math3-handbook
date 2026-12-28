"""A15, Chapter 7, fig:gfit-almost-simple. The five groups between A_6 and its automorphism group.

The program works with the maps x -> (a x^t + b)/(c x^t + d) of the projective line over the field of 9 elements, t = 1 or 3.
The maps with t = 1 and ad - bc a square form A_6. The other elements belong to three cosets."""

from itertools import product

from mhb.figlib import WIDE, figure, tint

F9 = list(product(range(3), repeat=2))          # u + vi with i^2 = -1
ZERO, ONE, INF = (0, 0), (1, 0), None


def add(x, y):
    return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)


def mul(x, y):
    return ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)


def neg(x):
    return (-x[0] % 3, -x[1] % 3)


INV = {x: y for x in F9 for y in F9 if mul(x, y) == ONE}
SQUARES = {mul(x, x) for x in F9 if x != ZERO}
POINTS = [*F9, INF]


def cube(x):
    return x if x is INF else mul(x, mul(x, x))


def moebius(m, x):
    a, b, c, d = m
    num, den = (a, c) if x is INF else (add(mul(a, x), b), add(mul(c, x), d))
    return INF if den == ZERO else mul(num, INV[den])


COSETS = {}
for m in product(F9, repeat=4):
    det = add(mul(m[0], m[3]), neg(mul(m[1], m[2])))
    if det != ZERO:
        for t in (1, 3):
            g = tuple(POINTS.index(moebius(m, x if t == 1 else cube(x))) for x in POINTS)
            COSETS.setdefault((det in SQUARES, t), set()).add(g)


def order(g):
    n, h = 1, g
    while h != tuple(range(10)):
        n, h = n + 1, tuple(g[i] for i in h)
    return n


assert len(COSETS) == 4 and all(len(c) == 360 for c in COSETS.values())
ORDERS = {k: sorted({order(g) for g in c}) for k, c in COSETS.items()}
assert ORDERS[True, 1] == [1, 2, 3, 4, 5]
assert ORDERS[True, 3] == [2, 4, 6] and ORDERS[False, 1] == [2, 8, 10] and ORDERS[False, 3] == [4, 8]

TOP, LOW = (0, 3.3), (0, 0)
MID = [((-2.5, 1.65), "S_6", ORDERS[True, 3]), ((0, 1.65), r"\mathrm{PGL}_2(9)", ORDERS[False, 1]),
       ((2.5, 1.65), "M_{10}", ORDERS[False, 3])]
ALT = ("Five boxes. At the bottom is A6 of order 360, at the top Aut(A6) of order 1440. Between them are three boxes of order 720 "
       "beside each other. In the box of S6 are the orders 2, 4, 6, in the box of PGL2(9) the orders 2, 8, 10, and in the box of "
       "M10 the orders 4, 8. A line goes from each of the three boxes to the top box and to the bottom box.")


@figure("a15-gfit-almost-simple", size=(WIDE, 2.7), alt=ALT)
def almost_simple(c):
    for (x, y), name, orders in MID:
        c.segment(TOP, (x, y), width=0.9)
        c.segment(LOW, (x, y), width=0.9)
        c.rounded_rect(x - 0.95, y - 0.45, x + 0.95, y + 0.45, 0.12, color="ink", width=0.8, fill="white", layer=3)
        c.label((x, y + 0.2), name, pos="center")
        c.label((x, y - 0.2), ", ".join(map(str, orders)), pos="center", color="accent", size="footnotesize")
    for (x, y), name in ((TOP, r"\operatorname{Aut}(A_6)"), (LOW, "A_6")):
        c.rounded_rect(x - 0.95, y - 0.28, x + 0.95, y + 0.28, 0.12, color="ink", width=0.8, fill=tint("accent", 0.85), layer=3)
        c.label((x, y), name, pos="center")
    for y, n in ((3.3, 1440), (1.65, 720), (0, 360)):
        c.label((4.15, y), str(n), pos="center", color="muted", size="footnotesize")
