"""C1, Chapter 9, fig:evc-jordan. The eigenvalues of a perturbed Jordan block. J is the 6 x 6 Jordan block with
the eigenvalue 0. Putting eps = 1e-6 in the corner (6, 1) gives the characteristic polynomial lambda^6 - eps, so the
eigenvalues are the six sixth roots of eps, on the circle of radius eps^(1/6) = 0.1. The program checks this with
numpy, and draws also the eigenvalues of J + E for 30 random E with Gaussian entries and ||E||_2 = 1e-6 (seed 5),
which it checks lie at distance between 0.003 and 0.1 from 0. A random E puts
less than 1e-6 in the corner, so its eigenvalues stay inside the circle."""

import math

import numpy as np

from mhb.figlib import HALF, figure

N, EPS = 6, 1e-6
J = np.eye(N, k=1)
JC = J.copy()
JC[N - 1, 0] = EPS
R = EPS ** (1 / N)
EV = np.linalg.eigvals(JC)
assert abs(R - 0.1) < 1e-12 and np.allclose(abs(EV), R, rtol=1e-8)
RNG = np.random.default_rng(5)
CLOUD = []
for _ in range(30):
    E = RNG.standard_normal((N, N))
    E *= EPS / np.linalg.norm(E, 2)
    CLOUD += list(np.linalg.eigvals(J + E))
assert all(0.003 < abs(z) < 0.1 for z in CLOUD)

ALT = ("The complex plane near 0, from -0.15 to 0.15 in each direction. A circle of radius 0.1 is drawn around 0. "
       "Six accent points sit on the circle at equal angles: the eigenvalues of the Jordan block with 10^-6 in the "
       "corner. Small grey points, from random perturbations of size 10^-6, lie inside the circle, most of them "
       "between radius 0.03 and 0.1.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-evc-jordan", size=(HALF, 2.0), aspect="equal", alt=ALT)
def jordan(c):
    halo_axes(c, -0.16, 0.16, -0.16, 0.16, xlabel="\\operatorname{Re}", ylabel="\\operatorname{Im}",
              xticks=[-0.1, 0.1], yticks=[-0.1, 0.1], xticklabels=["-0.1", "0.1"], yticklabels=["-0.1", "0.1"],
              grid=False, over=0.02)
    c.circle((0, 0), R, color="muted", width=0.5, dash="dashed")
    for z in CLOUD:
        c.point((z.real, z.imag), r=0.7, color="muted")
    for z in EV:
        c.point((z.real, z.imag), r=1.8, color="accent")
    c.point((0, 0), r=1.4, color="ink", hollow=True)
    c.label((R * math.cos(0.5), R * math.sin(0.5)), "\\varepsilon^{1/6}", pos="above right", size="footnotesize",
            gap=4)
