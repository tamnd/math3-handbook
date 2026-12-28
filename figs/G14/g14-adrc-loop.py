"""G14, Chapter 10, fig:adrc-loop. The loop around 0, and the integrals of z^m dz along it for m = -1 and m = 1."""

import numpy as np

from mhb.figlib import FULL, figure

N = 2001
T = np.linspace(0, 2 * np.pi, N)
Z = np.exp(1j * T)


def integral(m):
    """The integral of z^m dz from the point 1 to each point of the loop, by the trapezoid rule."""
    f = Z**m * 1j * Z
    return np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(T))])


OPEN, CLOSED = integral(-1), integral(1)
assert abs(OPEN[-1] - 2j * np.pi) < 1e-9 and abs(OPEN.real).max() < 1e-9
assert abs(CLOSED[-1]) < 1e-9 and abs(CLOSED - (Z**2 - 1) / 2).max() < 1e-5
assert all(abs(integral(m)[-1]) < 1e-9 for m in range(-6, 7) if m != -1)

ALT = ("Left: the complex plane without the point 0, which is a hollow dot, and a circle around it with an arrow. The start "
       "of the circle is the point 1. Right: the plane of the values of the integral. For m = -1 the path is a straight "
       "segment from 0 up to 2 pi i. For m = 1 the path is a small circle through 0 that ends at 0.")
C, R = np.array([-6.6, 3.0]), 2.3         # centre and radius of the loop on the page


@figure("g14-adrc-loop", size=(FULL, 2.6), alt=ALT)
def loop(c):
    c.segment(C - (3.2, 0), C + (3.2, 0), color="muted", width=0.4)
    c.segment(C - (0, 3.0), C + (0, 3.0), color="muted", width=0.4)
    ring = np.stack([C[0] + R * Z.real, C[1] + R * Z.imag], axis=1)[::20]
    c.polyline(ring, color="series1", width=1.4)
    c.arrow(ring[12], ring[14], color="series1", width=1.4)
    c.point(tuple(C), hollow=True, r=2.8)
    c.label(tuple(C), "0", pos="below left", size="small")
    c.point(tuple(C + (R, 0)), color="series1", r=2.4)
    c.label(tuple(C + (R, 0)), "1", pos="below right", size="small")
    c.label((C[0] + 1.85, C[1] + 1.85), r"z = e^{i\theta}", pos="right", size="small", color="series1")
    c.segment((-2.0, 0), (3.6, 0), color="muted", width=0.4)
    c.segment((0, -1.0), (0, 7.0), color="muted", width=0.4)
    c.polyline(np.stack([CLOSED.real, CLOSED.imag], axis=1)[:1001:20], color="series2", width=1.4)
    c.arrow((0, 0), (0, OPEN[-1].imag), color="series1", width=1.6)
    c.point((0, 0), r=2.4)
    c.label((0, 0), "0", pos="below right", size="small")
    c.label((0.1, 2 * np.pi), r"2\pi i", pos="right", size="small", color="series1")
    c.label((0.15, 3.4), r"m = -1", pos="right", size="small", color="series1")
    c.label((-1.05, 0.55), r"m = 1", pos="above left", size="small", color="series2")
