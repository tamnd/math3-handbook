"""G13, Chapter 9, fig:lbd-classes. The divisors aL + bM on uv = w^3 and the subgroup of the principal ones."""

from mhb.figlib import figure

N = 3
A, B = range(-3, 6), range(-2, 4)
BIG = range(-20, 21)
PRINCIPAL = {(N * x + y, y) for x in BIG for y in BIG}                       # x div u + y div w
same = lambda p, q: (p[0] - q[0], p[1] - q[1]) in PRINCIPAL
REPS = []
for p in [(a, b) for b in B for a in A if b == 0 and a >= 0] + [(a, b) for a in A for b in B]:
    if not any(same(p, q) for q in REPS):
        REPS.append(p)
assert REPS == [(0, 0), (1, 0), (2, 0)] and len(REPS) == N == abs(N * 1 - 0 * 1)   # the index is the determinant

ALT = ("A lattice with 9 columns and 6 rows. Every third point of a row is filled, one step further in the next row. A shaded "
       "parallelogram has the corners 0, 3L, 4L + M and L + M. The points L and 2L on its lower side are rings.")


@figure("g13-lbd-classes", size=(4.6, 2.9), alt=ALT)
def classes(c):
    c.region([(0, 0), (N, 0), (N + 1, 1), (1, 1)], color="accent", k=0.8)
    c.segment((A[0] - 0.4, 0), (A[-1] + 0.4, 0), color="light", width=0.6)
    c.segment((0, B[0] - 0.4), (0, B[-1] + 0.4), color="light", width=0.6)
    for a in A:
        for b in B:
            if (a, b) in PRINCIPAL:
                c.point((a, b), color="accent", r=3.2)
            elif (a, b) in REPS:
                c.point((a, b), color="ink", r=3.2, hollow=True)
            else:
                c.point((a, b), color="muted", r=1.4)
    c.label((0, 0), "0", pos="below right", gap=5, size="small")
    c.label((1, 0), "L", pos="below", gap=6, size="small")
    c.label((2, 0), "2L", pos="below", gap=6, size="small")
    c.label((3, 0), "3L", pos="below", gap=6, size="small")
    c.label((1, 1), "L + M", pos="above", gap=6, size="small")
    c.label((A[-1] + 0.4, 0), "a", pos="right", gap=4, size="small")
    c.label((0, B[-1] + 0.4), "b", pos="above", gap=4, size="small")
