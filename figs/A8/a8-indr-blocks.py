"""A8, Chapter 5, fig:indr-blocks. The six matrices of Ind from C_3 to S_3 of the character lambda with lambda(r) = w.

The program builds S_3 as permutations of {1, 2, 3}, with r = (1 2 3), s = (1 2), H = <r> and the coset representatives
g_1 = 1, g_2 = s. The entry of rho(g) in row j and column i is lambda(g_j^-1 g g_i) when this element lies in H and 0
otherwise. It stores the entries as powers of w, checks that rho is a homomorphism, and checks the traces 2, -1, -1, 0,
0, 0 against the character 2, 0, -1 of the plane.
"""

import cmath
import itertools

from mhb.figlib import FULL, figure

W = cmath.exp(2j * cmath.pi / 3)


def mul(a, b):
    return tuple(a[b[i] - 1] for i in range(3))


def inv(a):
    out = [0, 0, 0]
    for i in range(3):
        out[a[i] - 1] = i + 1
    return tuple(out)


E, R, S = (1, 2, 3), (2, 3, 1), (2, 1, 3)
R2 = mul(R, R)
H = {E: 0, R: 1, R2: 2}            # lambda(r^k) = w^k
REPS = [E, S]
assert mul(mul(inv(S), R), S) == R2


def rho(g):
    # entry None for 0, else the exponent k of w^k
    return [[H.get(mul(mul(inv(REPS[j]), g), REPS[i])) for i in range(2)] for j in range(2)]


def num(m):
    return [[0 if e is None else W ** e for e in row] for row in m]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


for g, h in itertools.product(list(H) + [S, mul(S, R), mul(S, R2)], repeat=2):
    lhs, rhs = num(rho(mul(g, h))), matmul(num(rho(g)), num(rho(h)))
    assert all(abs(lhs[i][j] - rhs[i][j]) < 1e-9 for i in range(2) for j in range(2))
ELEMS = [("1", E), ("r", R), ("r^2", R2), ("s", S), ("sr", mul(S, R)), ("sr^2", mul(S, R2))]
TRACES = [sum(num(rho(g))[i][i] for i in range(2)) for _, g in ELEMS]
assert [round(t.real) for t in TRACES] == [2, -1, -1, 0, 0, 0] and all(abs(t.imag) < 1e-9 for t in TRACES)
TEX = {None: "0", 0: "1", 1: r"\omega", 2: r"\omega^2"}

ALT = ("Six 2 by 2 matrices in a row, labeled 1, r, r squared, s, s r and s r squared. The first three are diagonal: "
       "the identity, diag(omega, omega squared) and diag(omega squared, omega), with the diagonal cells tinted. The "
       "last three have zeros on the diagonal: (0, 1; 1, 0), (0, omega squared; omega, 0) and (0, omega; omega "
       "squared, 0). Below them are the traces 2, minus 1, minus 1, 0, 0, 0.")


@figure("a8-indr-blocks", size=(FULL, 1.6), alt=ALT)
def blocks(c):
    s = 0.55
    for k, (name, g) in enumerate(ELEMS):
        x0 = 1.6 * k
        m = rho(g)
        for j in range(2):
            for i in range(2):
                x, y = x0 + i * s, (1 - j) * s
                diag = i == j and m[j][i] is not None
                c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)],
                          fill="accent!18" if diag else None, color="muted", width=0.4)
                c.label((x + s / 2, y + s / 2), TEX[m[j][i]], pos="center", size="footnotesize")
        c.label((x0 + s, 2 * s + 0.25), rf"\rho({name})", pos="center", size="footnotesize")
        c.label((x0 + s, -0.3), rf"\operatorname{{tr}} = {round(TRACES[k].real)}", pos="center", size="scriptsize")
