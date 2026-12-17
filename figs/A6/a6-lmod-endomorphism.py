"""A6, Chapter 1, fig:lmod-endomorphism. The endomorphisms of Z/6 as a module over itself, on a clock of 6 points.

Left: the left action of r = 5, x -> 5x, which swaps 1 and 5, swaps 2 and 4, and fixes 0 and 3. Right: the
endomorphism rho_2 with rho_2(1) = 2, which is right multiplication x -> 2x. The program checks that every additive map
of Z/6 that commutes with the action is a right multiplication by its value at 1, and that doing rho_a and then rho_b
is rho_(ab).
"""

import math

from mhb.figlib import FULL, figure

N = 6
R = 5
A = 2


def rho(a):
    return lambda x: (x * a) % N


# every module endomorphism f of Z/6 is fixed by f(1): f(x) = f(x * 1) = x f(1)
for a in range(N):
    f = rho(a)
    assert all(f((r * x) % N) == (r * f(x)) % N for r in range(N) for x in range(N))
assert all(rho(b)(rho(a)(x)) == rho(a * b)(x) for a in range(N) for b in range(N) for x in range(N))

ALT = ("Two clocks, each with six dots 0 to 5 on a circle. Left, labelled r times x with r = 5: curved arrows "
       "go from 1 to 5 and back, and from 2 to 4 and back; 0 and 3 have no arrows. Right, labelled rho 2: curved "
       "arrows go from 1 to 2, 2 to 4, 3 to 0, 4 to 2 and 5 to 4.")


def pos(k):
    t = math.pi / 2 - 2 * math.pi * k / N
    return math.cos(t), math.sin(t)


def clock(c, f, title):
    c.circle((0, 0), 1.0, color="light", width=0.5)
    for k in range(N):
        x, y = pos(k)
        c.point((x, y), str(k), pos=math.degrees(math.atan2(y, x)), r=2.0)
    for k in range(N):
        m = f(k)
        if m == k:
            continue
        (x0, y0), (x1, y1) = pos(k), pos(m)
        # bend each chord a little to its left, so that the two arrows of a swapped pair do not overlap
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -(y1 - y0), x1 - x0
        d = math.hypot(nx, ny)
        bx, by = mx + 0.12 * nx / d, my + 0.12 * ny / d
        c.path([(x0 * 0.9, y0 * 0.9), (bx, by), (x1 * 0.9, y1 * 0.9)], smooth=True, arrow="->", color="accent",
               width=0.8)
    c.caption = title


@figure("a6-lmod-endomorphism", size=(FULL, 2.0), panels=2, alt=ALT)
def endomorphism(a, b):
    clock(a, lambda x: (R * x) % N, r"left action $x \mapsto 5x$")
    clock(b, rho(A), r"$\rho_2 : x \mapsto x \cdot 2$")
