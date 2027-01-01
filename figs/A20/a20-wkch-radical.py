"""A20, Chapter 7, fig:wkch-radical. The radical of the big algebra for the matrix (2, -3; -3, 2) at the degrees
(a, b) with a, b <= 7. At (a, b) the free Lie algebra on f_1, f_2 has the dimension given by Witt's formula, and the
Kac-Moody algebra has the root multiplicity m(a, b) of Section 7.5, so the radical has the dimension of their
difference. Checked: the radical is zero at all degrees of height <= 4 except (4, 1) and (1, 4), where the free part
is one Serre element; these two degrees and the simple roots lie on the curve a^2 + b^2 - 3ab = a + b, the curve
where the squared length equals 2(rho | beta); and every other degree with a nonzero radical has such a degree
directly below it."""
import os
import sys
from math import comb, factorial, sqrt

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

N = 7
# m(a, a + k) for the matrix (2, -3; -3, 2), the table of Section 7.5 (checked there by two programs).
TABLE = {1: [1, 1, 1, 0], 2: [1, 2, 1, 1], 3: [3, 4, 4, 3, 2, 1], 4: [6, 9, 9, 9, 6, 4, 1],
         5: [16, 23, 27, 27, 23], 6: [39, 60, 73], 7: [107]}


def mult(a, b):
    if (a, b) in ((1, 0), (0, 1)):
        return 1
    if a > b:
        a, b = b, a
    if a == 0:
        return 0
    row = TABLE[a]
    return row[b - a] if b - a < len(row) else 0


def mobius(d):
    r, p, x = 1, 2, d
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return 0
            r = -r
        p += 1
    return -r if x > 1 else r


def witt(a, b):
    n = a + b
    g = 0
    for d in range(1, n + 1):
        if a % d == 0 and b % d == 0:
            g += mobius(d) * factorial(n // d) // (factorial(a // d) * factorial(b // d))
    assert g % n == 0
    return g // n


assert witt(1, 4) == 1 and witt(2, 2) == 1 and witt(2, 3) == 2 and witt(3, 3) == 3
assert comb(7, 2) // 7 == witt(2, 5) == 3
RAD = {}
FREE = {}
for a in range(N + 1):
    for b in range(N + 1):
        if a + b == 0:
            continue
        w = witt(a, b)
        m = mult(a, b)
        assert m <= w, (a, b, m, w)
        if w:
            FREE[a, b] = w
        if w > m:
            RAD[a, b] = w - m
assert sorted(k for k in RAD if sum(k) <= 5) == [(1, 4), (4, 1)]
assert RAD[1, 4] == RAD[4, 1] == 1


def on_curve(a, b):
    return a * a + b * b - 3 * a * b == a + b


assert on_curve(1, 4) and on_curve(4, 1) and on_curve(1, 0) and on_curve(0, 1)
# A degree of the radical with no radical degree directly below it: only the two Serre degrees.
lowest = [k for k in RAD if (k[0] - 1, k[1]) not in RAD and (k[0], k[1] - 1) not in RAD]
assert sorted(lowest) == [(1, 4), (4, 1)], lowest


def lower(a):
    return ((3 * a + 1) - sqrt(5 * a * a + 10 * a + 1)) / 2


CURVE = [(1 + 6 * t / 200, lower(1 + 6 * t / 200)) for t in range(201)]
for x, y in CURVE:
    assert abs(x * x + y * y - 3 * x * y - x - y) < 1e-9

ALT = ("A grid of degrees (a, b) with a and b from 0 to 7. Open dots mark degrees where the free Lie algebra is not "
       "zero and the radical is zero. Filled dots mark degrees where the radical is not zero. The two lowest filled "
       "dots are (4, 1) and (1, 4), the degrees of the Serre elements. A curve through (1, 0), (4, 1) and its mirror "
       "through (0, 1), (1, 4) is the set where the squared length equals 2(rho | beta).")


@figure("a20-wkch-radical", size=(FULL, 3.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-0.8, N + 0.9, -0.8, N + 0.9)
    c.grid(0, N, 0, N, step=1.0)
    c.curve([p for p in CURVE if p[1] <= N + 0.3])
    c.curve([(y, x) for x, y in CURVE if y <= N + 0.3])
    for (a, b) in sorted(FREE):
        if (a, b) in RAD:
            c.point((a, b), r=1.6)
        else:
            c.point((a, b), hollow=True, r=1.6)
    c.label((4, 1), "(4,1)", pos="below right", size="scriptsize", gap=3.5)
    c.label((1, 4), "(1,4)", pos="above left", size="scriptsize", gap=3.5)
    c.label((N + 0.5, -0.5), "a", pos="center", size="scriptsize", color="muted")
    c.label((-0.5, N + 0.5), "b", pos="center", size="scriptsize", color="muted")
