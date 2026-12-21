"""G4, Chapter 12, fig:lgp-exponential.

One-parameter subgroups of SO(3) in the ball of radius pi of prop:smf-so3-ball, where the point t n with |t| <= pi
stands for the rotation R(n, t). The boundary sphere is drawn by three great circles. (a) Three subgroups
t -> exp(t hat(n)) for t in [-pi, pi], for three axes n: each is a diameter through the centre I, with an arrow in
the direction of growing t. (b) The subgroup R(n, t) for t in [0, 2 pi]: the point t n runs from the centre to the
boundary point pi n at t = pi, jumps to the opposite point -pi n, the same rotation, and runs from there back to the
centre as the point (t - 2 pi) n. A dotted arc above the ball, in the plane of n and the vertical, joins
the two boundary points.

The program checks that exp(t hat(n)) is the rotation R(n, t) of the kit by summing the series, that R(n, t) =
R(-n, 2 pi - t), so the point of t > pi is (t - 2 pi) n, and that R(n, pi) = R(-n, pi).
"""

import math

import numpy as np

from g4kit import Scene, hat, rotation
from mhb.figlib import FULL, figure


def expm(X, terms=40):
    """The exponential of a matrix by scaling, the series, and squaring."""
    k = max(0, int(math.ceil(math.log2(max(np.abs(X).sum(), 1e-12)))) + 1)
    Y = X / 2**k
    E, T = np.eye(len(X)), np.eye(len(X))
    for m in range(1, terms):
        T = T @ Y / m
        E = E + T
    for _ in range(k):
        E = E @ E
    return E


AXES = [np.array(v, float) / np.linalg.norm(v) for v in ((1, 0.2, 0.1), (-0.2, 1, 0.3), (0.3, -0.3, 1))]
for n in AXES:
    for t in (-2.5, 0.4, math.pi):
        assert np.allclose(expm(t * hat(n)), rotation(n, t), atol=1e-12)
N = np.array([0.8, 0.45, 0.3])
N /= np.linalg.norm(N)
for t in (3.5, 4.5, 6.0):
    assert np.allclose(rotation(N, t), rotation(-N, 2 * math.pi - t), atol=1e-12)
assert np.allclose(rotation(N, math.pi), rotation(-N, math.pi), atol=1e-12)
R = math.pi
ALT = ("Two panels, each a ball drawn by three circles. On the left, three diameters through the centre, each "
       "with an arrow. On the right, one diameter: an arrow runs from the centre to the surface, a dotted arc "
       "outside the ball jumps to the opposite point, and a second arrow runs from there back to the centre.")


def ball(s):
    ts = np.linspace(0, 2 * math.pi, 121)
    for f in (lambda t: (math.cos(t), math.sin(t), 0.0), lambda t: (math.cos(t), 0.0, math.sin(t)),
              lambda t: (0.0, math.cos(t), math.sin(t))):
        s.curve([R * np.array(f(t)) for t in ts], color="muted", width=0.45)
    s.dot(np.zeros(3), r=0.12, color="ink", bias=0.4)


@figure("g4-lgp-exponential", size=(FULL, 2.4), panels=2, view=(-60, 22), share=True, alt=ALT)
def exponential(a, b):
    s = Scene(a)
    ball(s)
    for n, col in zip(AXES, ("series1", "series2", "series3")):
        s.curve([-R * n, R * n], color=col, width=0.9, bias=0.1)
        s.arrow(0.2 * R * n, 0.65 * R * n, color=col, width=0.9, bias=0.15)
        s.dot(R * n, r=0.08, color=col, bias=0.3)
        s.dot(-R * n, r=0.08, color=col, bias=0.3)
    s.draw()
    a.label(np.zeros(3), "I", pos="below right", size="footnotesize")
    a.label(R * AXES[0], r"t = \pi", pos="right", color="series1", size="footnotesize", halo=True)
    a.label(-R * AXES[0], r"t = -\pi", pos="left", color="series1", size="footnotesize", halo=True)
    s = Scene(b)
    ball(s)
    s.curve([np.zeros(3), R * N], color="series1", width=1.0, bias=0.1)
    s.arrow(0.3 * R * N, 0.7 * R * N, color="series1", width=1.0, bias=0.15)
    s.curve([-R * N, np.zeros(3)], color="series2", width=1.0, bias=0.1)
    s.arrow(-0.7 * R * N, -0.3 * R * N, color="series2", width=1.0, bias=0.15)
    side = np.array([0.0, 0.0, 1.0]) - N[2] * N
    side /= np.linalg.norm(side)
    arc = [R * (math.cos(u) * N + 1.3 * math.sin(u) * side) for u in np.linspace(0, math.pi, 61)]
    s.curve(arc, color="ink", width=0.6, dash="dotted", bias=0.0)
    s.dot(R * N, r=0.1, color="series1", bias=0.3)
    s.dot(-R * N, r=0.1, color="series2", bias=0.3)
    s.draw()
    b.label(np.zeros(3), "I", pos="above left", size="footnotesize")
    b.label(R * N, r"t = \pi", pos="right", color="series1", size="footnotesize")
    b.label(-R * N, r"t = \pi", pos="below left", color="series2", size="footnotesize")
    b.label(np.zeros(3), r"t = 0, 2\pi", pos="below", size="footnotesize", gap=7)
