"""N13, Chapter 4, fig:hcz-opening. u = exp(-|x|^2), its Laplacian and its mixed derivative on the square |x_1|, |x_2| <= 2.5.

With s = |x|^2 the three functions are exp(-s), 4(s - 1) exp(-s) and 4 x_1 x_2 exp(-s) = 2 s exp(-s) sin(2 phi). The
largest absolute values are 1 (at 0), 4 (at 0) and 2/e = 0.736 (at s = 1, phi = 45 degrees). Each picture shows the sets
where |value| is above the parts 0.03, 0.1, 0.25, 0.5 and 0.75 of its largest value.
"""

import math

from mhb.figlib import FULL, figure

PARTS = (0.03, 0.1, 0.25, 0.5, 0.75)
B = 2.5


def solve(f, a, b):
    """The zero of f between a and b, where f changes its sign once."""
    s = f(a) > 0
    for _ in range(80):
        m = (a + b) / 2
        if (f(m) > 0) == s:
            a = m
        else:
            b = m
    return (a + b) / 2


def ring(r):
    return [(r * math.cos(math.pi * k / 90), r * math.sin(math.pi * k / 90)) for k in range(180)]


def lobe(c, turn):
    """The set where s exp(1 - s) sin(2 phi) > c in one quadrant."""
    p0 = math.asin(c) / 2
    ps = [p0 + (math.pi / 2 - 2 * p0) * (1 - math.cos(math.pi * k / 60)) / 2 for k in range(1, 60)]
    low = [(p, solve(lambda s: s * math.exp(1 - s) * math.sin(2 * p) - c, 0, 1)) for p in ps]
    high = [(p, solve(lambda s: s * math.exp(1 - s) * math.sin(2 * p) - c, 1, 40)) for p in ps]
    path = [(p0, 1.0)] + high + [(math.pi / 2 - p0, 1.0)] + low[::-1]
    return [(math.sqrt(s) * math.cos(p + turn), math.sqrt(s) * math.sin(p + turn)) for p, s in path]


grid = [(-B + i * B / 50, -B + j * B / 50) for i in range(101) for j in range(101)]
lap = [4 * (x * x + y * y - 1) * math.exp(-x * x - y * y) for x, y in grid]
mix = [4 * x * y * math.exp(-x * x - y * y) for x, y in grid]
assert round(max(map(abs, lap)), 9) == 4 and round(2 / math.e, 3) == 0.736 and max(mix) <= 2 / math.e
assert max(mix) > 0.7355
# the ratio of the norms in L^2: the integrals of 16 (s - 1)^2 e^{-2s} and 16 x^2 y^2 e^{-2s} have the ratio 8
assert round(math.sqrt(sum(m * m for m in mix) / sum(v * v for v in lap)), 3) == 0.354

ALT = ("Three squares. Left: a round blue hill, darkest at the center. Middle: a red disk that is darkest at the center, "
       "with a pale blue ring around it. Right: four spots, blue at the upper right and lower left, red at the upper "
       "left and lower right.")


def tone(c):
    return round(0.93 - 0.85 * c, 3)


@figure("n13-hcz-opening", size=(FULL * 0.95, 1.85), panels=3, share=True, alt=ALT)
def opening(u, d, m):
    for c in PARTS:
        u.region(ring(math.sqrt(-math.log(c))), color="series1", k=tone(c))

    def value(s):
        return (s - 1) * math.exp(-s)

    for c in PARTS:
        if c < math.exp(-2):
            d.region(ring(math.sqrt(solve(lambda s: value(s) - c, 2, 40))), color="series1", k=tone(c))
            d.region(ring(math.sqrt(solve(lambda s: value(s) - c, 1, 2))), color="white", k=0)
    for c in PARTS:
        d.region(ring(math.sqrt(solve(lambda s: value(s) + c, 0, 1))), color="series5", k=tone(c))
    for c in PARTS:
        for q in range(4):
            m.region(lobe(c, q * math.pi / 2), color=("series1", "series5")[q % 2], k=tone(c))
    for c, name in ((u, r"$u$"), (d, r"$\Delta u$"), (m, r"$\partial_1 \partial_2 u$")):
        c.polygon([(-B, -B), (B, -B), (B, B), (-B, B)], color="ink", width=0.8)
        c.caption = name
