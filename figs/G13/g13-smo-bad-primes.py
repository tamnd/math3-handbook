"""G13, Chapter 10, fig:smo-bad-primes. The affine points of y^2 + y = x^3 - x over F_p for five primes."""

from mhb.figlib import FULL, figure

PRIMES = (2, 3, 5, 7, 37)


def points(p):
    return [(x, y) for x in range(p) for y in range(p) if (y * y + y - x ** 3 + x) % p == 0]


def singular(p):
    return [(x, y) for x, y in points(p) if (2 * y + 1) % p == 0 and (3 * x * x - 1) % p == 0]


assert [singular(p) for p in PRIMES] == [[], [], [], [], [(5, 18)]]
COUNTS = [len(points(p)) for p in PRIMES]
assert COUNTS[:4] == [4, 6, 7, 8]
ALT = ("Five squares with the points of the curve over F_p for p = 2, 3, 5, 7 and 37. The first four have " +
       ", ".join(map(str, COUNTS[:3])) + f" and {COUNTS[3]} points. The last one has {COUNTS[4]} points, and one of them, (5, 18), "
       "has a ring and a label.")


@figure("g13-smo-bad-primes", size=(FULL, 1.75), alt=ALT)
def bad_primes(c):
    left = 0.0
    for p in PRIMES:
        side = 1.9 if p < 37 else 3.2
        step = side / p
        e = 0 if p < 37 else 0.07                    # the points of the large square stay clear of the frame
        c.path([(left - e, -e), (left + side + e, -e), (left + side + e, side + e), (left - e, side + e)], color="muted", width=0.6,
               closed=True, layer=0)
        if p < 37:
            for i in range(1, p):
                c.segment((left + i * step, 0), (left + i * step, side), color="light", width=0.4, layer=0)
                c.segment((left, i * step), (left + side, i * step), color="light", width=0.4, layer=0)
        for x, y in points(p):
            q = (left + (x + 0.5) * step, (y + 0.5) * step)
            c.point(q, color="accent", r=2.2 if p < 37 else 1.3)
            if (x, y) in singular(p):
                c.circle(q, 0.1, color="ink", width=0.8)
                c.label(q, "(5, 18)", pos="right", size="footnotesize", gap=3.6)
        c.label((left + side / 2, 0), f"p = {p}", pos="below", size="footnotesize", gap=5)
        left += side + 0.35
