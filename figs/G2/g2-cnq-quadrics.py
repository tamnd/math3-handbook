"""G2, Chapter 6, fig:cnq-quadrics. The five nondegenerate quadrics with real points.

Each surface is drawn by two families of curves on it: level curves z = const (or x = const and y = const for the
saddle) and curves in the planes x = 0 and y = 0. The program checks that each drawn point satisfies its equation.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

T = np.linspace(0, 2 * np.pi, 73)


def ring(r1, r2, z):
    return np.stack([r1 * np.cos(T), r2 * np.sin(T), np.full_like(T, z)], -1)


def ellipsoid():
    a, b, c = 1.3, 0.9, 0.75
    rings = [ring(a * np.sqrt(1 - (z / c) ** 2), b * np.sqrt(1 - (z / c) ** 2), z) for z in np.linspace(-0.6, 0.6, 5)]
    s = np.linspace(-np.pi / 2, np.pi / 2, 61)
    prof = [np.stack([a * np.cos(s) * k, 0 * s, c * np.sin(s)], -1) for k in (1, -1)]
    prof += [np.stack([0 * s, b * np.cos(s) * k, c * np.sin(s)], -1) for k in (1, -1)]
    return rings, prof, lambda p: (p[:, 0] / a) ** 2 + (p[:, 1] / b) ** 2 + (p[:, 2] / c) ** 2 - 1


def one_sheet():
    rings = [ring(np.sqrt(1 + z * z), np.sqrt(1 + z * z), z) for z in np.linspace(-1.2, 1.2, 5)]
    s = np.linspace(-1.2, 1.2, 61)
    prof = [np.stack([k * np.sqrt(1 + s * s), 0 * s, s], -1) for k in (1, -1)]
    prof += [np.stack([0 * s, k * np.sqrt(1 + s * s), s], -1) for k in (1, -1)]
    return rings, prof, lambda p: p[:, 0] ** 2 + p[:, 1] ** 2 - p[:, 2] ** 2 - 1


def two_sheets():
    rings = [ring(np.sqrt(z * z - 1), np.sqrt(z * z - 1), z) for z in (-1.6, -1.25, 1.25, 1.6)]
    s = np.linspace(-1.25, 1.25, 61)
    prof = [np.stack([s, 0 * s, k * np.sqrt(1 + s * s)], -1) for k in (1, -1)]
    prof += [np.stack([0 * s, s, k * np.sqrt(1 + s * s)], -1) for k in (1, -1)]
    return rings, prof, lambda p: p[:, 2] ** 2 - p[:, 0] ** 2 - p[:, 1] ** 2 - 1


def paraboloid():
    rings = [ring(np.sqrt(z), np.sqrt(z), z) for z in (0.3, 0.8, 1.5)]
    s = np.linspace(-1.22, 1.22, 61)
    prof = [np.stack([s, 0 * s, s * s], -1), np.stack([0 * s, s, s * s], -1)]
    return rings, prof, lambda p: p[:, 0] ** 2 + p[:, 1] ** 2 - p[:, 2]


def saddle():
    s = np.linspace(-1, 1, 41)
    xs = [np.stack([np.full_like(s, c), s, c * c - s * s], -1) for c in np.linspace(-1, 1, 5)]
    ys = [np.stack([s, np.full_like(s, c), s * s - c * c], -1) for c in np.linspace(-1, 1, 5)]
    return xs, ys, lambda p: p[:, 0] ** 2 - p[:, 1] ** 2 - p[:, 2]


SURFACES = [(ellipsoid, r"$x^2+y^2+z^2=1$"), (one_sheet, r"$x^2+y^2-z^2=1$"), (two_sheets, r"$x^2+y^2-z^2=-1$"),
            (paraboloid, r"$z=x^2+y^2$"), (saddle, r"$z=x^2-y^2$")]
for make, _ in SURFACES:
    first, second, f = make()
    for curve in first + second:
        assert np.allclose(f(curve), 0)

ALT = ("Five surfaces drawn as wire frames. Top row: an ellipsoid, a closed oval surface; a hyperboloid of one "
       "sheet, a tube with a narrow waist; a hyperboloid of two sheets, two bowls opening away from each other. "
       "Bottom row: an elliptic paraboloid, one bowl opening up; a hyperbolic paraboloid, a saddle.")


@figure("g2-cnq-quadrics", size=(FULL, 3.4), panels=5, cols=3, view=(-60, 18), alt=ALT)
def quadrics(*cvs):
    for cv, (make, cap) in zip(cvs, SURFACES):
        first, second, _ = make()
        for curve in first:
            for p, q in zip(curve, curve[1:]):
                cv.segment3(p, q, color="accent", width=style.VECTOR)
        for curve in second:
            for p, q in zip(curve, curve[1:]):
                cv.segment3(p, q, color="ink", width=style.VECTOR)
        cv.caption = cap
