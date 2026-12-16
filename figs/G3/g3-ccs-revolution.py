"""G3, Chapter 12, fig:ccs-revolution.

Top: the surfaces of revolution with K = 1 of thm:ccs-revolution, phi = C cos s with C = 1 (the sphere), C = 0.7 (a
spindle, |s| < pi/2) and C = 1.5 (a bulge, |sin s| <= 1/C). Bottom: the surfaces with K = -1, phi = cosh s on
|s| <= arsinh 1 (the hyperboloid type), phi = 0.5 sinh s on 0 < s <= arcosh 2 (the conic type) and phi = e^(-s) on
0 <= s <= 3 (the pseudosphere). The height is psi(s) of eq:ccs-height, found by the trapezoid rule on a fine grid.

The method: the program checks on each profile that phi'^2 + psi'^2 = 1 and that -phi''/phi = K by differences, and
the end values: radius sqrt(C^2 - 1) at the ends of the bulge and sqrt(C^2 + 1) at the ends of the hyperboloid type.
"""

import math

import numpy as np

from g3kit import Scene
from mhb.figlib import FULL, figure

N = 6000


def profile(f, df, s0, s1):
    """The arrays s, phi, psi of the profile phi = f(s) with psi(s0) = 0 and psi' = sqrt(1 - phi'^2)."""
    s = np.linspace(s0, s1, N + 1)
    w = np.sqrt(np.clip(1 - df(s) ** 2, 0, None))
    psi = np.concatenate([[0.0], np.cumsum((w[1:] + w[:-1]) / 2 * np.diff(s))])
    return s, f(s), psi


def check(s, p, z, K):
    h = s[1] - s[0]
    dp, dz = np.gradient(p, h), np.gradient(z, h)
    assert np.abs(dp[5:-5] ** 2 + dz[5:-5] ** 2 - 1).max() < 1e-4
    d2 = (p[2:] - 2 * p[1:-1] + p[:-2]) / h ** 2
    assert np.abs(-d2[5:-5] / p[6:-6] - K).max() < 1e-4


def cos_prof(C):
    s1 = math.pi / 2 if C <= 1 else math.asin(1 / C)
    return profile(lambda s: C * np.cos(s), lambda s: -C * np.sin(s), -s1 + 1e-9, s1 - 1e-9)


SHAPES = [
    (cos_prof(1.0), 1), (cos_prof(0.7), 1), (cos_prof(1.5), 1),
    (profile(np.cosh, np.sinh, -math.asinh(1), math.asinh(1)), -1),
    (profile(lambda s: 0.5 * np.sinh(s), lambda s: 0.5 * np.cosh(s), 1e-9, math.acosh(2)), -1),
    (profile(lambda s: np.exp(-s), lambda s: -np.exp(-s), 0, 3), -1),
]
for (s, p, z), K in SHAPES:
    check(s, p, z, K)
assert abs(SHAPES[2][0][1][0] - math.sqrt(1.5 ** 2 - 1)) < 1e-6
assert abs(SHAPES[3][0][1][0] - math.sqrt(2)) < 1e-6 and abs(SHAPES[3][0][1][-1] - math.sqrt(2)) < 1e-6
ALT = ("Six surfaces of revolution about vertical axes, in two rows. Top row: a sphere; a spindle, narrower than the "
       "sphere, with a pointed tip at the top and the bottom; a bulge, a wide barrel cut off flat at the top and the "
       "bottom. Bottom row: a spool, narrowest at its middle; a shape that comes to a point at the bottom and "
       "widens upward to a flat rim; the pseudosphere, a horn with a wide rim at the bottom that narrows to a spike.")


@figure("g3-ccs-revolution", size=(FULL, 3.4), panels=6, cols=3, share=True, view=(-60, 18), alt=ALT)
def revolution(*cs):
    for ax, ((s, p, z), K) in zip(cs, SHAPES):
        idx = np.linspace(0, N, 31).astype(int)
        th = np.linspace(0, 2 * math.pi, 49)
        zc = z[idx] - (z[-1] + z[0]) / 2
        P = np.array([[[p[i] * math.cos(t), p[i] * math.sin(t), zz] for t in th] for i, zz in zip(idx, zc)])
        sc = Scene(ax)
        sc.surface(P, color="accent" if K > 0 else "muted", edge="muted", width=0.03,
                   k=(0.3, 0.85) if K > 0 else (0.5, 0.95))
        sc.draw()
