"""N20, Chapter 7, fig:isop-eigenvalue. The first eigenvalue of -Laplace on regular polygons of area 1 with zero boundary values.

The function sum_j a_j J_{kj}(s r) cos(kj t) satisfies -Laplace u = s^2 u and has the symmetry of the polygon with k sides. The program
looks for the least s for which such a sum with 9 terms is nearly 0 at 60 points of half a side, measured against its size inside
(the method of particular solutions). It checks the triangle and the square against 4 pi^2 / sqrt(3) and 2 pi^2, and all values
against the finite differences of the Go package, which are in the table of the chapter.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def bessel(m, x):
    """J_m(x) by the power series; x is at most 12 here."""
    term = np.exp(m * np.log(x / 2) - math.lgamma(m + 1))
    out = term.copy()
    for i in range(1, 40):
        term = -term * (x / 2) ** 2 / (i * (i + m))
        out += term
    return out


def defect(k, s, terms=9):
    rho = 1 / math.sqrt(k * math.tan(math.pi / k))
    t = math.pi / k * (np.arange(60) + 0.5) / 60
    r = rho / np.cos(t)
    q = np.random.default_rng(1).random((2, 60))
    t2 = math.pi / k * q[0]
    r2 = rho / np.cos(t2) * np.sqrt(q[1])

    def matrix(r, t):
        big = rho / math.cos(math.pi / k)
        return np.stack([bessel(k * j, s * r) * np.cos(k * j * t) / max(abs(bessel(k * j, np.array([s * big]))[0]), 1e-30)
                         for j in range(terms)], axis=1)

    both = np.vstack([matrix(r, t), matrix(r2, t2)])
    basis = np.linalg.svd(both, full_matrices=False)
    keep = basis[1] > 1e-13 * basis[1][0]
    return np.linalg.svd(basis[0][:60, keep], compute_uv=False)[-1]


def first(k):
    s = np.sqrt(np.linspace(18, 23.2, 27))
    i = int(np.argmin([defect(k, x) for x in s]))
    a, b, g = s[max(i - 1, 0)], s[min(i + 1, len(s) - 1)], (math.sqrt(5) - 1) / 2
    u, v = b - g * (b - a), a + g * (b - a)
    du, dv = defect(k, u), defect(k, v)
    for _ in range(20):
        if du < dv:
            b, v, dv, u = v, u, du, v - g * (v - a)
            du = defect(k, u)
        else:
            a, u, du, v = u, v, dv, u + g * (b - u)
            dv = defect(k, v)
    return ((a + b) / 2) ** 2


KS = range(3, 13)
VAL = [first(k) for k in KS]
DISC = math.pi * 2.404825557695773 ** 2
print("eigenvalues", [round(v, 4) for v in VAL], round(DISC, 4))
assert abs(VAL[0] - 4 * math.pi ** 2 / math.sqrt(3)) < 2e-3 and abs(VAL[1] - 2 * math.pi ** 2) < 2e-3
assert all(v > DISC for v in VAL)
for k, v in {3: 22.79, 4: 19.74, 5: 18.92, 6: 18.59, 8: 18.34, 12: 18.22}.items():
    assert abs(VAL[k - 3] - v) < 0.008
ALT = ("Ten points show the first eigenvalue against the number of sides from 3 to 12. The first point is at 22.79 and the second at "
       "19.74. The next points are lower, and they come close to a dashed line at 18.17, the value of the disc.")


@figure("n20-isop-eigenvalue", size=(FULL * 0.75, 2.1), alt=ALT)
def draw(a):
    a.aspect = "auto"
    a.axes(2.5, 12.5, 17.5, 23.5, xlabel="k", ylabel=r"\lambda_1", xticks=list(KS), yticks=(18, 19, 20, 21, 22, 23), origin=(2.5, 17.5),
           over=0.2)
    a.segment((2.5, DISC), (12.5, DISC), color="ink", width=0.8, dash="dashed")
    for k, v in zip(KS, VAL):
        a.point((k, v), color="accent", r=2.4)
    a.label((3, VAL[0]), f"{VAL[0]:.2f}", pos="right", gap=6)
    a.label((4, VAL[1]), f"{VAL[1]:.2f}", pos="above right", gap=3)
    a.label((11.5, DISC), "18.17", pos="below", gap=4)
