"""N16, Chapter 2, fig:prc-opening. A picture of 124 x 124 pixels under the cat map, at the steps 0, 1, 2, 5, 10, 15.

The cat map sends the pixel (i, j) to (2i + j, i + j) modulo 124. The program draws a face from discs and triangles,
moves the pixels, and checks that each step is a permutation of the pixels, that the picture is back after 15 steps,
and that no earlier step gives the identity of the grid.
"""

import numpy as np
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import CM, FILL

N = 124
WIDTH, HEIGHT = FULL * 0.95, 3.6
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


def runs(a):
    """The dark pixels as strokes: (p, q, k) for a run from p to q in the row or column k, and True for rows. The
    direction with fewer runs keeps the file small."""
    found = []
    for lines in (a.T, a):
        out = []
        for k, line in enumerate(lines):
            d = np.diff(np.concatenate(([0], line.astype(int), [0])))
            out += [(p, q, k) for p, q in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1))]
        assert sum(q - p for p, q, _ in out) == a.sum()
        found.append(out)
    return min(found, key=len), len(found[0]) <= len(found[1])


W, H = (WIDTH - 2 * 0.2) / 3, (HEIGHT - 0.12 - 0.24) / 2 - 0.24   # inches: the room that figlib gives to one panel


def pixels(c, a):
    """All strokes of a picture in a few paths, with ten pixels as the unit, which makes the numbers
    in the SVG short. The frame and the label fix the scale."""
    s = c.scale_for(W, H)[0]
    x0, y0 = W * CM / 2 - N * s / 2, c.used(W, H, (s, s))[1] * CM - N * s
    strokes, rows = runs(a)
    canvas = f"shift={{({x0:.4f},{y0:.4f})}},scale={s * 720 / 2.54:.4f}"
    code = [f"\\begin{{scope}}[transform canvas={{{canvas}}},x=0.1bp,y=0.1bp]"]
    for m in range(0, len(strokes), 400):
        code.append("\\draw[accent,line width=0.104bp]")
        for p, q, k in strokes[m:m + 400]:
            code.append(f"({p},{k + 0.5})--({q},{k + 0.5})" if rows else f"({k + 0.5},{p})--({k + 0.5},{q})")
        code.append(";")
    c.raw("\n".join(code + ["\\end{scope}"]), layer=FILL)


@figure("n16-prc-opening", size=(WIDTH, HEIGHT), panels=6, cols=3, alt=ALT)
def opening(*canvases):
    for c, t in zip(canvases, STEPS):
        c.path([(0, 0), (N, 0), (N, N), (0, N)], closed=True, color="ink", width=0.4)
        c.label((N / 2, 0), f"step {t}", pos="below", math=False, size="footnotesize", gap=3)
        pixels(c, pictures[t])
