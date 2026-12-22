"""G7, Chapter 5, fig:tspc-char2. The conic xz = y^2 over F_4 and its five tangent lines through one point.

The elements 0, 1, w, w^2 of F_4 have the numbers 0, 1, 2, 3. The sum of two of them is the bitwise sum of the numbers. The
program finds the points of the conic and their tangent lines x z0 + z x0 = 0.
"""

import itertools

from mhb.figlib import WIDE, figure, style

mul = lambda a, b: 0 if a * b == 0 else 1 + (a - 1 + b - 1) % 3
assert all(mul(a, b ^ c) == mul(a, b) ^ mul(a, c) for a, b, c in itertools.product(range(4), repeat=3))
plane = [(1, a, b) for a in range(4) for b in range(4)] + [(0, 1, a) for a in range(4)] + [(0, 0, 1)]
conic = [(x, y, z) for x, y, z in plane if mul(x, z) == mul(y, y)]
assert len(plane) == 21 and len(conic) == 5
lines = {p: [q for q in plane if mul(q[0], p[2]) ^ mul(q[2], p[0]) == 0] for p in conic}
for p, line in lines.items():
    assert len(line) == 5 and [q for q in line if q in conic] == [p] and (0, 1, 0) in line
assert len({tuple(v) for v in lines.values()}) == 5 and (0, 1, 0) not in conic
affine = sorted((mul(x, 1 if z == 1 else {2: 3, 3: 2}[z]), mul(y, 1 if z == 1 else {2: 3, 3: 2}[z])) for x, y, z in conic if z)
assert affine == [(0, 0), (1, 1), (2, 3), (3, 2)]

TOP, C = 4.35, (1.5, 4.35)
NAMES = ["0", "1", r"\omega", r"\omega^2"]
ALT = ("A grid of sixteen points with a horizontal line above it. Four grid points are marked, one in each column. From each one "
       "its column goes up as a line, and the four lines bend together to one point on the upper line. A fifth marked point "
       "lies on the upper line.")


@figure("g7-tspc-char2", size=(WIDE * 0.62, 2.7), alt=ALT)
def char2(c):
    for x in range(4):
        c.path([(x, -0.3), (x, 3.25), C], color="ink", width=0.7)
        c.label((x, -0.3), NAMES[x], pos="below", size="footnotesize", gap=3)
        c.label((-0.3, x), NAMES[x], pos="left", size="footnotesize", gap=3)
    c.segment((-0.6, TOP), (4.1, TOP), color="ink", width=0.7)
    for x, y in itertools.product(range(4), repeat=2):
        c.point((x, y), color="muted", r=1.2)
    for p in affine:
        c.point(p, color="accent", r=2.8)
    c.point((3.7, TOP), color="accent", r=2.8)
    c.point(C, color="ink", r=2.2, hollow=True)
    c.label(C, "[0 : 1 : 0]", pos="above", size="footnotesize", gap=4)
    c.label((3.7, TOP), "[1 : 0 : 0]", pos="above", size="footnotesize", gap=5)
    c.label((4.1, TOP), "z = 0", pos="right", size="footnotesize", gap=3)
