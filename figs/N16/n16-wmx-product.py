"""N16, Chapter 4, fig:wmx-product. An orbit under R_alpha x R_alpha and one under R_alpha x R_beta.

The first 120 points, with alpha = sqrt 2 - 1 and beta = sqrt 3 - 1, from the start (0.3, 0). The program asserts that
x - y is 0.3 modulo 1 at each point on the left, and that the points on the right visit each of the 25 equal boxes.
"""

import math

from mhb.figlib import FULL, figure

ALPHA, BETA, N, D = math.sqrt(2) - 1, math.sqrt(3) - 1, 120, 0.3
SAME = [((D + n * ALPHA) % 1.0, (n * ALPHA) % 1.0) for n in range(N)]
OTHER = [((D + n * ALPHA) % 1.0, (n * BETA) % 1.0) for n in range(N)]
assert all(abs((x - y - D + 0.5) % 1.0 - 0.5) < 1e-12 for x, y in SAME)
assert len({(int(5 * x), int(5 * y)) for x, y in OTHER}) == 25

ALT = ("Two unit squares with 120 points each. Left, all points lie on two parallel segments of slope 1, which are one "
       "closed line on the torus. Right, the points are spread over the whole square.")


@figure("n16-wmx-product", size=(FULL * 0.95, 2.5), panels=2, share=True, alt=ALT)
def product(left, right):
    left.polyline([(D, 0), (1, 1 - D)], color="muted", width=0.7)
    left.polyline([(0, 1 - D), (D, 1)], color="muted", width=0.7)
    for c, pts in ((left, SAME), (right, OTHER)):
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
        for p in pts:
            c.point(p, color="accent", r=1.4)
        for t in (0, 1):
            c.label((t, 0), str(t), pos="below", size="scriptsize")
        c.label((0, 1), "1", pos="left", size="scriptsize")
    left.label((D, 0), "0.3", pos="below", size="scriptsize")
    left.label((0.5, 1), r"R_\alpha \times R_\alpha", pos="above", size="footnotesize", gap=4)
    right.label((0.5, 1), r"R_\alpha \times R_\beta", pos="above", size="footnotesize", gap=4)
