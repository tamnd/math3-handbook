"""N12, Chapter 7, fig:krel-riesz. A Riesz projection and the stability of an isolated eigenvalue.

(a) In the complex plane, the spectrum {-1} u [1, 3] and the circle Gamma of radius 1/2 around -1. (b) The six
eigenvalues of A + beta K against beta in [0, 1], for A = diag(-1, 1, 1.5, 2, 2.5, 3) and K the 6 x 6 matrix with
all entries 1/6, so ||K|| = 1. The shaded band is (-1.5, -0.5). The program checks ||K|| = 1, that no eigenvalue
moves by more than beta, and that the band holds exactly one eigenvalue for beta < 1/2. It also checks that the
contour integral of the resolvent over Gamma, by the trapezoid rule, is the projection onto the first axis.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.diag([-1, 1, 1.5, 2, 2.5, 3])
K = np.ones((6, 6)) / 6
assert abs(np.linalg.norm(K, 2) - 1) < 1e-12
BETA = np.linspace(0, 1, 201)
EIG = np.array([np.linalg.eigvalsh(A + b * K) for b in BETA])
assert np.all(np.abs(EIG - EIG[0]) <= BETA[:, None] + 1e-12)
for b, ev in zip(BETA, EIG):
    if b < 0.5:
        assert np.sum((ev > -1.5) & (ev < -0.5)) == 1
th = np.linspace(0, 2 * np.pi, 400, endpoint=False)
P = sum(np.linalg.inv(z * np.eye(6) - A) * (z + 1) for z in -1 + 0.5 * np.exp(1j * th)) / len(th)
assert np.allclose(P, np.diag([1, 0, 0, 0, 0, 0]), atol=1e-12)

ALT = ("Two panels. Left: the complex plane with a dot at -1, a thick segment from 1 to 3 on the real axis, and a "
       "circle of radius 1/2 around -1 that meets no other point of the spectrum. Right: six eigenvalue curves "
       "against beta from 0 to 1; all rise slowly, the lowest from -1 to about -0.87. A shaded band from -1.5 to "
       "-0.5 runs over the whole width and holds only the lowest curve; a dashed vertical line marks beta = 1/2.")


@figure("n12-krel-riesz", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def riesz(a, b):
    a.axes(-2, 3.6, -1.8, 1.8, xlabel="\\operatorname{Re} z", ylabel="\\operatorname{Im} z", xticks=[-1, 1, 3],
           yticks=[-1, 1])
    a.circle((-1, 0), 0.5, color="series1")
    a.point((-1, 0), color="series2", r=2.0)
    a.segment((1, 0), (3, 0), color="series2", width=2.0)
    a.label((-1 + 0.5 / np.sqrt(2), 0.5 / np.sqrt(2)), "\\Gamma", pos="above right", size="scriptsize",
            color="series1")
    a.label((2, 0), "[1, 3]", pos="above", size="scriptsize", color="series2")
    b.axes(0, 1, -1.6, 3.6, xlabel="\\beta", ylabel="", xticks=[0.5, 1], yticks=[-1, 1, 2, 3],
           yticklabels=["-1", "1", "2", "3"], halo=("x0.5",))
    b.region([(0, -1.5), (1, -1.5), (1, -0.5), (0, -0.5)], color="series1")
    for j in range(6):
        b.curve(list(zip(BETA.tolist(), EIG[:, j].tolist())), color="series2")
    b.segment((0.5, -1.6), (0.5, 3.6), color="muted", width=0.5, dash="dashed")
    a.caption = r"the circle $\Gamma$ around $-1$"
    b.caption = r"the eigenvalues of $A + \beta K$"
