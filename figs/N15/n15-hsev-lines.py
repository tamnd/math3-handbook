"""N15, Chapter 1, fig:hsev-lines. A ball in an open set, cut by lines through its center.

The program checks for random directions that a line through a with a unit direction v meets the ball in the points with
|tau| < eps.
"""

import numpy as np

from mhb.figlib import WIDE, figure

EPS = 1.0
rng = np.random.default_rng(3)
v = rng.normal(size=(200, 2)) + 1j * rng.normal(size=(200, 2))
v /= np.linalg.norm(v, axis=1)[:, None]
tau = rng.normal(size=200) + 1j * rng.normal(size=200)
assert np.allclose(np.linalg.norm(tau[:, None] * v, axis=1), np.abs(tau))

ALT = ("A curved region with the label Omega. Inside it is a filled disc with the center a and the label B(a, epsilon). "
       "Five straight lines go through a. The parts of the lines in the disc are thick, and the parts outside are thin "
       "and dashed.")


@figure("n15-hsev-lines", size=(WIDE * 0.75, 2.2), alt=ALT)
def lines(c):
    t = np.linspace(0, 2 * np.pi, 200, endpoint=False)
    rho = 1.62 + 0.14 * np.cos(2 * t + 0.4) + 0.09 * np.sin(3 * t)
    c.region(np.column_stack([1.22 * rho * np.cos(t), rho * np.sin(t)]), color="light", k=0.6, edge="muted", width=0.8)
    c.region([(EPS * np.cos(s), EPS * np.sin(s)) for s in t], k=0.85, edge="accent")
    for deg in (12, 48, 84, 120, 156):
        u = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
        c.segment(-EPS * u, EPS * u, color="accent", width=1.4)
        c.segment(EPS * u, 1.35 * u, color="muted", width=0.6, dash="dashed")
        c.segment(-EPS * u, -1.35 * u, color="muted", width=0.6, dash="dashed")
    c.point((0, 0), r=2.4)
    c.label((0.03, -0.02), "a", pos="below right", gap=6, halo=True)
    c.label((-1.62, 0.55), r"\Omega", pos="center")
    c.label((2.1, 1.28), r"B(a, \varepsilon)", pos="right", color="accent")
    c.segment((2.08, 1.25), (0.8, 0.62), color="accent", width=0.5)
    c.view(-2.3, 3.2, -1.95, 1.95)
