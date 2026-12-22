"""A10, Chapter 3, fig:resl-homotopy. Two lifts of the identity of k over R = k[x], and the homotopy s_0 between them.

P is R -> R with d(r) = xr, and Q is R^2 -> R^2 with d(u, v) = (xu + v, -v). The program checks with integer
polynomials that both phi and phi' commute with d, and that phi - phi' = ds + sd in the two degrees.
"""

from mhb.figlib import FULL, figure


def trim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return tuple(p)


def add(p, q, s=1):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + s * (q[i] if i < len(q) else 0) for i in range(n)])


def mul(p, q):
    r = [0] * (len(p) + len(q))
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


ZERO, ONE, MINUS, x = (), (1,), (-1,), (0, 1)


def times(A, B):
    """The product of two matrices of polynomials."""
    out = []
    for row in A:
        line = []
        for j in range(len(B[0])):
            s = ZERO
            for a, b in zip(row, [r[j] for r in B]):
                s = add(s, mul(a, b))
            line.append(s)
        out.append(line)
    return out


def minus(A, B):
    return [[add(a, b, -1) for a, b in zip(r, s)] for r, s in zip(A, B)]


dP, dQ = [[x]], [[x, ONE], [ZERO, MINUS]]
phi0, phi1 = [[ONE], [ZERO]], [[ONE], [ZERO]]
psi0, psi1 = [[ZERO], [ONE]], [[ONE], [mul(MINUS, x)]]
s0 = [[ZERO], [ONE]]
assert times(dQ, phi1) == times(phi0, dP) and times(dQ, psi1) == times(psi0, dP)
assert minus(phi0, psi0) == times(dQ, s0) and minus(phi1, psi1) == times(s0, dP)

ALT = ("The upper row is R to R to k, with the map x. The lower row is R squared to R squared to k, with a two by two "
       "matrix. Two vertical arrows, phi and phi prime, go down in each of the first two columns. A colored dashed "
       "arrow s 0 goes from the second R of the upper row down to the left, to the first R squared of the lower row.")

X = [0.0, 3.0, 4.9]
YP, YQ = 1.7, 0.0
E = 0.13


@figure("a10-resl-homotopy", size=(FULL, 2.4), alt=ALT)
def homotopy(c):
    for xx, p, q in zip(X, ("R", "R", "k"), ("R^2", "R^2", "k")):
        c.label((xx, YP), p, pos="center")
        c.label((xx, YQ), q, pos="center")
    c.label((X[0], YP + 0.36), "P_1", pos="center", color="muted", size="footnotesize")
    c.label((X[1], YP + 0.36), "P_0", pos="center", color="muted", size="footnotesize")
    c.label((X[0], YQ - 0.36), "Q_1", pos="center", color="muted", size="footnotesize")
    c.label((X[1], YQ - 0.36), "Q_0", pos="center", color="muted", size="footnotesize")
    c.arrow((X[0] + 0.3, YP), (X[1] - 0.3, YP), width=0.7, label="x", pos="above", at=0.5)
    c.arrow((X[0] + 0.35, YQ), (X[1] - 0.35, YQ), width=0.7, pos="below", at=0.5,
            label=r"\left(\begin{smallmatrix} x & 1 \\ 0 & -1 \end{smallmatrix}\right)")
    c.arrow((X[1] + 0.3, YP), (X[2] - 0.25, YP), color="muted", width=0.6, label=r"\varepsilon", pos="above", at=0.5)
    c.arrow((X[1] + 0.35, YQ), (X[2] - 0.25, YQ), color="muted", width=0.6, label=r"\eta", pos="below", at=0.5)
    c.arrow((X[2], YP - 0.25), (X[2], YQ + 0.25), color="muted", width=0.6, label="1", pos="right", at=0.5)
    for k in (0, 1):
        c.arrow((X[k] - E, YP - 0.25), (X[k] - E, YQ + 0.25), width=0.7, label=rf"\varphi_{1 - k}", pos="left",
                at=0.35 if k == 0 else 0.72)
        c.arrow((X[k] + E, YP - 0.25), (X[k] + E, YQ + 0.25), width=0.7, label=rf"\varphi'_{1 - k}", pos="right",
                at=0.35)
    c.arrow((X[1] - 0.3, YP - 0.18), (X[0] + 0.32, YQ + 0.2), color="accent", width=1.0, dash="dashed", label="s_0",
            pos="above left", at=0.5)
