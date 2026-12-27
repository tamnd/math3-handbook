"""N15, Chapter 7, fig:wprp-polydisc. A good polydisc in the plane of |z'| and |z_n|.

The shaded part is computed for f = e^w - 1 - w + z with r = 0.25 and rho = 1: for each radius |z| the program finds the
least and the largest |w| of a zero in the disc |w| < 1.
"""

import numpy as np

from mhb.figlib import FULL, figure

R, SCALE = 0.25, 9.0   # the picture stretches |z| by SCALE


def zeros(z):
    w = np.array([np.sqrt(-2 * z + 0j), -np.sqrt(-2 * z + 0j)])
    for _ in range(60):
        w = w - (np.exp(w) - 1 - w + z) / (np.exp(w) - 1)
    assert np.allclose(np.exp(w) - 1 - w + z, 0)
    return abs(w)


RADII = R * np.linspace(0, 1, 41)[1:] ** 2
SIZES = [np.concatenate([zeros(r * np.exp(2j * np.pi * k / 48)) for k in range(48)]) for r in RADII]
LOW, HIGH = [min(s) for s in SIZES], [max(s) for s in SIZES]
assert HIGH == sorted(HIGH) and HIGH[-1] < 0.81
UNIT = np.exp(2j * np.pi * np.arange(400) / 400)
assert min(abs(np.exp(UNIT) - 1 - UNIT)) > R   # so f has no zero with |w| = 1 and |z| <= R
ALT = ("A rectangle over a horizontal axis with the size of z' up to r and a vertical axis with the size of z_n up to "
       "rho. The upper side is thick, with the words no zeros. A shaded band starts at the lower left corner 0, goes up "
       "to the right, and ends at the right side below the thick side.")


@figure("n15-wprp-polydisc", size=(0.9 * FULL, 2.3), alt=ALT)
def draw(c):
    c.axes(0, 2.5, 0, 1.2, xlabel="|z'|", ylabel="|z_n|", xticks=[R * SCALE], yticks=[1], xticklabels=["r"],
           yticklabels=[r"\rho"], over=0.12)
    upper = [(0, 0)] + [(SCALE * r, h) for r, h in zip(RADII, HIGH)]
    lower = [(SCALE * r, h) for r, h in zip(RADII, LOW)]
    c.region(upper + lower[::-1], color="accent", k=0.65)
    c.curve(upper, color="accent", width=0.6)
    c.curve([(0, 0)] + lower, color="accent", width=0.6)
    c.segment((R * SCALE, 0), (R * SCALE, 1), color="ink", width=0.8)
    c.segment((0, 1), (R * SCALE, 1), color="ink", width=2.2)
    c.text((R * SCALE / 2, 1), "no zeros", pos="above", size="footnotesize", gap=4)
    c.text((1.55, 0.36), "zeros", pos="center", size="footnotesize")
    c.arrow((1.42, 0.43), (1.25, 0.57), color="ink", width=0.5)
