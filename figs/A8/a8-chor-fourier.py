"""A8, Chapter 3, fig:chor-fourier. A function on S_3 and its Fourier coefficients.

f is 1 on 1 and on r, and 0 elsewhere. With the integer matrices of the plane from Chapter 1 the program computes
hat f(rho) = sum_g f(g) rho(g) for rho = 1, sgn and the plane, and checks hat f(1) = 2, hat f(sgn) = 2 and
hat f(plane) = I + r = [[1, -1], [1, 0]]. It then checks the inversion formula
f(g) = (1/6) sum_rho d_rho tr(rho(g^-1) hat f(rho)) at all six elements, and the Plancherel value 2.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

I2 = ((1, 0), (0, 1))
MAT = {"1": I2, "r": ((0, -1), (1, -1)), "r^2": ((-1, 1), (-1, 0)), "s_1": ((1, -1), (0, -1)),
       "s_2": ((-1, 0), (-1, 1)), "s_3": ((0, 1), (1, 0))}
SGN = {"1": 1, "r": 1, "r^2": 1, "s_1": -1, "s_2": -1, "s_3": -1}
F = {"1": 1, "r": 1, "r^2": 0, "s_1": 0, "s_2": 0, "s_3": 0}


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def inv(name):
    return next(h for h in MAT if mm(MAT[name], MAT[h]) == I2)


def tr(a):
    return a[0][0] + a[1][1]


assert all(any(mm(MAT[a], MAT[b]) == MAT[c] for c in MAT) for a in MAT for b in MAT)
F_TRIV = sum(F.values())
F_SGN = sum(F[g] * SGN[g] for g in MAT)
F_PLANE = tuple(tuple(sum(F[g] * MAT[g][i][j] for g in MAT) for j in range(2)) for i in range(2))
assert (F_TRIV, F_SGN) == (2, 2)
assert F_PLANE == ((1, -1), (1, 0))
for g in MAT:
    val = Fraction(F_TRIV * 1 + F_SGN * SGN[inv(g)] + 2 * tr(mm(MAT[inv(g)], F_PLANE)), 6)
    assert val == F[g], g
FSTAR = {g: F[inv(g)] for g in MAT}
FSTAR_PLANE = tuple(tuple(sum(FSTAR[g] * MAT[g][i][j] for g in MAT) for j in range(2)) for i in range(2))
assert FSTAR_PLANE == tuple(tuple(I2[i][j] + MAT["r^2"][i][j] for j in range(2)) for i in range(2))
planch = Fraction(F_TRIV * F_TRIV + F_SGN * F_SGN + 2 * tr(mm(F_PLANE, FSTAR_PLANE)), 6)
assert planch == 2 == sum(F[g] ** 2 for g in MAT)

ALT = ("Left: the six elements of S 3 as dots in two rows, 1, r, r squared above and s 1, s 2, s 3 below, with "
       "the dots for 1 and r filled and the others hollow. An arrow labeled hat leads right to three coefficients: "
       "hat f of 1 equals 2, hat f of sgn equals 2, and hat f of chi equals the matrix with rows 1, minus 1 and 1, "
       "0. Below them stand the weights d equal to 1, 1 and 2.")

ORDER = [["1", "r", "r^2"], ["s_1", "s_2", "s_3"]]


@figure("a8-chor-fourier", size=(FULL, 1.8), alt=ALT)
def fourier(c):
    for row, names in enumerate(ORDER):
        for k, g in enumerate(names):
            p = (0.9 * k, 0.9 - 0.9 * row)
            c.point(p, label=g, pos="above", color="accent", hollow=F[g] == 0, r=2.4, size="footnotesize")
    c.label((0.9, -0.6), "f", pos="center", size="footnotesize")
    c.arrow((2.4, 0.45), (3.4, 0.45), color="ink", width=0.7)
    xs = [4.2, 5.8, 7.6]
    c.label((xs[0], 0.45), rf"\hat f(1) = {F_TRIV}", pos="center", size="footnotesize")
    c.label((xs[1], 0.45), rf"\hat f(\operatorname{{sgn}}) = {F_SGN}", pos="center", size="footnotesize")
    m = F_PLANE
    c.label((xs[2], 0.45), r"\hat f(\chi) = \begin{pmatrix} " + f"{m[0][0]} & {m[0][1]}" + r" \\ "
            + f"{m[1][0]} & {m[1][1]}" + r" \end{pmatrix}", pos="center", size="footnotesize", box=(2.0, 0.8))
    for x, d in zip(xs, (1, 1, 2)):
        c.label((x, -0.6), rf"d = {d}", pos="center", size="scriptsize", color="muted")
