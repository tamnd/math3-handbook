"""A7, Chapter 10, fig:dede-steinitz. P + Q (direct sum) is isomorphic to R + PQ for R = Z[sqrt(-5)].

Four lattices side by side: P, Q, R and PQ = (1 + sqrt(-5)). The program checks the isomorphism (x, y) -> (x + y, 3x + 2y)
of exr:dede-sum on the generators: it maps P + Q into R + PQ, and (u, w) -> (-2u + w, 3u - w) maps back and is its
inverse. In a window of six columns the filled fractions are 1/2, 1/3, 1 and 1/6.
"""

import math

from mhb.figlib import FULL, figure

IN = {"P": lambda a, b: (a - b) % 2 == 0, "Q": lambda a, b: (a - b) % 3 == 0, "R": lambda a, b: True,
      "PQ": lambda a, b: (a - b) % 6 == 0}
WINDOW = [(a, b) for a in range(-2, 4) for b in range(-1, 2)]
COUNT = {n: sum(f(*u) for u in WINDOW) for n, f in IN.items()}
assert COUNT == {"P": 9, "Q": 6, "R": 18, "PQ": 3}


def lin(s, x, t, y):
    return (s * x[0] + t * y[0], s * x[1] + t * y[1])


BOX = [(a, b) for a in range(-3, 4) for b in range(-3, 4)]
for x in filter(lambda u: IN["P"](*u), BOX):
    for y in filter(lambda u: IN["Q"](*u), BOX):
        u, w = lin(1, x, 1, y), lin(3, x, 2, y)
        assert IN["PQ"](*w) and lin(-2, u, 1, w) == x and lin(3, u, -1, w) == y
for u in BOX:
    for w in filter(lambda z: IN["PQ"](*z), BOX):
        assert IN["P"](*lin(-2, u, 1, w)) and IN["Q"](*lin(3, u, -1, w))
# PQ = (1 + sqrt(-5)): (1 + s)(m + n s) = (m - 5n) + (m + n) s, and m - 5n = m + n modulo 6, index 1 + 5 = 6
assert all(IN["PQ"](m - 5 * n, m + n) for m in range(-6, 7) for n in range(-6, 7))

ALT = ("Four small lattices of three rows with six points, joined by signs: P, a direct sum sign, Q, an isomorphism sign, "
       "R, a direct sum sign, PQ. In P half of the points are filled, in Q a third, in R all, in PQ one in six. Below "
       "them stand the indices 2, 3, 1 and 6.")

COL = "accent"
S = math.sqrt(5)
STEP = 8.0


@figure("a7-dede-steinitz", size=(FULL, 1.5), alt=ALT)
def steinitz(c):
    for k, (name, index) in enumerate((("P", 2), ("Q", 3), ("R", 1), ("PQ", 6))):
        x0 = k * STEP
        for a, b in WINDOW:
            c.point((x0 + a, b * S), color=COL, hollow=not IN[name](a, b), r=1.7)
        c.label((x0 + 0.5, S + 0.7), name, pos="above", size="small")
        c.text((x0 + 0.5, -S - 0.7), f"index {index}", pos="below", size="footnotesize", color="muted")
    for k, sign in enumerate((r"\oplus", r"\cong", r"\oplus")):
        c.label((k * STEP + 4.5, 0), sign, pos="center")
