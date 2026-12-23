"""N20, Chapter 4, fig:rcfb-projection. The length of the projection of the stages 1 to 4 of the four-corner set.

The projection of a stage is a union of intervals of the length 4^-k (cos + sin). The program checks the values 2^-k at 0,
sqrt(2) (3/4)^k at 45 degrees and 3/sqrt(5) at arctan 2, and the symmetry about 45 degrees.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def length(k, a):
    c, s = math.cos(a), math.sin(a)
    d = np.zeros(1)
    for _ in range(k):
        d = np.concatenate([d / 4, (d + 3) / 4])
    left = np.sort(np.add.outer(c * d, s * d).ravel())
    w = 4.0 ** -k * (c + s)
    end = np.concatenate([[-1.0], left[:-1] + w])
    return float(np.sum(left + w - np.maximum(left, end)))


for k in range(1, 5):
    assert math.isclose(length(k, 0.0), 2.0 ** -k)
    assert math.isclose(length(k, math.pi / 4), math.sqrt(2) * 0.75 ** k)
    for a in (math.atan(2), math.atan(0.5)):
        assert math.isclose(length(k, a), 3 / math.sqrt(5))
    for a in np.linspace(0, math.pi / 4, 40):
        assert math.isclose(length(k, a), length(k, math.pi / 2 - a))
GRID = sorted(set(np.linspace(0, math.pi / 2, 541)) | {math.atan(2), math.atan(0.5)})
for k in range(1, 4):
    assert all(length(k + 1, a) <= length(k, a) + 1e-12 for a in GRID)
ALT = ("Four curves over the angle from 0 to 90 degrees, one for each stage. Each has a dip at 45 degrees, and all four meet at "
       "their highest points near 26.6 and 63.4 degrees. The curves of later stages lie lower and have more dips.")


@figure("n20-rcfb-projection", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def draw(c):
    top = 3 / math.sqrt(5)
    c.axes(0, 90, 0, 1.5, xlabel=r"\theta", ylabel="", xticks=[45, 63.435, 90],
           xticklabels=[r"45^\circ", r"\arctan 2", r"90^\circ"], yticks=[0.5, 1], zero="0", over=0.06)
    c.helper((math.degrees(math.atan(2)), 0), (math.degrees(math.atan(2)), top))
    for k in range(1, 5):
        c.path([(math.degrees(a), length(k, a)) for a in GRID], color=f"series{k}", width=1.1)
        if k < 4:
            c.label((90, length(k, 0.0)), str(k), pos="right", color=f"series{k}", gap=3)
    c.label((45, length(4, math.pi / 4)), "4", pos="below", color="series4", gap=3)
    c.point((math.degrees(math.atan(2)), top), r=2.0)
    c.label((math.degrees(math.atan(2)), top), r"3/\sqrt5", pos="above right")
