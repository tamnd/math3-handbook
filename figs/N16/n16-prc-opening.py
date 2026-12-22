"""N16, Chapter 2, fig:prc-opening. A picture of 124 x 124 pixels under the cat map, at the steps 0, 1, 2, 5, 10, 15.

The cat map sends the pixel (i, j) to (2i + j, i + j) modulo 124. The program draws a face from discs and triangles,
moves the pixels, and checks that each step is a permutation of the pixels, that the picture is back after 15 steps,
and that no earlier step gives the identity of the grid.
"""

import numpy as np
from mhb.figlib import FULL, figure

N = 124
STEPS = (0, 1, 2, 5, 10, 15)
ALT = ("Six square pictures. Step 0 is the face of a cat. Steps 1 and 2 are the face cut into slanted strips, steps 5 "
       "and 10 look like noise, and step 15 is the face of step 0 again.")

i, j = np.meshgrid(np.arange(N), np.arange(N), indexing="ij")


def disc(x, y, r):
    return (i - x) ** 2 + (j - y) ** 2 <= r * r


def triangle(p, q, r):
    s = [(b[0] - a[0]) * (j - a[1]) - (b[1] - a[1]) * (i - a[0]) for a, b in ((p, q), (q, r), (r, p))]
    return ((s[0] >= 0) & (s[1] >= 0) & (s[2] >= 0)) | ((s[0] <= 0) & (s[1] <= 0) & (s[2] <= 0))


face = disc(62, 54, 40) | triangle((24, 62), (30, 114), (62, 90)) | triangle((100, 62), (94, 114), (62, 90))
face &= ~(disc(46, 62, 8) | disc(78, 62, 8) | triangle((56, 46), (68, 46), (62, 38)))
face |= disc(46, 62, 3) | disc(78, 62, 3)
face &= ~((abs(j - 28) <= 1) & (abs(i - 62) <= 14))


def step(a):
    b = np.empty_like(a)
    seen = np.zeros((N, N), dtype=int)
    b[(2 * i + j) % N, (i + j) % N] = a
    np.add.at(seen, ((2 * i + j) % N, (i + j) % N), 1)
    assert (seen == 1).all()   # a permutation of the pixels
    return b


numbered = np.arange(N * N).reshape(N, N)
states, pictures, ids = numbered, [face], [numbered]
for t in range(1, 16):
    pictures.append(step(pictures[-1]))
    ids.append(step(ids[-1]))
    assert (ids[t] == numbered).all() == (t == 15)
assert (pictures[15] == face).all()
assert all(p.sum() == face.sum() for p in pictures)


@figure("n16-prc-opening", size=(FULL * 0.95, 3.5), backend="mpl", alt=ALT)
def opening(fig):
    axes = fig.subplots(2, 3)
    for ax, t in zip(axes.flat, STEPS):
        ax.imshow(1 - pictures[t].T.astype(float), cmap="gray", vmin=-0.15, vmax=1, origin="lower",
                  interpolation="nearest")
        ax.set_xticks([])
        ax.set_yticks([])
        for s in ax.spines.values():
            s.set_visible(True)
        ax.set_xlabel(f"step {t}")
