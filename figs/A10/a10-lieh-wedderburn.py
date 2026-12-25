"""A10, Chapter 7, fig:lieh-wedderburn. The lift of A/J through the powers of the radical.

The program checks for the upper triangular 4 x 4 matrices that J^n has the matrix units E_ij with j - i >= n, that
J^n J^n lies in J^(n+1), and that J^4 = 0.
"""

from mhb.figlib import FULL, figure

N = 4
UNITS = {(i, j) for i in range(N) for j in range(i, N)}


def times(S, T):
    return {(i, l) for i, j in S for k, l in T if j == k}


J = {(i, j) for i, j in UNITS if j > i}
POWER = {1: J}
for n in range(2, N + 1):
    POWER[n] = times(POWER[n - 1], J)
for n in range(1, N + 1):
    assert POWER[n] == {(i, j) for i, j in UNITS if j - i >= n}
    assert n == N or times(POWER[n], POWER[n]) <= POWER[n + 1]
assert POWER[N] == set()

ALT = ("A row of the algebras A/J, A/J squared, A/J cubed and so on up to A, with arrows to the left. The arrows have "
       "the kernels J/J squared and J squared/J cubed. Below stands A/J again. An equality sign goes up to A/J, and "
       "dashed colored arrows with the names sigma 2, sigma 3 and sigma go up to the other algebras.")
X = (0.0, 2.7, 5.4, 7.7, 9.6)
Y = 2.0


@figure("a10-lieh-wedderburn", size=(FULL, 2.2), alt=ALT)
def lift(c):
    names = ("A/J", "A/J^2", "A/J^3", r"\cdots", "A")
    half = (0.42, 0.48, 0.48, 0.3, 0.2)
    for x, t in zip(X, names):
        c.label((x, Y), t, pos="center")
    for i in range(4):
        p, q = (X[i + 1] - half[i + 1] - 0.05, Y), (X[i] + half[i] + 0.05, Y)
        c.arrow(p, q, width=0.8)
        if i < 2:
            c.label(((p[0] + q[0]) / 2, Y), ("J/J^2", "J^2/J^3")[i], pos="above", size="small", color="muted")
    c.label((0, 0), "A/J", pos="center")
    for dx in (-0.05, 0.05):
        c.segment((dx, 0.35), (dx, Y - 0.35), width=0.8)
    for i, t in ((1, r"\sigma_2"), (2, r"\sigma_3"), (4, r"\sigma")):
        p = (0.5, 0.0 + (0.3, 0.17, 0, 0.02)[i - 1])
        q = (X[i] - half[i] * 0.9, Y - 0.33)
        c.arrow(p, q, color="accent", dash="dashed", width=1.0)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), t, pos="center", color="accent", halo=True)
