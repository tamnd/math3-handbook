"""N1, Chapter 4, fig:ser-harmonic-integral. The harmonic sum against the area under the curve y = 1/x.

The rectangle of the term 1/k stands over [k, k + 1] with height 1/k. On that interval the curve y = 1/x lies below
the top of the rectangle, so the eight rectangles, of total area s_8 = 1 + 1/2 + ... + 1/8 (about 2.718), hold the
region under the curve from 1 to 9. That area is ln 9, about 2.197 (Chapter 16 defines ln). The program checks that
1/x <= 1/k on each [k, k + 1] at sample points, and the two numbers.
"""

import math
from fractions import Fraction

from mhb.figlib import WIDE, figure

N = 8
S = sum(Fraction(1, k) for k in range(1, N + 1))
assert abs(float(S) - 2.7179) < 1e-3 and abs(math.log(N + 1) - 2.1972) < 1e-3
for k in range(1, N + 1):
    assert all(1 / (k + t / 10) <= 1 / k for t in range(11))


@figure("n1-harmonic-integral", size=(WIDE, 2.2), aspect="auto", alt="Rectangles of heights 1, 1/2, ..., 1/8 above the curve y = 1/x from 1 to 9.")
def harmonic_integral(c):
    c.axes(0, N + 1.4, 0, 1.15, xlabel="x", ylabel="y", xticks=list(range(1, N + 2)), yticks=[0.5, 1],
           yticklabels=[r"$\tfrac12$", "1"])
    xs = [1 + i * N / 200 for i in range(201)]
    c.region([(1, 0)] + [(x, 1 / x) for x in xs] + [(N + 1, 0)], k=0.75)
    for k in range(1, N + 1):
        c.polygon([(k, 0), (k + 1, 0), (k + 1, 1 / k), (k, 1 / k)], width=0.5)
    c.function(lambda x: 1 / x, 0.87, N + 1.3)
    c.label((N + 1.3, 1 / (N + 1.3)), "y = 1/x", pos="above", color="accent", size="footnotesize")
