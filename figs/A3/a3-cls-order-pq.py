"""A3, Chapter 12, fig:cls-order-pq. The twists of Z/7 that build the nonabelian groups of order 21 and 14.

The seven points are the elements 0, ..., 6 of Z/7 on a circle. Panel (a) draws the map x -> 2x: 0 stays fixed and the
other six points form the two orbits {1, 2, 4} and {3, 6, 5}, since 2 has order 3 in U(7). Panel (b) draws x -> -x,
an automorphism of order 2 that swaps 1 and 6, 2 and 5, 3 and 4. The program checks that both maps are automorphisms
of Z/7, the orders 3 and 2, and the orbits.
"""

import math

from mhb.figlib import FULL, figure


def orbits(a, q=7):
    seen, out = set(), []
    for x in range(1, q):
        if x not in seen:
            orb, y = [], x
            while y not in orb:
                orb.append(y)
                y = a * y % q
            seen.update(orb)
            out.append(orb)
    return out


def mult_order(a, q=7):
    k, y = 1, a % q
    while y != 1:
        k, y = k + 1, y * a % q
    return k


assert mult_order(2) == 3 and mult_order(6) == 2
assert orbits(2) == [[1, 2, 4], [3, 6, 5]]
assert orbits(6) == [[1, 6], [2, 5], [3, 4]]


def at(x):
    t = math.radians(90 - 360 * x / 7)
    return (math.cos(t), math.sin(t))


def short(p, q, s=0.1):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + s * u[0], p[1] + s * u[1]), (q[0] - s * u[0], q[1] - s * u[1])


ALT = ("Two circles of seven points labelled 0 to 6. (a) Arrows from each x to 2x: a triangle of arrows 1 to 2 to 4 to "
       "1 and a second triangle 3 to 6 to 5 to 3, with 0 fixed. (b) Two-headed arrows joining 1 and 6, 2 and 5, and 3 "
       "and 4, with 0 fixed.")


def dial(c, a, cols):
    for x in range(7):
        p = at(x)
        c.point(p, color="ink", r=1.6)
        c.label(p, str(x), pos=90 - 360 * x / 7, size="footnotesize")
    for orb, col in zip(orbits(a), cols):
        for x in orb:
            y = a * x % 7
            if a == 6 and x > y:
                continue
            p, q = short(at(x), at(y))
            c.arrow(p, q, color=col, width=0.7)
            if a == 6:
                c.arrow(q, p, color=col, width=0.7)


@figure("a3-cls-order-pq", size=(FULL, 2.3), panels=2, alt=ALT)
def twists(a, b):
    a.caption = r"$x \mapsto 2x$, of order $3$: order $21$"
    dial(a, 2, ["series1", "series2"])
    b.caption = r"$x \mapsto -x$, of order $2$: $D_7$"
    dial(b, 6, ["series1", "series2", "series3"])
