"""G12, Chapter 5, fig:lhaa-axb.

The left translates (2^k, 2^k m) Q of the box Q: 1 <= a <= 2, 0 <= b <= 1 in the group of the maps x -> a x + b, with b
to the right and a upward.

The program multiplies the corners of Q, checks the boxes 2^k <= a <= 2^(k+1), 2^k m <= b <= 2^k (m + 1), and finds
the left measure 1/2 of each box as the integral of da db/a^2.
"""

import math

from mhb.figlib import FULL, figure, tint


def product(g, h):
    return g[0] * h[0], g[0] * h[1] + g[1]


def measure(a0, a1, b0, b1):
    """The integral of a^(-2) over the box, by the midpoint rule in log a."""
    n, u, v = 2000, math.log(a0), math.log(a1)
    d = (v - u) / n
    return (b1 - b0) * sum(math.exp(-(u + (i + 0.5) * d)) for i in range(n)) * d


B0, B1 = -2, 4
BOXES = []
for k in (1, 0, -1, -2, -3):
    s = 2.0 ** k
    for m in range(int(B0 / s), int(B1 / s)):
        corners = [product((s, s * m), h) for h in ((1, 0), (1, 1), (2, 1), (2, 0))]
        for got, want in zip(corners, ((s, s * m), (s, s * (m + 1)), (2 * s, s * (m + 1)), (2 * s, s * m))):
            assert math.isclose(got[0], want[0]) and math.isclose(got[1], want[1], abs_tol=1e-12)
        assert math.isclose(measure(s, 2 * s, s * m, s * (m + 1)), 0.5, abs_tol=1e-6)
        BOXES.append((k, m, [(b, a) for a, b in corners]))
ALT = ("The upper half-plane, cut into boxes. The top row has squares of side 2, the next row has squares of side 1, and "
       "each row below has squares of half the side. One square of side 1 is shaded.")


@figure("g12-lhaa-axb", size=(0.9 * FULL, 3.1), alt=ALT)
def picture(c):
    for k, m, pts in BOXES:
        if (k, m) == (0, 0):
            c.polygon(pts, fill=tint("accent", 0.75), color="accent", width=1.2, layer=3)
        else:
            c.polygon(pts, color="muted", width=0.6 if k > -2 else 0.45, layer=1)
    c.axes(B0, B1, 0, 4, xlabel="b", ylabel="a", xticks=[0, 1], xticklabels=["0", "1"], yticks=[1, 2, 4],
           origin=(0, 0), over=0.35, zero="0", halo=True, bare=("y1", "y2", "y4"))
    for y in (1, 2, 4):
        c.label((B0, y), str(y), pos="left", gap=3, size="footnotesize")
    c.label((0.5, 1.5), "Q", pos="center")
