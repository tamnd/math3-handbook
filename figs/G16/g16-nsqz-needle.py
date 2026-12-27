"""G16, Chapter 10, fig:nsqz-needle. The unit ball of R^4 and the cylinder of the radius 2/5, before and after two maps.

(a) and (b) show the slice in the plane (q1, q2), (c) the slice in the plane (q1, p1). The program asserts that the
map of (b) keeps the volume and not the form, that the map of (c) keeps the form, and that the drawn slices are right.
"""

import math

import numpy as np

from mhb.figlib import figure

C = 0.4
OMEGA = np.zeros((4, 4))                       # coordinates (q1, p1, q2, p2)
for i in (0, 2):
    OMEGA[i, i + 1], OMEGA[i + 1, i] = 1, -1
VOLUME, FLOW = np.diag([C, C, 1 / C, 1 / C]), np.diag([C, 1 / C, 1, 1])
assert math.isclose(np.linalg.det(VOLUME), 1) and not np.allclose(VOLUME.T @ OMEGA @ VOLUME, OMEGA)
assert np.allclose(FLOW.T @ OMEGA @ FLOW, OMEGA)
rng = np.random.default_rng(0)
x = rng.normal(size=(2000, 4))
x /= np.linalg.norm(x, axis=1)[:, None]
assert np.all(np.hypot(*(x @ VOLUME).T[:2]) <= C + 1e-12) and np.hypot(*(x @ FLOW).T[:2]).max() > 2

t = np.linspace(0, 2 * math.pi, 145)
ellipse = lambda a, b: np.stack([a * np.cos(t), b * np.sin(t)], axis=-1)
ALT = ("Three panels. In the first a blue circle and a narrow gray vertical strip through its middle. In the second a "
       "long thin blue ellipse that lies inside the strip. In the third the same long ellipse in blue and a small gray "
       "disc in its middle, which the ellipse leaves at the top and at the bottom.")


def strip(c):
    c.region([(-C, -2.9), (C, -2.9), (C, 2.9), (-C, 2.9)], color="muted", k=0.8)


@figure("g16-nsqz-needle", size=(5.0, 2.9), panels=3, share=True, alt=ALT)
def draw(a, b, c):
    for p, curve in ((a, ellipse(1, 1)), (b, ellipse(C, 1 / C))):
        strip(p)
        p.path(curve, color="series1", width=1.4)
        p.arrow((-1.35, 0), (1.35, 0), color="muted", width=0.5, label="q_1", pos="above")
        p.arrow((0, -2.95), (0, 3.05), color="muted", width=0.5, label="q_2", pos="right")
    c.region(ellipse(C, C), color="muted", k=0.65)
    c.path(ellipse(C, 1 / C), color="series1", width=1.4)
    c.arrow((-1.35, 0), (1.35, 0), color="muted", width=0.5, label="q_1", pos="above")
    c.arrow((0, -2.95), (0, 3.05), color="muted", width=0.5, label="p_1", pos="right")
    for p, words in ((a, "the ball"), (b, "volume kept"), (c, "form kept")):
        p.view(-1.6, 1.6, -3.05, 3.4)
        p.caption = words
