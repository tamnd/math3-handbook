"""G3, Chapter 1, fig:scv-helix-family.

Five unit speed curves with curvature kappa = 1 and the torsions tau = 0, 0.3, 0.7, 1.2 and 2, each of length
2 pi + 4, drawn side by side. By cor:scv-helix-unique each is a helix of radius r = kappa/(kappa^2 + tau^2) and pitch
2 pi c with c = tau/(kappa^2 + tau^2); tau = 0 gives the unit circle.

The method: the curves are rebuilt from kappa and tau by the Runge-Kutta method of g3kit (alg:scv-rebuild) with the
axis turned to the vertical, and the program checks each against the closed form of the helix.
"""

import math

import numpy as np

from g3kit import rebuild
from mhb.figlib import FULL, figure

TAUS = (0.0, 0.3, 0.7, 1.2, 2.0)
L = 2 * math.pi + 4
CURVES = []
for i, tau in enumerate(TAUS):
    w2 = 1 + tau * tau
    r, c, w = 1 / w2, tau / w2, 1 / math.sqrt(w2)
    # start the frame of the closed form at s = 0: T = (0, r, c)/w, N = (-1, 0, 0), B = (0, -c, r)/w
    x0 = np.array([[r, 0, 0], [0, r / w, c / w], [-1, 0, 0], [0, -c / w, r / w]])
    xs = rebuild(lambda s: 1.0, lambda s, t=tau: t, L, 600, x0=x0)
    P = xs[:, 0]
    for s, p in zip(np.linspace(0, L, 601), P):
        exact = np.array([r * math.cos(s / w), r * math.sin(s / w), c * s / w])
        assert np.linalg.norm(p - exact) < 1e-7
    CURVES.append(P + np.array([2.6 * i, 0, 0]))
ALT = ("Five curves in a row, all with curvature 1. The first is a flat unit circle. The next four are helices "
       "that get narrower and steeper as the torsion grows from 0.3 to 2.")


@figure("g3-scv-helix-family", size=(FULL, 2.1), view=(-90, 20), alt=ALT)
def family(c):
    for i, (tau, P) in enumerate(zip(TAUS, CURVES)):
        c.path(P, color="accent", width=1.1)
        c.label((2.6 * i, 0, -1.2), rf"\tau = {tau:g}", pos="below", size="footnotesize")
