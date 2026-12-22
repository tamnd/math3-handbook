"""T2, Chapter 1, fig:nfld-house. The algebraic integers of degree 2 whose conjugates lie in the disc |z| <= 2.

The program tests the 81 polynomials x^2 + bx + c with |b|, |c| <= 4 with integers. For b^2 < 4c the roots are a complex
pair with |z|^2 = c. For b^2 > 4c the roots are real, and they are at most 2 in absolute value when |b| <= 4 and the
values at 2 and -2 are not negative. It checks the counts 26 and 52, and that 6 numbers lie on the unit circle.
"""

import math

from mhb.figlib import HALF, figure

POLYS = []
for b in range(-4, 5):
    for c in range(-4, 5):
        d = b * b - 4 * c
        if d >= 0 and math.isqrt(d) ** 2 == d:
            continue                                      # reducible
        if (c <= 4) if d < 0 else (4 + 2 * b + c >= 0 and 4 - 2 * b + c >= 0 and abs(b) <= 4):
            POLYS.append((b, c))
PTS = []
for b, c in POLYS:
    d = b * b - 4 * c
    for s in (1, -1):
        z = complex(-b / 2, s * math.sqrt(-d) / 2) if d < 0 else complex((-b + s * math.sqrt(d)) / 2, 0)
        assert abs(z) <= 2 + 1e-12 and abs(z * z + b * z + c) < 1e-9
        PTS.append((z.real, z.imag, d < 0 and c == 1))
assert len(POLYS) == 26 and len(PTS) == 52
assert sum(p[2] for p in PTS) == 6 and sum(p[1] == 0 for p in PTS) == 8
assert all(p[2] == (abs(math.hypot(p[0], p[1]) - 1) < 1e-9) for p in PTS)

ALT = ("The disc of radius 2 with 52 dots in a pattern that is symmetric in both axes. Six hollow dots lie on the unit "
       "circle at i, -i and the four points (plus or minus 1 plus or minus sqrt(-3))/2. Eight dots lie on the real "
       "axis. The other dots lie on vertical lines at the multiples of one half.")


@figure("t2-nfld-house", size=(HALF + 1.0, 3.5), alt=ALT)
def plot(c):
    c.axes(-2, 2, -2, 2, xlabel="", ylabel="", xticks=(), yticks=(), over=0.35, zero="")
    c.circle((0, 0), 2, color="muted", width=0.6)
    c.circle((0, 0), 1, color="muted", width=0.6)
    for x, y, unit in PTS:
        c.point((x, y), color="accent", hollow=unit, r=2.1 if unit else 1.8)
    c.label((1, 0), "1", pos="below right", size="footnotesize")
    c.label((2, 0), "2", pos="below right", size="footnotesize")
