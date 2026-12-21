"""D4, Chapter 5, fig:lll-ksat. A formula of 4-SAT drawn as a bipartite graph of clauses and variables.

The formula has the 10 variables x_1, ..., x_10 and 6 clauses of 4 literals each. A clause is joined to its 4
variables, by a solid line for a literal x_j and by a dashed line for a literal not x_j. The method: the program
joins two clauses when they share a variable, as in thm:lll-ksat, and checks that each clause shares a variable with
at most d = 4 others, so that e * 2^(-4) * (d + 1) = 0.849... <= 1. It also counts the satisfying assignments among
all 2^10 = 1024 and checks that there are 664 of them, more than the 1024 * 0.8^6 = 268.4 that thm:lll-general
gives with x = 1/5.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure, style

CLAUSES = [
    [(1, False), (2, True), (3, False), (4, False)],
    [(3, True), (4, False), (5, True), (6, False)],
    [(5, False), (6, False), (7, True), (8, True)],
    [(7, False), (8, True), (9, False), (10, True)],
    [(1, True), (4, True), (7, False), (10, False)],
    [(2, False), (5, True), (8, False), (9, True)],
]
K, N = 4, 10
VARS = [{v for v, _ in c} for c in CLAUSES]
assert all(len(s) == K for s in VARS)
DEG = [sum(1 for j in range(len(CLAUSES)) if j != i and VARS[i] & VARS[j]) for i in range(len(CLAUSES))]
assert DEG == [3, 4, 4, 3, 4, 4] and max(DEG) == 4
assert math.e * 2 ** -K * (max(DEG) + 1) <= 1


def satisfied(x):
    return all(any(x[v - 1] != neg for v, neg in c) for c in CLAUSES)


SAT = sum(1 for x in product((False, True), repeat=N) if satisfied(x))
assert SAT == 664
assert 2 ** -K <= 0.2 * 0.8 ** 4 and 268 < 1024 * 0.8 ** 6 < 269

CX = [0.6 + 1.56 * i for i in range(len(CLAUSES))]

ALT = ("Six clause nodes C_1 to C_6 in a top row and ten variable nodes x_1 to x_10 in a bottom row. Each clause "
       "node has four lines down to its variables, solid for a plain variable and dashed for a negated one. The "
       "first four clauses use four consecutive variables, overlapping by two, and the last two clauses reach "
       "across the row.")


@figure("d4-lll-ksat", size=(FULL, 1.9), aspect="auto", alt=ALT)
def ksat(c):
    for i, cl in enumerate(CLAUSES):
        for v, neg in cl:
            c.segment((CX[i], 1), (v - 1, 0), color="muted", width=style.VECTOR, dash="dashed" if neg else "solid")
    for i in range(len(CLAUSES)):
        c.point((CX[i], 1), f"C_{{{i + 1}}}", pos="above", r=2.4, color="accent")
    for v in range(1, N + 1):
        c.point((v - 1, 0), f"x_{{{v}}}", pos="below", r=2.0)
