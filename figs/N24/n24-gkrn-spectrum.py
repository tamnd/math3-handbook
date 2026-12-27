"""N24, Chapter 11, fig:gkrn-spectrum. The spectra of T(a) for a = z + 1/(4z) and a = z^2 + 1/(2z), with the eigenvalues
of T_40(a).

T_n(a) has the same eigenvalues as T_n(b) with b(z) = a(rz), and for a good r the second matrix is far from a Jordan block.
The program takes r = 1/2 and r = 4^(-1/3), where the curve b touches itself or has cusps. It checks the first list
against cos(j pi/41), and the second one with two radii and against the symmetry under the rotation by a third of a turn.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 40
T = 2 * math.pi * np.arange(721) / 720
Z = np.exp(1j * T)
SYMBOLS = ({1: 1.0, -1: 0.25}, {2: 1.0, -1: 0.5})


def values(a, z):
    return sum(v * z ** k for k, v in a.items())


def eigenvalues(a, r):
    m = sum(v * r ** k * np.diag(np.ones(N - abs(k)), -k) for k, v in a.items())
    return np.linalg.eigvals(m)


def turns(a, w):
    v = values(a, Z) - w
    return np.angle(v[1:] / v[:-1]).sum() / (2 * math.pi)


def dist(p, q):
    return max(min(abs(x - y) for y in q) for x in p)


E1 = eigenvalues(SYMBOLS[0], 0.5)
assert np.allclose(np.sort(E1.real), np.sort(np.cos(np.pi * np.arange(1, N + 1) / (N + 1)))) and abs(E1.imag).max() < 1e-8
E2 = eigenvalues(SYMBOLS[1], 4 ** (-1 / 3))
_ref = eigenvalues(SYMBOLS[1], 0.66)
assert len(E2) == N and dist(E2, _ref) < 1e-3
BIG = abs(E2) > 0.02
assert dist(E2[BIG] * np.exp(2j * math.pi / 3), E2) < 1e-3
assert abs(E2).max() < 1.5 * 2 ** (1 / 3)                      # the ends of the star are the cusps of the curve b
for _e in E2[BIG]:
    _q = (_e / abs(_e)) ** 3
    assert abs(_q - 1) < 1e-3                                  # the eigenvalues lie on three rays
NUMBERS = ({0.3 + 0.4j: 1, 1.25 + 0.62j: 0}, {0.13 - 0.33j: 2, -0.75 + 0.62j: 1, 1.0 - 1.1j: 0})
for _a, _n in zip(SYMBOLS, NUMBERS):
    for _w, _k in _n.items():
        assert abs(turns(_a, _w) - _k) < 1e-9
_c = values(SYMBOLS[1], Z)
_angle = np.concatenate([[0], np.cumsum(np.angle(_c[1:] / _c[:-1]))])
assert np.all(np.diff(_angle) > 0) and math.isclose(_angle[-1], 4 * math.pi)
PHI = np.linspace(0, 2 * math.pi, 361)
_r = [np.interp(PHI + 2 * math.pi * k, _angle, abs(_c)) for k in (0, 1)]
INNER = np.minimum(*_r) * np.exp(1j * PHI)
OUTER = np.maximum(*_r) * np.exp(1j * PHI)


def xy(z):
    return [(w.real, w.imag) for w in z]


ALT = ("Left: an ellipse with a light inside and the number 1. The 40 eigenvalues lie on the segment between -1 and 1 on the real "
       "axis. Right: a curve with three loops around a middle region. The middle region has the number 2, the three outer "
       "parts have the number 1. The eigenvalues lie on three segments from 0, one of them on the positive real axis. "
       "Outside the curves is the number 0.")


@figure("n24-gkrn-spectrum", size=(FULL * 0.95, 2.6), panels=2, alt=ALT)
def spectra(left, right):
    left.region(xy(values(SYMBOLS[0], Z[::4])), color="series1", k=0.86)
    right.region(xy(OUTER), color="series1", k=0.86)
    right.region(xy(INNER), color="series1", k=0.7)
    for c, a, e, n in zip((left, right), SYMBOLS, (E1, E2), NUMBERS):
        c.axes(-1.5, 1.95, -1.45, 1.45, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1], yticks=[1],
               over=0.15, zero="")
        c.polyline(xy(values(a, Z[::2])), color="series1", width=1.2)
        c.points(xy(e), color="series2", r=1.1)
        for w, k in n.items():
            c.label((w.real, w.imag), str(k), pos="center", size="normalsize", color="series1")
