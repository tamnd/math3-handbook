"""N24, Chapter 5, fig:layr-single. The single layer potential of 1 + x_1/4 on the ellipse (2 cos t, sin t), for x_2 = 0.

Off the curve the program uses the trapezoid rule with 40000 nodes, and at x_1 = -2 and 2 the limits of the derivative
are K' psi + psi/2 from inside and K' psi - psi/2 from outside, times the sign of x_1. It checks the jumps -1/2 and -3/2,
the difference quotients next to the curve, and the total charge at infinity.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

_N = 40000
_T = 2 * np.pi * (np.arange(_N) + 0.5) / _N
_X, _Y = 2 * np.cos(_T), np.sin(_T)
_Q = (1 + _X / 4) * np.hypot(2 * np.sin(_T), np.cos(_T)) * 2 * np.pi / _N


def potential(x):
    return float(-(np.log((x - _X) ** 2 + _Y ** 2) * _Q).sum() / (4 * math.pi))


def slope(x):
    return float(-((x - _X) / ((x - _X) ** 2 + _Y ** 2) * _Q).sum() / (2 * math.pi))


LIMIT = {}
for _x, _psi in ((-2.0, 0.5), (2.0, 1.5)):
    _sign = math.copysign(1, _x)
    _k = slope(_x) * _sign          # K' psi, a regular integral on the curve
    _in, _ex = _sign * (_k + _psi / 2), _sign * (_k - _psi / 2)
    LIMIT[_x] = (_ex, _in) if _x < 0 else (_in, _ex)      # from the left, from the right
    assert abs(LIMIT[_x][1] - LIMIT[_x][0] + _psi) < 1e-12
    for _d, _w in ((-1, LIMIT[_x][0]), (1, LIMIT[_x][1])):
        assert abs(slope(_x + _d * 2e-3) - _w) < 5e-3
    assert abs(potential(_x + 1e-3) - potential(_x - 1e-3)) < 2e-3
assert abs(potential(1e4) + _Q.sum() * math.log(1e4) / (2 * math.pi)) < 1e-3

PARTS = [np.concatenate([[-3.6], np.linspace(-3.5, -2.004, 40)]), np.linspace(-1.996, 1.996, 80), np.linspace(2.004, 3.6, 40)]
V = {x: potential(x) for x in (-2.0, 2.0)}

ALT = ("Two graphs on the line from -3.6 to 3.6. Left: the potential is continuous. It rises to a corner at x = -2, goes "
       "on more slowly to a maximum near x = 0 and bends down to a corner at x = 2, after which it falls fast. It is "
       "negative on most of the line. Right: the derivative. It rises from 0.4 to about 0.6 at x = -2, falls there by "
       "0.5, goes down slowly inside, falls by 1.5 at x = 2 and rises again outside. Open circles mark the limits.")


@figure("n24-layr-single", size=(FULL * 0.98, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def single(a, b):
    lo = min(potential(-3.6), potential(3.6))
    a.axes(-3.6, 3.6, lo, 0.35, xlabel="x_1", ylabel=r"S_0\psi", xticks=[], yticks=[-1], over=0.1, zero="")
    b.axes(-3.6, 3.6, -1.4, 0.8, xlabel="x_1", ylabel=r"\partial_1 S_0\psi", xticks=[], yticks=[-1], over=0.12, zero="")
    pts = [(x, potential(x)) for x in PARTS[0]] + [(-2, V[-2.0])] + [(x, potential(x)) for x in PARTS[1]]
    a.curve(pts + [(2, V[2.0])] + [(x, potential(x)) for x in PARTS[2]], color="series1", width=1.3)
    a.points([(x, v) for x, v in V.items()], color="series1", r=1.7)
    left, right = LIMIT[-2.0], LIMIT[2.0]
    for xs, start, end in ((PARTS[0], None, (-2, left[0])), (PARTS[1], (-2, left[1]), (2, right[0])),
                           (PARTS[2], (2, right[1]), None)):
        b.curve([p for p in [start] if p] + [(x, slope(x)) for x in xs] + [p for p in [end] if p], color="series1", width=1.3)
    for x in (-2, 2):
        b.segment((x, LIMIT[x][0]), (x, LIMIT[x][1]), color="muted", width=0.6, dash="dashed")
        b.points([(x, LIMIT[x][0]), (x, LIMIT[x][1])], color="series1", hollow=True, r=1.9)
        for c in (a, b):
            c.tick((x, 0), (1, 0))
            c.label((x, 0), str(x), pos="above" if c is a else "above right", size="scriptsize", gap=3)
