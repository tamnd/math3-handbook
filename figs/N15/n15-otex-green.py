"""N15, Chapter 12, fig:otex-green. Level lines of Green's function of the annulus 0.1 < |z| < 1.

The program uses the formula eq:otex-annulus-green. It checks that the function is 0 on both circles, follows each
level line with a correction by Newton's method, and checks that the lines close.
"""

import numpy as np

from mhb.figlib import figure

r = 0.1
q = r * r
a0 = np.sqrt(r)


def prod(x):
    v = 1 - x
    for k in range(1, 12):
        v = v * (1 - q ** k * x) * (1 - q ** k / x)
    return v


def green(z):
    return (np.log(np.abs(prod(z / a0) / prod(a0 * z))) + np.log(a0)
            - np.log(a0) / np.log(r) * np.log(np.abs(z)))


W = np.exp(1j * np.linspace(0, 2 * np.pi, 50))
assert np.allclose(green(W), 0) and np.allclose(green(r * W), 0)
near = green(a0 + 1e-7) - np.log(1e-7)
assert np.isclose(np.exp(near), 2.15564, atol=1e-4)


def grad(z, h=1e-6):
    return (green(z + h) - green(z - h) + 1j * (green(z + 1j * h) - green(z - 1j * h))) / (2 * h)


def root(c, lo, hi):
    """The point of the positive real axis between lo and hi with the value c."""
    for _ in range(80):
        mid = (lo + hi) / 2
        if (green(lo) - c) * (green(mid) - c) > 0:
            lo = mid
        else:
            hi = mid
    return lo


def line(c, start):
    """The level line of the value c from the real point start, until it comes back to the real axis on the same side."""
    z, pts = complex(start), [complex(start)]
    for n in range(20000):
        g = grad(z)
        step = 0.006 * min(1, abs(z - a0) * 3, abs(z) * 3)
        w = z + 1j * g / abs(g) * step
        for _ in range(4):
            g = grad(w)
            w -= (green(w) - c) * g / abs(g) ** 2
        z = w
        pts.append(z)
        if n > 5 and abs(z - start) < step * 0.8:
            break
    assert abs(z - start) < 0.006 and np.allclose(green(np.array(pts)), c, atol=1e-8)
    pts = pts[::4]
    return np.column_stack([np.real(pts), np.imag(pts)])


LEVELS = [-2, -1, -0.5, -0.2, -0.1]
LINES = [line(c, root(c, a0 + 1e-9, 1)) for c in LEVELS]
saddle = green(complex(-a0))
assert -0.1 < saddle < -0.03
TWO = [line(-0.03, root(-0.03, a0 + 1e-9, 1)), line(-0.03, root(-0.03, r, a0 - 1e-9))]
assert np.hypot(*TWO[0].T).min() > a0 and np.hypot(*TWO[1].T).max() < a0

ALT = ("An annulus, shaded, with a small hole in the middle and a dot, the pole, to the right of the hole. Closed curves "
       "go around the dot. The inner ones, for the values -2 and -1, are almost circles. The curves for -0.5, -0.2 and "
       "-0.1 are longer and bend around the hole. For the value -0.03 there are two curves, one near the outer circle "
       "and one near the hole.")


@figure("n15-otex-green", size=(3.2, 3.15), alt=ALT)
def draw(a):
    a.view(-1.06, 1.06, -1.04, 1.04)
    a.circle((0, 0), 1, color="ink", width=1.0, fill="accent!12", layer=1)
    a.circle((0, 0), r, color="ink", width=1.0, fill="white", layer=1.2)
    for p in LINES:
        a.path(p, color="accent", width=0.8, closed=True)
    for p in TWO:
        a.path(p, color="muted", width=0.8, closed=True, dash="dashed")
    a.point((a0, 0), r=1.8)
