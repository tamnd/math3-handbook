"""A8, Chapter 2, fig:msk-eigen. The eigenvalues of the permutation matrices of S_4 on C^4, one panel for each class.

The program builds the 24 permutation matrices, groups them by cycle type, and checks that all matrices of one type
have the same eigenvalues: 1, 1, 1, 1 for the identity; 1, 1, 1, -1 for a transposition; 1, 1, -1, -1 for a double
transposition; 1, 1, w, w^2 for a 3-cycle with w = e^{2 pi i/3}; and 1, i, -1, -i for a 4-cycle. Each eigenvalue is
a root of unity whose order divides the order of the element, and each matrix is diagonalizable.
"""

import cmath
import math
from itertools import permutations

import numpy as np

from mhb.figlib import FULL, figure


def cycle_type(p):
    seen, out = set(), []
    for i in range(4):
        if i not in seen:
            n, j = 0, i
            while j not in seen:
                seen.add(j)
                j, n = p[j], n + 1
            out.append(n)
    return tuple(sorted(out, reverse=True))


def order(p):
    return math.lcm(*cycle_type(p))


W = cmath.exp(2j * math.pi / 3)
WANT = {(1, 1, 1, 1): [1, 1, 1, 1], (2, 1, 1): [1, 1, 1, -1], (2, 2): [1, 1, -1, -1], (3, 1): [1, 1, W, W * W],
        (4,): [1, 1j, -1, -1j]}


def same(a, b):
    a, b = list(a), list(b)
    for x in a:
        k = min(range(len(b)), key=lambda i: abs(b[i] - x))
        if abs(b[k] - x) > 1e-9:
            return False
        b.pop(k)
    return not b


for p in permutations(range(4)):
    M = np.zeros((4, 4))
    for i in range(4):
        M[p[i], i] = 1
    ev, vecs = np.linalg.eig(M)
    assert same(ev, WANT[cycle_type(p)])
    assert all(abs(z ** order(p) - 1) < 1e-9 for z in ev)
    assert abs(np.linalg.det(vecs)) > 1e-6
COUNTS = {t: sum(1 for p in permutations(range(4)) if cycle_type(p) == t) for t in WANT}
assert [COUNTS[t] for t in WANT] == [1, 6, 3, 8, 6]

ALT = ("Five unit circles in a row, one for each class of S 4: the identity, a transposition, a double transposition, "
       "a 3-cycle and a 4-cycle. Dots mark the eigenvalues of the permutation matrix on C 4, with a small number for "
       "a repeated eigenvalue: four times 1; three times 1 and -1; twice 1 and twice -1; twice 1 with omega and omega "
       "squared; and 1, i, -1, -i.")

TITLES = ["1", "(1\\ 2)", "(1\\ 2)(3\\ 4)", "(1\\ 2\\ 3)", "(1\\ 2\\ 3\\ 4)"]


@figure("a8-msk-eigen", size=(FULL, 1.3), alt=ALT)
def eigen(c):
    for k, t in enumerate(WANT):
        cx = 2.75 * k
        c.segment((cx - 1.2, 0), (cx + 1.2, 0), color="light", width=0.5)
        c.segment((cx, -1.2), (cx, 1.2), color="light", width=0.5)
        c.circle((cx, 0), 1.0, color="muted", width=0.6)
        c.label((cx, 1.55), TITLES[k], pos="center", size="footnotesize")
        vals = WANT[t]
        for z in set(complex(v) for v in vals):
            m = sum(1 for v in vals if abs(complex(v) - z) < 1e-9)
            p = (cx + z.real, z.imag)
            c.point(p, None, color="series1", r=2.2)
            if m > 1:
                ang = math.degrees(math.atan2(z.imag, z.real))
                c.label(p, str(m), pos=ang, color="series1", size="scriptsize")
