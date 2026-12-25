"""N11, Chapter 10, fig:eks-walk. Random walks on a grid for the matrices I and [[3, 2], [2, 3]], from the center of a disk.

The step along +-e has the probability w_e / (2 sum w), with the weights of fig:eks-stencil. The program checks that the
mean of (step)(step)^T is a multiple of the matrix.
"""

import random

from mhb.figlib import FULL, figure

CASES = (((1, 0, 1), {(1, 0): 1, (0, 1): 1}, 4), ((3, 2, 3), {(1, 0): 1, (0, 1): 1, (1, 1): 2}, 11))
R = 30


def path(weights, rng):
    steps = [(s * e[0], s * e[1]) for e in weights for s in (1, -1)]
    p = [w for w in weights.values() for _ in (1, -1)]
    x, y, out = 0, 0, [(0.0, 0.0)]
    while x * x + y * y < R * R:
        a, b = rng.choices(steps, p)[0]
        x, y = x + a, y + b
        out.append((x / R, y / R))
    return out


for (A11, A12, A22), W, _ in CASES:
    S = 2 * sum(W.values())
    M = [sum(2 * w * a * b for e, w in W.items() for a, b in [(e[i], e[j])]) / S for i, j in ((0, 0), (0, 1), (1, 1))]
    assert max(abs(m * S / 2 - a) for m, a in zip(M, (A11, A12, A22))) < 1e-12

ALT = ("Two disks, each with three irregular paths from the center to the circle. (a) The paths wander in all directions. "
       "(b) The paths stretch along the diagonal from the lower left to the upper right.")


@figure("n11-eks-walk", size=(FULL * 0.9, 2.4), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    for c, (_, weights, seed) in zip((one, two), CASES):
        rng = random.Random(seed)
        c.view(-1.06, 1.06, -1.06, 1.06)
        c.circle((0, 0), 1, color="ink", width=1.0)
        for colour in ("muted", "ink", "accent"):
            pts = path(weights, rng)
            c.path(pts, color=colour, width=0.6)
            c.point(pts[-1], color=colour, r=2)
        c.point((0, 0), color="ink", r=2)
