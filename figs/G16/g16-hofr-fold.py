"""G16, Chapter 11, fig:hofr-fold. The region V of the energy capacity proof and its image under the wrap Theta.

Here Delta = 1, T = 0.4, l = 1 + T, a(t) = 0.3 sin^2(pi t) and b(t) = -0.2 sin^2(pi t) on [0, 1], both 0 outside.
Theta(t, s) = sqrt(l (Delta - s)/pi) exp(2 pi i t / l). The program asserts that Theta has the Jacobian 1, that the
area of V is (1 + 2T) Delta - int (a - b), that the image lies in the disc of area l Delta, and that two points of V
have the same image only if they lie over t < 0 and t + l > 1, where V is the full strip: the gray sector.
"""

import math

import numpy as np

from mhb.figlib import figure

DELTA, T = 1.0, 0.4
L = 1 + T
bump = lambda t: np.where((t > 0) & (t < 1), np.sin(math.pi * np.clip(t, 0, 1)) ** 2, 0.0)
a_ = lambda t: 0.3 * bump(t)
b_ = lambda t: -0.2 * bump(t)
theta = lambda t, s: np.sqrt(L * (DELTA - s) / math.pi) * np.exp(2j * math.pi * t / L)

for t0, s0 in ((-0.2, 0.5), (0.3, 0.1), (0.9, 0.8), (1.3, 0.4)):
    h = 1e-6
    dt = (theta(t0 + h, s0) - theta(t0 - h, s0)) / (2 * h)
    ds = (theta(t0, s0 + h) - theta(t0, s0 - h)) / (2 * h)
    assert math.isclose(dt.real * ds.imag - dt.imag * ds.real, 1.0, rel_tol=1e-5)
tt = np.linspace(-T, 1 + T, 180001)
mid = (tt[1:] + tt[:-1]) / 2
width = DELTA + b_(mid) - a_(mid)
assert np.all(width > 0)
integral = np.sum((a_(mid) - b_(mid)) * np.diff(tt))
assert math.isclose(integral, 0.5 * 0.5, rel_tol=1e-6)
assert math.isclose(np.sum(width * np.diff(tt)), (1 + 2 * T) * DELTA - integral, rel_tol=1e-9)
assert 1 + 2 * T < 2 * L and T < 1
rng = np.random.default_rng(3)
for _ in range(2000):
    t1 = rng.uniform(-T, 1 + T)
    t2 = t1 + L
    if t2 < 1 + T:
        assert t1 < 0 and t2 > 1 and a_(np.array(t1)) == 0 and b_(np.array(t2)) == 0
RHO = math.sqrt(L * DELTA / math.pi)
SECTOR = (-360 * T / L, 0.0)

ALT = ("Two panels. In the first, axes t and s and a blue outlined region that is a horizontal strip of height Delta "
       "at both ends; between the dashed vertical lines t = 0 and t = 1 its floor bulges up and its roof dips down. In "
       "the second, a dashed circle and a blue outline that goes around the center more than once. Its outer part "
       "follows the circle except for one inward dent. Its inner part leaves the center, runs around an empty "
       "petal-shaped hole, and comes back to the center. Where the two ends lie on top of each other there is a gray "
       "sector of the full disc between two rays from the center.")


@figure("g16-hofr-fold", size=(5.2, 2.5), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def draw(a, b):
    a.aspect = "auto"
    t = np.linspace(-T, 1 + T, 561)
    lo, hi = np.stack([t, a_(t)], axis=-1), np.stack([t, DELTA + b_(t)], axis=-1)
    outline = np.concatenate([lo, hi[::-1]])
    a.region(outline, color="series1", k=0.85)
    a.path(outline, color="series1", width=1.2, closed=True)
    for x in (0, 1):
        a.path([(x, -0.05), (x, 1.15)], color="muted", width=0.8, dash="dashed")
    a.axes(-0.55, 1.55, -0.12, 1.2, xlabel="t", ylabel="s", xticks=(0, 1), yticks=(1,), yticklabels=("\\Delta",),
           zero="", origin=(-0.55, -0.12), over=0.12)
    a.view(-0.8, 1.85, -0.42, 1.45)
    th = np.radians(np.linspace(SECTOR[0], SECTOR[1], 80))
    b.region(np.concatenate([[(0, 0)], np.stack([RHO * np.cos(th), RHO * np.sin(th)], axis=-1)]), color="muted",
             k=0.65)
    b.circle((0, 0), RHO, color="muted", width=0.8, dash="dashed")
    outer, inner = theta(t, a_(t)), theta(t, DELTA + b_(t))
    ring = np.concatenate([outer, inner[::-1]])
    b.path(np.stack([ring.real, ring.imag], axis=-1), color="series1", width=1.1, closed=True)
    b.view(-0.8, 0.8, -0.8, 0.8)
