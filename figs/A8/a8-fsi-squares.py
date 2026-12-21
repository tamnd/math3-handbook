"""A8, Chapter 10, fig:fsi-squares. The squaring map of Q_8 and the counts r(g) of square roots.

The program builds Q_8 from the matrices sigma(i), sigma(j), sigma(k) of the chapter and draws the arrow g -> g^2
for each element. It checks that the six elements +-i, +-j, +-k square to -1 and that +-1 square to 1, so that
r(1) = 2, r(-1) = 6 and r(g) = 0 for the others. It checks these counts against r = sum nu(chi) chi with the
indicators 1, 1, 1, 1, -1 and the table of Q_8.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

E = np.eye(2, dtype=complex)
SI, SJ = np.array([[1j, 0], [0, -1j]]), np.array([[0, 1], [-1, 0]], dtype=complex)
SK = SI @ SJ
assert np.allclose(SK, [[0, 1j], [1j, 0]])
NAMES = ["1", "-1", "i", "-i", "j", "-j", "k", "-k"]
ELEMS = [E, -E, SI, -SI, SJ, -SJ, SK, -SK]
SQ = {}
for n, m in zip(NAMES, ELEMS):
    s = m @ m
    SQ[n] = next(n2 for n2, m2 in zip(NAMES, ELEMS) if np.allclose(s, m2))
R = {n: sum(1 for x in NAMES if SQ[x] == n) for n in NAMES}
assert SQ["1"] == SQ["-1"] == "1" and all(SQ[n] == "-1" for n in NAMES[2:])
assert R["1"] == 2 and R["-1"] == 6 and all(R[n] == 0 for n in NAMES[2:])
# r = sum nu chi on the classes 1, -1, {+-i}, {+-j}, {+-k}.
TABLE = [[1, 1, 1, 1, 1], [1, 1, 1, -1, -1], [1, 1, -1, 1, -1], [1, 1, -1, -1, 1], [2, -2, 0, 0, 0]]
NU = [1, 1, 1, 1, -1]
r = [sum(n * row[j] for n, row in zip(NU, TABLE)) for j in range(5)]
assert r == [R["1"], R["-1"], R["i"], R["j"], R["k"]]

ALT = ("The eight elements of Q 8 with an arrow from each element to its square. The six elements plus or minus i, "
       "j, k sit on a ring round minus 1 and point to it; minus 1 points to 1, and 1 points to itself. Labels: r of "
       "1 = 2, r of minus 1 = 6, and r = 0 on the ring.")


@figure("a8-fsi-squares", size=(4.3, 2.1), alt=ALT)
def squares(c):
    one, mone = (0.0, 0.0), (4.2, 0.0)
    rad = 1.6
    ring = ["i", "j", "k", "-i", "-j", "-k"]
    angs = [45, 90, 135, 225, 270, 315]
    for n, a in zip(ring, angs):
        assert SQ[n] == "-1"
        p = (mone[0] + rad * math.cos(math.radians(a)), mone[1] + rad * math.sin(math.radians(a)))
        c.point(p, n, pos=a, size="footnotesize")
        d = (mone[0] - p[0], mone[1] - p[1])
        L = math.hypot(*d)
        c.arrow((p[0] + 0.15 * d[0] / L, p[1] + 0.15 * d[1] / L),
                (mone[0] - 0.22 * d[0] / L, mone[1] - 0.22 * d[1] / L), color="accent", width=0.6)
    c.point(mone, "-1", pos="right", size="footnotesize", gap=4.0)
    c.point(one, "1", pos="below", size="footnotesize")
    c.arrow((mone[0] - 0.22, 0), (one[0] + 0.22, 0), color="accent", width=0.6)
    loop = [(one[0] + 0.32 * math.cos(math.radians(t)), one[1] + 0.32 + 0.32 * math.sin(math.radians(t)))
            for t in np.linspace(-60, 240, 40)]
    c.path(loop, color="accent", width=0.6, arrow="->")
    c.label((one[0], -0.75), "r(1) = 2", pos="center", size="footnotesize")
    c.label((mone[0], -2.15), "r(-1) = 6", pos="center", size="footnotesize")
    c.label((mone[0] + 2.2, 0), "r = 0", pos="right", size="footnotesize", color="muted")
