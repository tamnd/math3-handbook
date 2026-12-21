"""A9, front matter, fig:a9-root-systems. The root systems A_2, B_2 and G_2 in the plane, drawn at one scale.

The program builds each root system from its Cartan matrix, in the numbering of Bourbaki, where the entry (i, j) is
<alpha_i, alpha_j> = 2 (alpha_i, alpha_j) / (alpha_j, alpha_j). It starts from the simple roots and applies the
simple reflections s_i(beta) = beta - <beta, alpha_i> alpha_i until no new root appears. It checks the counts 6, 8
and 12 of the page "The algebras of this book", the positive roots in the basis of simple roots, and that the vectors
of the plane chosen for the simple roots give the Cartan matrix. It checks that the reflections keep the lengths, so
the short roots of each picture have length 1 and the long roots have length sqrt(2) in B_2 and sqrt(3) in G_2.
"""

import math

from mhb.figlib import FULL, figure

S3 = math.sqrt(3)
CARTAN = {"A_2": [[2, -1], [-1, 2]], "B_2": [[2, -2], [-1, 2]], "G_2": [[2, -1], [-3, 2]]}
# The simple roots as vectors of the plane: alpha_1 and alpha_2.
SIMPLE = {"A_2": [(1.0, 0.0), (-0.5, S3 / 2)], "B_2": [(1.0, -1.0), (0.0, 1.0)], "G_2": [(1.0, 0.0), (-1.5, S3 / 2)]}


def pairing(A, b, i):
    """<beta, alpha_i> for beta = b_1 alpha_1 + b_2 alpha_2: row j of the Cartan matrix gives <alpha_j, alpha_i>."""
    return sum(b[j] * A[j][i] for j in range(len(b)))


def roots(A):
    """All roots, in the basis of simple roots, from the closure of the simple roots under the simple reflections."""
    n = len(A)
    simple = [tuple(int(k == i) for k in range(n)) for i in range(n)]
    found, todo = set(simple), list(simple)
    while todo:
        b = todo.pop()
        for i in range(n):
            c = pairing(A, b, i)
            r = tuple(b[k] - (c if k == i else 0) for k in range(n))
            if r not in found:
                found.add(r)
                todo.append(r)
    return found


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


ROOTS = {t: roots(A) for t, A in CARTAN.items()}
assert {t: len(r) for t, r in ROOTS.items()} == {"A_2": 6, "B_2": 8, "G_2": 12}
POSITIVE = {t: sorted(r for r in rs if min(r) >= 0) for t, rs in ROOTS.items()}
assert POSITIVE == {"A_2": [(0, 1), (1, 0), (1, 1)], "B_2": [(0, 1), (1, 0), (1, 1), (1, 2)],
                    "G_2": [(0, 1), (1, 0), (1, 1), (2, 1), (3, 1), (3, 2)]}
assert all(set(rs) == {tuple(-x for x in r) for r in rs} for rs in ROOTS.values())   # -beta is a root with beta
for t, A in CARTAN.items():
    a = SIMPLE[t]
    for i in range(2):
        for j in range(2):
            assert abs(2 * dot(a[i], a[j]) / dot(a[j], a[j]) - A[i][j]) < 1e-12


def vector(t, b):
    a = SIMPLE[t]
    return (b[0] * a[0][0] + b[1] * a[1][0], b[0] * a[0][1] + b[1] * a[1][1])


LENGTHS = {t: sorted({round(dot(vector(t, r), vector(t, r)), 9) for r in rs}) for t, rs in ROOTS.items()}
assert LENGTHS == {"A_2": [1.0], "B_2": [1.0, 2.0], "G_2": [1.0, 3.0]}

ALT = ("Three panels, (a), (b) and (c), each with arrows from the origin to the roots of a root system of rank 2, "
       "at one scale. Panel (a), A_2: six arrows of the same length to the corners of a regular hexagon. Panel (b), "
       "B_2: eight arrows, four short ones along the axes and four long ones along the diagonals. Panel (c), G_2: "
       "twelve arrows, six short and six long, at angles of 30 degrees. In each panel the simple roots alpha_1 and "
       "alpha_2 are drawn in the accent color and labeled, the other positive roots in ink, and the negative roots in "
       "gray.")


@figure("a9-front-root-systems", size=(FULL, 1.9), panels=3, alt=ALT)
def root_systems(*panels):
    for c, t in zip(panels, CARTAN):
        c.point((0, 0), r=1.2)
        for r in sorted(ROOTS[t]):
            v = vector(t, r)
            if r in ((1, 0), (0, 1)):
                continue
            c.arrow((0, 0), v, color="ink" if min(r) >= 0 else "muted", width=0.6)
        for i, r in enumerate(((1, 0), (0, 1))):
            v = vector(t, r)
            c.arrow((0, 0), v, color="accent", width=1.0)
            angle = math.degrees(math.atan2(v[1], v[0]))
            c.label(v, rf"\alpha_{i + 1}", pos=angle, color="accent", size="footnotesize")
