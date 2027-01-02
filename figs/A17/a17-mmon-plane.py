"""A17, Chapter 8, fig:mmon-plane. The square root maps the upper half plane into itself.

Left: the horizontal lines Im z = 0.5, 1, 1.5 for -2.5 <= Re z <= 2.5 and the vertical lines Re z = -2, -1, 0, 1, 2
for 0 < Im z <= 2. Right: their images under the branch of sqrt z with Re sqrt z > 0. The method: the program computes
the images with numpy (np.sqrt of a complex array is this branch for Im z > 0), checks that every image point has
Re w > 0 and Im w > 0 and that w^2 = z, and checks the Pick property Im sqrt z > 0 of @eq:mmon-pick on a random
sample of 10000 points of the upper half plane. It checks that z^2 fails the property at z = -1 + i, where
z^2 = -2i.
"""

import numpy as np

from mhb.figlib import figure, style

RNG = np.random.default_rng(3)
HS = [0.5, 1.0, 1.5]
VS = [-2.0, -1.0, 0.0, 1.0, 2.0]
X = np.linspace(-2.5, 2.5, 301)
Y = np.linspace(1e-4, 2.0, 301)
HLINES = [X + 1j * h for h in HS]
VLINES = [v + 1j * Y for v in VS]
IMG = [np.sqrt(z) for z in HLINES + VLINES]
for z, w in zip(HLINES + VLINES, IMG):
    assert np.all(w.real > 0) and np.all(w.imag > 0) and np.allclose(w * w, z)
Z = RNG.uniform(-50, 50, 10000) + 1j * RNG.uniform(1e-6, 50, 10000)
assert np.all(np.sqrt(Z).imag > 0)
assert np.isclose((-1 + 1j) ** 2, -2j)
RMAX = max(np.max(w.real) for w in IMG)
IMAX = max(np.max(w.imag) for w in IMG)
assert RMAX < 1.9 and IMAX < 1.9

ALT = ("Two panels. Left: the upper half plane with three horizontal lines at heights 0.5, 1 and 1.5 and five "
       "vertical lines at -2, -1, 0, 1 and 2. Right: their images under the square root, a curved grid in the "
       "quarter plane where both the real and the imaginary part are positive. The images of the horizontal lines "
       "are arcs of hyperbolas that run from near the imaginary axis to near the real axis; the images of the "
       "vertical lines start on the two axes and on the diagonal.")


def draw(cv, hl, vl, lim, xlab, ylab, ticks):
    cv.axes(lim[0], lim[1], 0, lim[2], xlabel=xlab, ylabel=ylab, xticks=ticks[0], yticks=ticks[1],
            origin=(0, 0), over=0.25)
    for z in hl:
        cv.curve(np.stack([z.real, z.imag], axis=1), color="series1", width=style.VECTOR)
    for z in vl:
        cv.curve(np.stack([z.real, z.imag], axis=1), color="series2", width=style.VECTOR)


@figure("a17-mmon-plane", size=(5.3, 2.2), panels=2, share=False, ratios=(1.55, 1), alt=ALT)
def plane(a, b):
    draw(a, HLINES, VLINES, (-2.5, 2.5, 2.0), r"\operatorname{Re} z", r"\operatorname{Im} z",
         ([-2, -1, 1, 2], []))
    a.caption = r"$z$ in the upper half plane"
    draw(b, IMG[:3], IMG[3:], (0, 1.9, 1.9), r"\operatorname{Re} w", r"\operatorname{Im} w", ([1], [1]))
    b.caption = r"$w = \sqrt z$"
