"""G16, Chapter 8, fig:cntc-overtwisted. The planes of cos r dz + r sin r dtheta.

(a) Along a ray, seen from far out toward the axis: e_theta is to the right and z is up. (b) The disc r <= pi in the
plane z = 0 with the planes on one ray and on its boundary. The program asserts that the edges of each plane are in the
kernel of the form, that the arrows have a positive value, and that the planes at r = pi are horizontal.
"""

import math

import numpy as np

from mhb.figlib import figure, style

RS = [k * math.pi / 4 for k in range(5)]
NAMES = ("0", r"\frac\pi4", r"\frac\pi2", r"\frac{3\pi}4", r"\pi")


def basis(r, th):
    """The unit vectors e_r and cos r e_theta - sin r e_z of the plane at (r, theta), and the form as a covector."""
    er, et = np.array([math.cos(th), math.sin(th), 0]), np.array([-math.sin(th), math.cos(th), 0])
    ez = np.array([0.0, 0, 1])
    form = math.cos(r) * ez + math.sin(r) * et      # r dtheta is the covector of e_theta
    v = math.cos(r) * et - math.sin(r) * ez
    assert abs(form @ er) < 1e-12 and abs(form @ v) < 1e-12
    return er, v, form


for th in np.linspace(0, 6, 7):
    assert np.allclose(np.abs(basis(math.pi, th)[2]), (0, 0, 1), atol=1e-12)
    assert np.allclose(np.abs(basis(math.pi / 2, th)[1]), (0, 0, 1), atol=1e-12)

ALT = ("Two panels. On the left five short lines in a row. The first is horizontal with an arrow up. Each next line is "
       "turned clockwise by an eighth of a turn, and the last one is horizontal with an arrow down. On the right a flat "
       "disc in space. Small squares on one ray turn from horizontal at the center through vertical to horizontal at "
       "the boundary, and squares all along the boundary lie flat in the plane of the disc.")


@figure("g16-cntc-overtwisted", size=(5.2, 2.2), panels=2, share=False, ratios=(1.15, 1), view=(-50, 32), alt=ALT)
def draw(a, b):
    a.segment((-0.6, 0), (5.4, 0), color="light", width=style.AXIS)
    for k, (r, n) in enumerate(zip(RS, NAMES)):
        m, d, up = np.array([1.2 * k, 0]), np.array([math.cos(r), -math.sin(r)]), np.array([math.sin(r), math.cos(r)])
        _, _, form = basis(r, 0.0)
        et, ez = np.array([0.0, 1, 0]), np.array([0.0, 0, 1])
        assert math.isclose(form @ (up[0] * et + up[1] * ez), 1)
        a.segment(m - 0.48 * d, m + 0.48 * d, color="series1", width=1.8)
        a.arrow(m, m + 0.62 * up, color="series2", width=0.8)
        a.label((1.2 * k, -0.75), n, pos="below")
    a.label((-0.62, -0.8), "r =", pos="below")
    a.view(-0.95, 5.45, -1.45, 0.85)
    a.caption = "along a ray"
    w = np.linspace(0, 2 * math.pi, 97)
    ring = np.stack([math.pi * np.cos(w), math.pi * np.sin(w), 0 * w], axis=-1)
    b.region(ring, color="series3", k=0.85)
    b.path(ring, color="series5", width=1.3)
    b.segment((0, 0, 0), (math.pi, 0, 0), color="muted", width=style.AXIS)
    spots = [(r, 0.0) for r in RS] + [(math.pi, k * math.pi / 5) for k in range(1, 10)]
    for r, th in spots:
        er, v, _ = basis(r, th)
        c, h = r * np.array([math.cos(th), math.sin(th), 0]), 0.33
        b.polygon3([c + h * er + h * v, c - h * er + h * v, c - h * er - h * v, c + h * er - h * v],
                   fill="series1", k=0.55, opacity=0.85, edge="ink", width=0.5)
    b.caption = r"the disc $r \le \pi$"
