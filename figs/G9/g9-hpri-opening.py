"""G9, Chapter 11, fig:hpri-opening. Two attempts to turn a circle and a sphere inside out.

(a) Three regular curves with the tangent angle pi/2 + 2 pi t + a sin(4 pi t): the circle and two later stages. The program checks
that each curve closes and that its turning number is 1. (b) The surface that one half of such a curve gives when it turns
around the vertical axis, cut open.
"""

import numpy as np

from _hpri import TAU, paint, show
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

N = 4000
T = np.arange(N) / N


def curve(a, small=0.17):
    """The curve with the tangent angle q = pi/2 + 2 pi t + a sin(4 pi t). The radius of its curvature is about 1 where q
    falls and about small where q grows. The loops are the parts where q grows."""
    rate = TAU + 2 * TAU * a * np.cos(2 * TAU * T)
    r = small + (1 - small) / (1 + np.exp(rate / 1.5))
    d = r * np.sqrt(rate ** 2 + 4) * np.exp(1j * (np.pi / 2 + TAU * T + a * np.sin(2 * TAU * T)))
    assert np.allclose(d.sum() / N, 0)
    turns = np.angle(np.roll(d, -1) / d).sum() / TAU
    assert np.allclose(turns, 1)
    z = np.cumsum(d) / N
    return z - z.mean()


def fall(a):
    """How much the angle falls between two loops."""
    q = TAU * T + a * np.sin(2 * TAU * T)
    return q[: N // 2].max() - q[N // 4: N // 2].min()


LOW, HIGH = 1.5, 3.5                         # in the third curve the angle falls by pi between the loops, as in a half circle
for _ in range(40):
    LOW, HIGH = ((LOW + HIGH) / 2, HIGH) if fall((LOW + HIGH) / 2) < np.pi else (LOW, (LOW + HIGH) / 2)
STAGES = [curve(0), curve(1.75), curve(LOW)]
PROFILE = STAGES[2]

ALT = ("Two panels. On the left, three closed curves in a row: a circle, a flat curve with a loop at each end, and a "
       "circle with a small loop at each side. The first runs counterclockwise, and the large parts of the other two "
       "run clockwise. On the right, a shaded surface cut open: a ball that is red inside, with a narrow tube around "
       "its equator that is blue inside.")


@figure("g9-hpri-opening", size=(FULL, 2.1), panels=2, share=False, ratios=(1.45, 1), alt=ALT)
def opening(a, b):
    x = 0
    for z in STAGES:
        z = z / np.abs(z.real).max()
        z = np.append(z, z[0]) + x
        x += 2.75
        a.path(np.stack([z.real, z.imag], axis=1)[::10], color="series1", width=1.2)
        k = N // 4
        a.arrow((z[k - 30].real, z[k - 30].imag), (z[k + 60].real, z[k + 60].imag), color="series1", width=1.2)
        if x < 6:
            a.arrow((x - 1.58, 0), (x - 1.18, 0), color="muted", width=0.8)
    top, right = PROFILE, PROFILE.real
    first = np.argmin(np.abs(right[: N // 2]))
    half = np.roll(top, -first)[: N // 2 + 2]
    grid = np.linspace(0, 1, len(half))

    def turn(phi, v):
        r, z = np.interp(v, grid, half.real), np.interp(v, grid, half.imag)
        return np.array([r * np.cos(phi), r * np.sin(phi), z + 0 * phi])

    cam = Camera(-62, 20)
    n = np.array([cam.eye[0], cam.eye[1], 0]) / np.hypot(cam.eye[0], cam.eye[1])
    show(b, paint(turn, cam, np.linspace(0, TAU, 2400), np.linspace(0.0005, 0.9995, 2000), cut=(n, 0.0), lines=(16, 0), pixels=560),
         ("series1", "series5"))                    # the half curve runs down, so the first side is the inner side of a ball
