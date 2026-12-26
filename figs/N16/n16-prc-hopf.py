"""N16, Chapter 2, fig:prc-hopf. Two maps that keep the length on the line. (a) x -> x + 1: the interval W = [0, 1) and
its preimages are disjoint, and the orbits go away. (b) x -> x - 1/x: an orbit comes back to [-1, 1] again and again.

Both panels have the time n across and the place x up. The program computes the orbit in (b) with 200 digits, checks
the number of visits to [-1, 1] in 55 steps, and checks that the two preimages of an interval have its length.
"""

from decimal import Decimal, getcontext

from mhb.figlib import FULL, figure, tint

getcontext().prec = 200
ALT = ("Two panels with the time across and the place up. Left: the point 0.3 moves up by 1 in each step, and the "
       "intervals W, T to the minus 1 of W, T to the minus 2 of W and T to the minus 3 of W lie below each other. "
       "Right: an orbit of x minus 1 over x stays for a while outside the strip from minus 1 to 1 and comes back to "
       "it many times.")

x, ORBIT = Decimal(3), []
for n in range(56):
    ORBIT.append(float(x))
    x = x - 1 / x
VISITS = [n for n, v in enumerate(ORBIT) if abs(v) <= 1]
assert len(VISITS) >= 8 and VISITS[-1] > 40, VISITS
assert max(abs(v) for v in ORBIT) < 6, max(abs(v) for v in ORBIT)


def roots(y):   # the two points x with x - 1/x = y
    s = (y * y + 4) ** 0.5
    return (y - s) / 2, (y + s) / 2


for a, b in ((-1, 1), (0.5, 2), (3, 7)):
    assert abs(sum(q - p for p, q in zip(roots(a), roots(b))) - (b - a)) < 1e-12


@figure("n16-prc-hopf", size=(FULL, 2.4), panels=2, aspect="auto", share=False, ratios=(1, 1.6), alt=ALT)
def hopf(a, b):
    for k, name in ((0, "W"), (-1, "T^{-1}W"), (-2, "T^{-2}W"), (-3, "T^{-3}W")):
        a.region([(0, k), (5, k), (5, k + 1), (0, k + 1)], color="accent", k=0.6 if k == 0 else 0.86, edge="white")
        a.label((2.5, k + 0.5), name, pos="center", size="footnotesize")
    a.axes(0, 5, -3, 5, "n", "x", xticks=(), yticks=(-3, -2, -1, 1, 2, 3, 4, 5), over=0.3, zero="")
    for n in range(5):
        a.point((n, 0.3 + n), color="ink", r=1.8)
    for n in range(4):
        a.helper((n, 0.3 + n), (n + 1, 1.3 + n))
    a.caption = "$x \\mapsto x + 1$"
    b.region([(0, -1), (58, -1), (58, 1), (0, 1)], color="accent", k=0.75)
    b.axes(0, 58, -6, 6, "n", "x", xticks=(10, 20, 30, 40, 50), yticks=(-4, -2, 2, 4, 6), over=1.2, zero="", bare=("x10",))
    b.path([(n, v) for n, v in enumerate(ORBIT)], color="light", width=0.6)
    for n, v in enumerate(ORBIT):
        b.point((n, v), color="accent" if abs(v) <= 1 else "ink", r=1.4)
    b.caption = "$x \\mapsto x - 1/x$"
