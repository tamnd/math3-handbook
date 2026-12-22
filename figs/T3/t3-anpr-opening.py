"""T3, Chapter 5, fig:anpr-opening. The primes below 400 on a spiral with eight rays, one ray for each class modulo 8.

The number n is on the ray n mod 8 at the distance 5 + n/8 from the centre. The program checks that 2 is the only prime
on an even ray and that the classes 1, 3, 5 and 7 have 15, 20, 22 and 20 primes below 400."""

from math import cos, pi, sin

from _anpt import primes
from mhb.figlib import FULL, figure

P = primes(399)
CLASS = {a: [p for p in P if p % 8 == a] for a in range(8)}
assert [len(CLASS[a]) for a in (1, 3, 5, 7)] == [15, 20, 22, 20]
assert [p for p in P if p % 2 == 0] == [2]
COLOR = {1: "series1", 3: "series2", 5: "series3", 7: "series4"}
ALT = ("Eight rays from a centre, numbered 0 to 7, with a light spiral that crosses the rays at the numbers up to 400. The "
       "primes are marked on the rays 1, 3, 5 and 7 with circles, squares, diamonds and triangles, 15, 20, 22 and 20 of "
       "them, with no visible pattern. One dot near the centre on the ray 2 is the prime 2, and the rays 0, 4 and 6 have no mark.")


def at(n, r=None):
    r = 5 + n / 8 if r is None else r
    return r * cos(n * pi / 4), r * sin(n * pi / 4)


@figure("t3-anpr-opening", size=(FULL * 0.8, FULL * 0.8), alt=ALT)
def opening(c):
    for a in range(8):
        c.construction(at(a, 4), at(a, 56))
        c.label(at(a, 59), str(a), pos="center", size="small", color="ink" if a % 2 else "muted")
    c.curve([at(n) for n in range(1, 401)], color="light", width=0.3)
    c.point(at(2), color="ink", r=1.7)
    for a in (1, 3, 5, 7):
        for p in CLASS[a]:
            x, y = at(p)
            if a == 1:
                c.point((x, y), color=COLOR[a], r=1.7)
                continue
            h = {3: 0.62, 5: 0.85, 7: 0.85}[a]
            shape = {3: [(-h, -h), (h, -h), (h, h), (-h, h)], 5: [(-h, 0), (0, -h), (h, 0), (0, h)],
                     7: [(-h, -0.7 * h), (h, -0.7 * h), (0, h)]}[a]
            c.polygon([(x + u, y + v) for u, v in shape], fill=COLOR[a], color=COLOR[a], width=0.3)
