"""A1, Chapter 8, fig:fibonacci-growth. The Fibonacci vectors and the ratios of neighbours.

(a) u_k = (F_{k+1}, F_k) for k = 0, ..., 7, that is (1, 0), (1, 1), (2, 1), ..., (21, 13), with the eigenline
y = x / phi of F = [[1, 1], [1, 0]] for phi = (1 + sqrt 5)/2 in the accent. (b) The ratios F_{k+1}/F_k for
k = 1, ..., 12 with the dashed line at phi. The method: the program computes u_{k+1} = F u_k and asserts that the
points lie on alternate sides of the eigenline and that the distance of the ratios to phi shrinks by a factor near
|psi/phi| = 0.382.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

F = np.array([[1, 1], [1, 0]])
U = [np.array([1, 0])]
for _ in range(13):
    U.append(F @ U[-1])
assert [tuple(int(t) for t in u) for u in U[:8]] == [(1, 0), (1, 1), (2, 1), (3, 2), (5, 3), (8, 5), (13, 8), (21, 13)]
PHI = (1 + math.sqrt(5)) / 2
PSI = (1 - math.sqrt(5)) / 2
assert np.allclose(F @ (PHI, 1), PHI * np.array([PHI, 1]))
SIDE = [np.sign(u[1] - u[0] / PHI) for u in U[:8]]
assert all(SIDE[k] == -SIDE[k + 1] for k in range(7))
RAT = [(k, U[k][0] / U[k][1]) for k in range(1, 13)]
ERR = [r - PHI for _, r in RAT]
assert all(ERR[k] * ERR[k + 1] < 0 for k in range(11))
assert all(abs(abs(ERR[k + 1] / ERR[k]) - abs(PSI / PHI)) < 0.01 for k in range(4, 11))
ALT = ("Two panels. Left: eight points in the first quadrant that lie close to a line through the origin, on "
       "alternate sides of it. Right: twelve ratios that jump above and below a dashed level near 1.618 and settle on it.")


@figure("a1-fibonacci-growth", size=(FULL, 2.5), panels=2, share=False, aspect="auto", ratios=(1.25, 1), alt=ALT)
def fibonacci(a, b):
    a.axes(0, 22.5, 0, 14.5, xlabel=r"F_{k+1}", ylabel=r"F_k", xticks=[5, 10, 15, 20], yticks=[5, 10])
    a.segment((0, 0), (22.5, 22.5 / PHI), color="accent", width=style.CTRL)
    a.label((22.5, 22.5 / PHI), r"y = x/\varphi", pos="above left", color="accent", size="footnotesize")
    for k, u in enumerate(U[:8]):
        a.point(tuple(u), color="ink", r=1.5)
        if k in (2, 4, 6, 7):
            a.label(tuple(u), rf"\mathbf{{u}}_{k}", pos="right" if k == 2 else "below right", size="footnotesize")
    b.axes(0, 12.6, 0.9, 2.1, xlabel="k", ylabel="", xticks=[1, 4, 8, 12], yticks=[1, 1.5, 2], origin=(0, 0.9),
           zero="")
    b.segment((0, PHI), (12.6, PHI), color="accent", width=style.CTRL, dash="dashed")
    b.label((12.6, PHI), r"\varphi", pos="right", color="accent", size="footnotesize")
    b.polyline(RAT, color="muted", width=style.CTRL)
    for p in RAT:
        b.point(p, color="ink", r=1.5)
    a.caption = r"the vectors $\mathbf{u}_k$"
    b.caption = r"the ratios $F_{k+1}/F_k$"
