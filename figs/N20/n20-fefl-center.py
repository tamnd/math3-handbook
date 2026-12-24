"""N20, Chapter 9, fig:fefl-center. The projection from the center of a square to its boundary, for two positions of one short curve.

The program checks the lengths of the two images: less than twice the length of the curve in (a), and more than 7 times in (b).
"""

import numpy as np

from mhb.figlib import FULL, figure

SQUARE = [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)]
t = np.linspace(-1, 1, 401)
CURVE = np.stack([0.03 * (1 - t**2), 0.12 * t], axis=1)


def push(p):
    return p / (2 * np.abs(p).max(axis=1, keepdims=True))


def length(p):
    return np.hypot(*np.diff(p, axis=0).T).sum()


FAR, NEAR = CURVE + (0.29, 0.0), CURVE + (0.012, 0.0)
FAR_IMAGE, NEAR_IMAGE = push(FAR), push(NEAR)
assert np.allclose(np.abs(FAR_IMAGE).max(axis=1), 0.5) and np.allclose(np.abs(NEAR_IMAGE).max(axis=1), 0.5)
assert length(FAR_IMAGE) < 2 * length(CURVE) and length(NEAR_IMAGE) > 7 * length(CURVE)
assert 0.45 < length(NEAR_IMAGE) / 4 < 0.5


def drawn(p):
    """Every fourth point of an image, and the corners of the square that it passes."""
    out = [p[0]]
    for q in p[4::4]:
        if not np.isclose(q, out[-1]).any():
            out.append(np.sign(q + out[-1]) / 2)
        out.append(q)
    return np.array(out)


assert length(drawn(NEAR_IMAGE)) > length(NEAR_IMAGE) - 1e-9 and len(drawn(FAR_IMAGE)) == 101 and len(drawn(NEAR_IMAGE)) == 103
ALT = ("Two equal squares with a dot at the center. (a) A short curve near the right side. Rays from the center through its ends cut "
       "out a short thick piece of the right side. (b) The same curve next to the center. Its image is thick and covers the right "
       "side and almost half of the upper and the lower side.")


@figure("n20-fefl-center", size=(FULL * 0.95, 2.2), panels=2, share=True, ratios=[1, 1], alt=ALT)
def draw(one, two):
    for c, curve, image in ((one, FAR, FAR_IMAGE), (two, NEAR, NEAR_IMAGE)):
        c.path(SQUARE, closed=True, color="muted", width=0.8)
        for k in (0, 100, 200, 300, 400):
            c.segment((0, 0), image[k], color="muted", width=0.5, dash="dashed")
        c.path(drawn(image), color="series2", width=2.2)
        c.path(curve[::4], color="series1", width=1.6)
        c.point((0, 0), r=1.7)
    one.label((0.5, 0), r"\psi_\# T", pos="right", color="series2", gap=5)
    two.label((0.5, 0), r"\psi_\# T", pos="right", color="series2", gap=5)
    one.label(FAR[330], "T", pos="above", color="series1", gap=9)
    two.label((-0.02, 0.06), "T", pos="left", color="series1", gap=5)
