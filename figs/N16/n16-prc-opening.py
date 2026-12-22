"""N16, Chapter 2, fig:prc-opening. A picture of 124 x 124 pixels under the cat map, at the steps 0, 1, 2, 5, 10, 15.

The cat map sends the pixel (i, j) to (2i + j, i + j) modulo 124. The program draws a face from discs and triangles,
moves the pixels, and checks that each step is a permutation of the pixels, that the picture is back after 15 steps,
and that no earlier step gives the identity of the grid.
"""

import numpy as np
from mhb.figlib import FULL, figure, tint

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


def outline(a, rows):
    """One closed polygon with the area of the dark pixels in the rows: in each row up and down along the runs of dark pixels, back
    along the lower side of the row, and up the left side of the picture to the next row."""
    pts = []
    for y in rows:
        row = [0] + [int(v) for v in a[:, y]] + [0]
        up = [x for x in range(N) if row[x + 1] > row[x]]
        down = [x for x in range(1, N + 1) if row[x + 1] < row[x]]
        assert len(up) == len(down) and sum(q - p for p, q in zip(up, down)) == a[:, y].sum()
        pts.append((0, y))
        for p, q in zip(up, down):
            pts += [(p, y), (p, y + 1), (q, y + 1), (q, y)]
        pts.append((0, y))
    return pts + [(0, rows[-1] + 1)]


@figure("n16-prc-opening", size=(FULL * 0.95, 3.6), panels=6, cols=3, alt=ALT)
def opening(*canvases):
    for c, t in zip(canvases, STEPS):
        for y in range(0, N, 4):   # TeX cannot read a path of the whole picture in one line
            c.path(outline(pictures[t], range(y, y + 4)), color=None, closed=True, fill=tint("accent", 0.0))
        c.path([(0, 0), (N, 0), (N, N), (0, N)], closed=True, color="ink", width=0.4)
        c.label((N / 2, 0), f"step {t}", pos="below", math=False, size="footnotesize", gap=3)
