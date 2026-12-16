"""G3, Chapter 4, fig:ffm-tissot.

Three maps of the sphere with longitudes in [-pi, pi]: the plate carree (theta, phi), Mercator's map (theta, psi(phi))
cut at the latitudes +-75 degrees, and Lambert's equal-area map (theta, sin phi). On each, the meridians and parallels
every 30 degrees, and Tissot's indicatrices at the longitudes -120, 0 and 120 degrees and the latitudes 0, +-30 and
+-60 degrees: the images under the differential of circles of radius 0.16 in the tangent planes of the sphere.

The method: the differential of each map is taken by central differences in the chart of the sphere and applied to the
unit vectors x_theta / cos(phi) and x_phi. The program checks the singular values against the table of
sec:ffm-maps, sec(phi) and 1, sec(phi) twice, sec(phi) and cos(phi).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = 0.16
TOP = math.radians(75)


def psi(phi):
    return math.log(math.tan(math.pi / 4 + phi / 2))


MAPS = [
    (lambda t, p: np.array([t, p]), math.pi / 2, lambda p: (1 / math.cos(p), 1.0)),
    (lambda t, p: np.array([t, psi(p)]), TOP, lambda p: (1 / math.cos(p), 1 / math.cos(p))),
    (lambda t, p: np.array([t, math.sin(p)]), math.pi / 2, lambda p: (1 / math.cos(p), math.cos(p))),
]


def dmap(f, t, p, h=1e-6):
    """The matrix of the differential in the orthonormal basis x_theta / cos(phi), x_phi of the tangent plane."""
    a = (f(t + h, p) - f(t - h, p)) / (2 * h) / math.cos(p)
    b = (f(t, p + h) - f(t, p - h)) / (2 * h)
    return np.column_stack([a, b])


LATS = [math.radians(d) for d in (-60, -30, 0, 30, 60)]
LONS = [math.radians(d) for d in (-120, 0, 120)]
for f, _, sv in MAPS:
    for p in LATS:
        got = sorted(np.linalg.svd(dmap(f, 0.3, p), compute_uv=False))
        assert np.allclose(got, sorted(sv(p)), atol=1e-6)
ALT = ("Three maps of the whole Earth side by side, each with a grid of meridians and parallels and fifteen small "
       "ellipses in three columns. On the first, the ellipses widen sideways toward the top and bottom. On the "
       "second, Mercator's map, they stay circles but grow toward the top and bottom. On the third they widen "
       "sideways and flatten vertically, keeping their area.")


@figure("g3-ffm-tissot", size=(FULL, 1.9), panels=3, alt=ALT)
def tissot(*axs):
    for ax, (f, lim, _) in zip(axs, MAPS):
        for d in range(-180, 181, 30):
            t = math.radians(d)
            ax.path([f(t, p) for p in np.linspace(-lim, lim, 61)], color="muted" if abs(d) == 180 else "light",
                    width=0.4)
        for d in range(-60, 61, 30):
            ax.path([f(-math.pi, math.radians(d)), f(math.pi, math.radians(d))], color="light", width=0.4)
        for p in (-lim, lim):
            ax.path([f(-math.pi, p), f(math.pi, p)], color="muted", width=0.4)
        for t in LONS:
            for p in LATS:
                D = dmap(f, t, p)
                c = f(t, p)
                ring = [c + R * D @ np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, 2 * math.pi, 49)]
                ax.path(ring, color="ink", width=0.5, closed=True, fill="accent")
