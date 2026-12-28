"""A15, Chapter 10, fig:onan-twisted. A function in the base group of a twisted wreath product.

The program checks the two statements of the picture for K = S_4, L = S_3 and T = S_3 with L acting by conjugation: a function
with the twisted condition is determined by its values at the representatives, and L acts on the value at 1 by phi."""

from itertools import permutations

from mhb.figlib import figure


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    return tuple(sorted(range(len(g)), key=lambda i: g[i]))


K = list(permutations(range(4)))
L = [g for g in K if g[3] == 3]
REPS = [K[0]] + [next(g for g in K if g[3] == j) for j in (0, 1, 2)]
VALUES = dict(zip(REPS, (L[1], L[3], L[0], L[4])))  # any elements of T = S_3, here seen inside S_4


def phi(b, t):
    return mul(mul(b, t), inv(b))


F = {mul(r, b): phi(inv(b), VALUES[r]) for r in REPS for b in L}
assert len(F) == 24 and all(F[mul(a, b)] == phi(inv(b), F[a]) for a in K for b in L)
for b in L:
    assert F[mul(inv(b), K[0])] == phi(b, F[K[0]])  # (b f)(1) = phi(b)(f(1))

ALT = ("Four columns of four dots, with the names L, r_2L, r_3L and r_4L below. The lowest dot of each column is filled. The dots "
       "in the first column have the labels f(1) and phi(b) inverse of f(1), and the lowest dots of the other columns have the "
       "labels f(r_2), f(r_3) and f(r_4). An arrow with the label a goes over the columns from the second to the fourth one. A "
       "small loop with the label L starts and ends at the first column.")

X = [0, 3.0, 5.1, 7.2]


@figure("a15-onan-twisted", size=(4.55, 2.5), alt=ALT)
def twisted(c):
    for i, x in enumerate(X):
        c.rounded_rect(x - 0.32, -0.35, x + 0.32, 2.65, 0.3, color="muted", width=0.7)
        for j in range(4):
            c.point((x, 0.75 * j), r=2.6, hollow=j > 0, color="accent")
        c.label((x, -0.45), "L" if i == 0 else f"r_{i + 1}L", pos="below")
        c.label((x + 0.34, 0), "f(1)" if i == 0 else f"f(r_{i + 1})", pos="right", size="footnotesize")
    c.label((0.34, 1.5), r"\varphi(b)^{-1}(f(1))", pos="right", size="footnotesize")
    pts = [(X[1] + (X[3] - X[1]) * s / 30, 2.8 + 4 * 0.75 * (s / 30) * (1 - s / 30)) for s in range(31)]
    c.path(pts, width=0.9, arrow="->")
    c.label(pts[15], "a", pos="above")
    import math
    loop = [(0.38 * math.sin(math.radians(t)), 3.08 - 0.38 * math.cos(math.radians(t))) for t in range(35, 330, 5)]
    c.path(loop, width=0.9, arrow="->")
    c.label((0, 3.46), "L", pos="above")
