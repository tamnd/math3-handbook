"""T3, Chapter 4, fig:anch-table. The characters modulo 5 and modulo 8 as arrows on the unit circle.

The program checks that the functions are multiplicative and that the arrows of each row but the first add to 0."""

import cmath

from _anch import by_powers
from mhb.figlib import FULL, figure

FIVE = [by_powers(5, 2, z) for z in (1, 1j, -1, -1j)]
UNITS = {1: (0, 0), 5: (0, 1), 7: (1, 0), 3: (1, 1)}         # n = (-1)^i 5^j modulo 8
EIGHT = [[ep ** UNITS[n][0] * om ** UNITS[n][1] if n in UNITS else 0 for n in range(8)]
         for ep, om in ((1, 1), (-1, 1), (1, -1), (-1, -1))]
for table in (FIVE, EIGHT):
    q = len(table[0])
    for k, v in enumerate(table):
        assert all(abs(v[m * n % q] - v[m] * v[n]) < 1e-12 for m in range(q) for n in range(q))
        assert abs(sum(v) - (0 if k else 4)) < 1e-12
assert EIGHT[1][1::2] == [1, -1, 1, -1] and EIGHT[2][1::2] == [1, -1, -1, 1]
ALT = ("Two tables of small circles with four rows each. Left: the values at n = 1 to 5 of the characters modulo 5. In "
       "the row chi(2) = i the arrows point right, up, down and left, and a dot stands at n = 5. Right: the values at "
       "n = 1 to 8 modulo 8. All arrows point right or left, and dots stand at the even n.")
R = 0.38


@figure("t3-anch-table", size=(FULL, 1.75), alt=ALT)
def table(c):
    for x0, rows, names, head in (
            (0, FIVE, ("1", "i", "-1", "-i"), r"\chi(2)"),
            (8.2, EIGHT, ("1, 1", "-1, 1", "1, -1", "-1, -1"), r"\varepsilon, \omega")):
        q = len(rows[0])
        for n in range(1, q + 1):
            c.label((x0 + n, 0.75), str(n), pos="center", size="footnotesize", gap=0)
        c.label((x0 + 0.42, 0.75), head, pos="left", size="footnotesize", gap=0)
        c.segment((x0 - 1.2, 0.5), (x0 + q + 0.4, 0.5), color="ink", width=0.4)
        for i, (v, name) in enumerate(zip(rows, names)):
            c.label((x0 + 0.42, -i), name, pos="left", size="footnotesize", gap=0)
            for n in range(1, q + 1):
                z = complex(v[n % q])
                if abs(z) < 0.5:
                    c.point((x0 + n, -i), color="muted", r=1.0)
                    continue
                assert abs(abs(z) - 1) < 1e-12 and abs(cmath.phase(z ** 4)) < 1e-9
                c.circle((x0 + n, -i), R, color="light", width=0.5)
                c.arrow((x0 + n, -i), (x0 + n + R * z.real, -i + R * z.imag), color="accent", width=0.9)
