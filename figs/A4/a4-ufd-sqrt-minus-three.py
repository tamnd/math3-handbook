"""A4, Chapter 4, fig:ufd-sqrt-minus-three. Z[sqrt(-3)] inside the Eisenstein integers Z[w].

With w = (-1 + sqrt(-3))/2, the ring Z[w] is the triangular lattice of the points m + n w. The points with n even form
Z[sqrt(-3)]. The elements of norm 4 of Z[sqrt(-3)] are +-2 and +-1 +- sqrt(-3), six points on the circle of radius 2.
In Z[w] they are the associates of 2: 2 u for the six units u. The program checks these facts.
"""

import cmath
import math

from mhb.figlib import FULL, figure, style

W = complex(-0.5, math.sqrt(3) / 2)
assert abs(W ** 3 - 1) < 1e-12 and abs(W * W + W + 1) < 1e-12
UNITS = [(-W) ** k for k in range(6)]
assert all(abs(abs(u) - 1) < 1e-12 for u in UNITS)
S3 = complex(0, math.sqrt(3))
NORM4 = [(a, b) for a in range(-3, 4) for b in range(-2, 3) if a * a + 3 * b * b == 4]
assert sorted(NORM4) == [(-2, 0), (-1, -1), (-1, 1), (1, -1), (1, 1), (2, 0)]
for a, b in NORM4:
    z = a + b * S3
    assert min(abs(z - 2 * u) for u in UNITS) < 1e-12
VALUES = [1, -W * W, W, -1, W * W, -W]
assert abs(-2 * W - (1 - S3)) < 1e-12 and abs(-2 * W * W - (1 + S3)) < 1e-12

ALT = ("Two panels. Left: a triangular lattice of points around the origin. The points in every other row are "
       "filled and form Z adjoined the square root of -3; the points in the rows between are open. A circle of radius "
       "2 passes through the six filled points 2, -2 and 1 plus or minus the square root of -3, -1 plus or minus the "
       "square root of -3. Right: the unit circle with six points at the sixth roots of unity, labelled 1, -omega "
       "squared, omega, -1, omega squared and -omega, and a dashed circle of radius 2 through 2, 1 + sqrt(-3) and "
       "1 - sqrt(-3).")


@figure("a4-ufd-sqrt-minus-three", size=(FULL, 2.7), panels=2, share=False, aspect="equal", alt=ALT)
def sqrt_minus_three(a, b):
    for cv in (a, b):
        cv.path([(-3.0, 0), (3.2, 0)], color="muted", width=style.AXIS, arrow="->")
        cv.path([(0, -2.6), (0, 2.8)], color="muted", width=style.AXIS, arrow="->")
    a.circle((0, 0), 2, color="accent", width=style.CTRL)
    for n in range(-3, 4):
        for m in range(-5, 5):
            z = m + n * W
            if abs(z.real) <= 2.9 and abs(z.imag) <= 2.7:
                a.point((z.real, z.imag), r=1.5, color="ink", hollow=(n % 2 != 0))
    for (x, y), name, pos in [((2, 0), "2", "below right"), ((-2, 0), "-2", "below left"),
                              ((1, 1), r"1 + \sqrt{-3}", "above right"), ((1, -1), r"1 - \sqrt{-3}", "below right"),
                              ((-1, 1), None, None), ((-1, -1), None, None)]:
        p = (x, y * math.sqrt(3))
        a.point(p, r=2.0, color="accent")
        if name:
            a.label(p, name, pos=pos, size="scriptsize", halo=True)
    a.caption = r"$\mathbb{Z}[\sqrt{-3}]$ inside $\mathbb{Z}[\omega]$"
    b.circle((0, 0), 1, color="ink", width=style.CTRL)
    b.circle((0, 0), 2, color="muted", width=style.AXIS, dash="dashed")
    names = ["1", r"-\omega^2", r"\omega", "-1", r"\omega^2", r"-\omega"]
    for k in range(6):
        u = cmath.exp(1j * math.pi * k / 3)
        assert abs(u - VALUES[k]) < 1e-12
        b.point((u.real, u.imag), r=1.8, color="ink")
        b.label((u.real, u.imag), names[k], pos=60 * k, size="scriptsize", halo=True)
    for z, name, pos in [(2, "2", "below right"), (1 + S3, r"-2\omega^2 = 1 + \sqrt{-3}", "right"),
                         (1 - S3, r"-2\omega = 1 - \sqrt{-3}", "right")]:
        b.point((z.real, z.imag), r=2.0, color="accent")
        b.label((z.real, z.imag), name, pos=pos, size="scriptsize", halo=True)
    b.caption = r"the six units and the associates of $2$"
