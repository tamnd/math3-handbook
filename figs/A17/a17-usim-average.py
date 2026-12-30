"""A17, Chapter 1, fig:usim-average. A number in the disc as the average of two points of the circle.

For a = r e^{i phi} with 0 <= r <= 1 the numbers u_+ and u_- = e^{i phi}(r +- i (1 - r^2)^{1/2}) lie on the unit
circle and a = (u_+ + u_-)/2. They are the ends of the chord through a at right angles to the radius through a.
This is the 1 x 1 case of prop:usim-average. The program checks |u_+-| = 1, the average, and the right angle.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

r, phi = 0.6, 0.5
a = r * np.exp(1j * phi)
up = np.exp(1j * phi) * (r + 1j * np.sqrt(1 - r**2))
um = np.exp(1j * phi) * (r - 1j * np.sqrt(1 - r**2))
assert np.isclose(abs(up), 1) and np.isclose(abs(um), 1)
assert np.isclose((up + um) / 2, a)
assert np.isclose(((up - um) * np.conj(a)).real, 0)

ALT = ("The unit circle with a point a inside it at distance 0.6 from the center. A dashed radius passes through a. "
       "The chord through a at right angles to this radius ends at two points u plus and u minus of the circle, "
       "and a is its midpoint.")


@figure("a17-usim-average", size=(WIDE, 2.6), alt=ALT)
def fig(cv):
    cv.view(-1.25, 1.25, -1.25, 1.25)
    t = np.linspace(0, 2 * np.pi, 200)
    cv.path(list(zip(np.cos(t), np.sin(t))), closed=True, color="accent", width=style.CURVE)
    cv.segment((0, 0), (np.cos(phi), np.sin(phi)), color="muted", width=style.CONSTR, dash="dashed")
    cv.segment((um.real, um.imag), (up.real, up.imag), color="ink", width=style.VECTOR)
    cv.right_angle((a.real, a.imag), (0, 0), (up.real, up.imag))
    cv.point((0, 0), r"0", pos="below left", r=1.6)
    cv.point((a.real, a.imag), r"a", pos="below right", r=1.8)
    cv.point((up.real, up.imag), r"u_+", pos="above left", r=1.8)
    cv.point((um.real, um.imag), r"u_-", pos="below right", r=1.8)
