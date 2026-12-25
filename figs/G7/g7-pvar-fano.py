"""G7, Chapter 2, fig:pvar-fano. The projective plane over the field with two elements.

The seven points are the nonzero vectors of F_2^3. The program finds the seven lines ax + by + cz = 0, checks that each
has three points with the sum 0 and that two points lie on exactly one line, and draws six lines straight and the line
x + y + z = 0 as a circle.
"""

from itertools import combinations, product

import numpy as np

from mhb.figlib import figure, style

P = [v for v in product((0, 1), repeat=3) if any(v)]
LINES = {n: [v for v in P if sum(a * b for a, b in zip(n, v)) % 2 == 0] for n in P}
assert len(P) == 7 and all(len(L) == 3 for L in LINES.values())
assert all(sum(c) % 2 == 0 for L in LINES.values() for c in zip(*L))
assert all(sum(p in L and q in L for L in LINES.values()) == 1 for p, q in combinations(P, 2))

X, Y, Z = np.array((-1.0, 0.0)), np.array((1.0, 0.0)), np.array((0.0, np.sqrt(3)))
AT = {(1, 0, 0): X, (0, 1, 0): Y, (0, 0, 1): Z, (1, 1, 0): (X + Y) / 2, (0, 1, 1): (Y + Z) / 2, (1, 0, 1): (X + Z) / 2,
      (1, 1, 1): (X + Y + Z) / 3}
ROUND = (1, 1, 1)                      # the line x + y + z = 0
M, R = AT[1, 1, 1], 1 / np.sqrt(3)
for n, L in LINES.items():
    p, q, r = (AT[v] for v in L)
    det = np.linalg.det([q - p, r - p])
    assert (abs(det) < 1e-9) == (n != ROUND)
assert all(abs(np.linalg.norm(AT[v] - M) - R) < 1e-9 for v in LINES[ROUND])

ALT = ("A triangle with corners 100, 010 and 001, the midpoints 110, 011 and 101 of its sides, and the center 111. The "
       "three sides, the three lines from a corner through the center to a midpoint, and a circle through the three "
       "midpoints are the seven lines.")
POS = {(1, 0, 0): "below left", (0, 1, 0): "below right", (0, 0, 1): "above", (1, 1, 0): "below", (0, 1, 1): "right",
       (1, 0, 1): "left"}


@figure("g7-pvar-fano", size=(2.6, 2.3), alt=ALT)
def fano(cv):
    for n, L in LINES.items():
        if n != ROUND:
            p, q = max(combinations([AT[v] for v in L], 2), key=lambda e: np.linalg.norm(e[0] - e[1]))
            cv.segment(p, q, color="ink", width=style.VECTOR)
    cv.circle(M, R, color="accent", width=style.CURVE)
    for v, p in AT.items():
        if v in POS:
            cv.point(p, "".join(map(str, v)), pos=POS[v], size="footnotesize", r=2.2, gap=5)
    cv.point(M, r=2.2)
    cv.label(M + (0.18, 0), "111", pos="center", size="footnotesize")
