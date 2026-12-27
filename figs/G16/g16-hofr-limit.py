"""G16, Chapter 11, fig:hofr-limit. The shear (q, p) -> (q + sin(kp)/k, p) and the entry cos(kp) of its derivative.

The program asserts that the shear keeps the area (its derivative has the determinant 1), that it moves each point by at
most 1/k, and that the entry cos(kp) takes the values 1 and -1 on the drawn interval for both k.
"""

import math

import numpy as np

from mhb.figlib import figure

K = 12
p = np.linspace(-math.pi / 2, math.pi / 2, 721)
shift = np.sin(K * p) / K
LINES = np.linspace(-1, 1, 11)
jac = lambda q, p, k: np.array([[1.0, math.cos(k * p)], [0.0, 1.0]])
assert all(math.isclose(np.linalg.det(jac(0.3, t, K)), 1.0) for t in p[::40])
assert np.abs(shift).max() <= 1 / K + 1e-12 and math.isclose(np.abs(shift).max(), 1 / K, rel_tol=1e-4)
for k in (4, K):
    c = np.cos(k * p)
    assert math.isclose(c.max(), 1.0, abs_tol=1e-6) and math.isclose(c.min(), -1.0, abs_tol=1e-6)

ALT = ("Two panels. In the first, eleven blue vertical wavy curves, equally spaced. Each one wiggles a little about a "
       "vertical line, with six short waves on the drawn height. In the second, two curves on the same axes between "
       "the heights -1 and 1: a dashed curve with two slow waves and a solid orange curve with six fast waves.")


@figure("g16-hofr-limit", size=(5.0, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    a.axes(-1.25, 1.25, -1.6, 1.6, xlabel="q", ylabel="p", xticks=(), yticks=(), zero="", over=0.2)
    for c in LINES:
        a.path(np.stack([c + shift, p], axis=-1), color="series1", width=0.9)
    a.view(-1.5, 1.7, -1.75, 2.0)
    b.axes(0, 3.2, -1.15, 1.15, xlabel="p", ylabel="\\cos kp", xticks=(1, 2, 3), yticks=(-1, 0, 1), zero="",
           origin=(0, -1.15), over=0.2)
    t = np.linspace(0, 3.2, 801)
    b.path(np.stack([t, np.cos(4 * t)], axis=-1), color="muted", width=1.0, dash="dashed")
    b.path(np.stack([t, np.cos(K * t)], axis=-1), color="series2", width=1.2)
    b.view(-0.4, 3.75, -1.5, 1.65)
