"""G4, Chapter 8, fig:dfm-maxwell.

Two panels. (a) The components F_{mu nu} of the electromagnetic 2-form
F = B_x dy^dz + B_y dz^dx + B_z dx^dy + (E_x dx + E_y dy + E_z dz)^dt on R^4 with the coordinates (t, x, y, z), as an
antisymmetric 4 x 4 table: the row and the column of t hold the electric field E, and the block of x, y, z holds the
magnetic field B. (b) The four components of the 3-form dF: the coefficient of dx^dy^dz is div B, and the
coefficients of dy^dz^dt, dz^dx^dt and dx^dy^dt are the components of curl E + d_t B. So dF = 0 is the pair of
Maxwell's equations without sources.

The program builds F_{mu nu} from the form by evaluating it on pairs of basis vectors, checks that the table is
antisymmetric with the entries shown, and checks the four components of dF, from
(dF)_{lmn} = d_l F_{mn} + d_m F_{nl} + d_n F_{lm} by central differences, against div B and curl E + d_t B for a
sample field.
"""

import numpy as np

from mhb.figlib import FULL, figure

T, X, Y, Z = range(4)


def form_matrix(E, B):
    """F(e_mu, e_nu) for the form F above, with dx^i ^ dx^j (u, v) = u_i v_j - u_j v_i."""
    def w(i, j, u, v):
        return u[i] * v[j] - u[j] * v[i]

    M = np.zeros((4, 4))
    for m in range(4):
        for n in range(4):
            u, v = np.eye(4)[m], np.eye(4)[n]
            M[m, n] = (B[0] * w(Y, Z, u, v) + B[1] * w(Z, X, u, v) + B[2] * w(X, Y, u, v)
                       + E[0] * w(X, T, u, v) + E[1] * w(Y, T, u, v) + E[2] * w(Z, T, u, v))
    return M


E0, B0 = np.array([1.0, 2.0, 3.0]), np.array([5.0, 7.0, 11.0])
M = form_matrix(E0, B0)
EXPECT = np.array([[0, -1, -2, -3], [1, 0, 11, -7], [2, -11, 0, 5], [3, 7, -5, 0]])
assert np.allclose(M, -M.T) and np.allclose(M, EXPECT)


def fields(p):
    t, x, y, z = p
    E = np.array([x * y + t * z, np.sin(t) * z + x * x, y * z * t])
    B = np.array([t * t * y + z, x * z - t, np.cos(x) + y * t])
    return E, B


def Fm(p):
    return form_matrix(*fields(p))


H = 1e-5


def dFm(p, i):
    e = np.eye(4)[i]
    return (Fm(p + H * e) - Fm(p - H * e)) / (2 * H)


def dF(p, l, m, n):
    return dFm(p, l)[m, n] + dFm(p, m)[n, l] + dFm(p, n)[l, m]


def dfield(p, i):
    e = np.eye(4)[i]
    a, b = fields(p + H * e), fields(p - H * e)
    return (a[0] - b[0]) / (2 * H), (a[1] - b[1]) / (2 * H)


for p in [np.array([0.3, -0.7, 1.1, 0.5]), np.array([1.2, 0.4, -0.3, 2.0])]:
    dE = [dfield(p, i)[0] for i in range(4)]
    dB = [dfield(p, i)[1] for i in range(4)]
    divB = dB[X][0] + dB[Y][1] + dB[Z][2]
    curlE = np.array([dE[Y][2] - dE[Z][1], dE[Z][0] - dE[X][2], dE[X][1] - dE[Y][0]])
    assert abs(dF(p, X, Y, Z) - divB) < 1e-6
    for k, (a, b) in enumerate([(Y, Z), (Z, X), (X, Y)]):
        assert abs(dF(p, a, b, T) - (curlE[k] + dB[T][k])) < 1e-6
ALT = ("Two panels. On the left, a four by four table with the rows and the columns marked t, x, y and z. Zeros "
       "lie on the diagonal, the components of E fill the first row and the first column, and the components of B "
       "fill the lower right three by three block. On the right, four lines that give the components of dF: the "
       "divergence of B, and the three components of the curl of E plus the time derivative of B.")


@figure("g4-dfm-maxwell", size=(FULL, 1.75), panels=2, ratios=(1, 1.25), share=False, alt=ALT)
def maxwell(a, b):
    a.view(-0.9, 4.0, -4.0, 0.75)
    names = ["t", "x", "y", "z"]
    entries = [["0", "-E_x", "-E_y", "-E_z"], ["E_x", "0", "B_z", "-B_y"], ["E_y", "-B_z", "0", "B_x"],
               ["E_z", "B_y", "-B_x", "0"]]
    for k, s in enumerate(names):
        a.label((k + 0.5, 0.35), s, pos="center", size="footnotesize", color="muted")
        a.label((-0.45, -k - 0.5), s, pos="center", size="footnotesize", color="muted")
    for k in range(5):
        a.segment((k, 0), (k, -4), color="light", width=0.4)
        a.segment((0, -k), (4, -k), color="light", width=0.4)
    for m in range(4):
        for n in range(4):
            s = entries[m][n]
            col = "muted" if m == n else ("series1" if T in (m, n) else "series2")
            a.label((n + 0.5, -m - 0.5), s, pos="center", size="footnotesize", color=col)
    b.view(0, 6.2, -4.0, 0.75)
    lines = [(r"dx \wedge dy \wedge dz", r"\operatorname{div} B", "ink"),
             (r"dy \wedge dz \wedge dt", r"(\operatorname{curl} E + \partial_t B)_x", "ink"),
             (r"dz \wedge dx \wedge dt", r"(\operatorname{curl} E + \partial_t B)_y", "ink"),
             (r"dx \wedge dy \wedge dt", r"(\operatorname{curl} E + \partial_t B)_z", "ink")]
    b.label((0.1, 0.35), r"\text{in } dF", pos="right", size="footnotesize", color="muted")
    b.label((2.75, 0.35), r"\text{coefficient}", pos="right", size="footnotesize", color="muted")
    for k, (form, coef, col) in enumerate(lines):
        y = -k - 0.5
        b.label((0.1, y), form, pos="right", size="footnotesize")
        b.label((2.75, y), coef, pos="right", size="footnotesize", color=col)
    b.segment((0.1, -1.0), (6.1, -1.0), color="light", width=0.4)
