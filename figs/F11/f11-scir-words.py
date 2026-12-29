"""F11, Chapter 8, fig:scir-words. Two walks on the floors of the universal cover.

Two plots side by side. In each, the horizontal axis counts the letters read so far and the vertical axis is the
floor. On the left is the walk of the word loop^-1 loop^-1 loop loop^-1 loop of ex:scir-word-walk. On the right is
the walk of loop^3 . loop^-5 . loop of the opening, read letter by letter. The program computes both walks from
the lists of exponents, checks that both end on floor -1, and checks the walks against the lists in the text.
"""

import numpy as np

from mhb.figlib import figure


def walk(exps):
    out = [0]
    for e in exps:
        s = 1 if e > 0 else -1
        for _ in range(abs(e)):
            out.append(out[-1] + s)
    return out


LEFT = walk([-1, -1, 1, -1, 1])
RIGHT = walk([3, -5, 1])
assert LEFT == [0, -1, -2, -1, -2, -1]
assert RIGHT == [0, 1, 2, 3, 2, 1, 0, -1, -2, -1]
W, H = 5.0, 2.4
DX, DY = 0.22, 0.3                   # the length of one letter and the height of one floor
OL = np.array([0.45, 1.05])          # the origin of the left plot
OR = np.array([2.35, 1.05])          # the origin of the right plot
assert OL[0] + DX * (len(LEFT) - 1) + 0.5 < OR[0]
assert OR[0] + DX * (len(RIGHT) - 1) + 0.3 < W
assert OL[1] + 3 * DY < H - 0.15 and OL[1] - 2 * DY > 0.25

ALT = ("Two step plots of a walk on the floors. The left walk goes 0, minus 1, minus 2, minus 1, minus 2, minus 1. "
       "The right walk goes up to 3, down to minus 2 and up to minus 1. Both end on floor minus 1.")


def plot(c, o, w):
    n = len(w) - 1
    for k in range(-2, 4):
        y = o[1] + k * DY
        c.path([(o[0], y), (o[0] + n * DX, y)], color="light", width=0.4)
        c.label((o[0] - 0.04, y), str(k), pos="left", size="scriptsize")
    c.path([(o[0], o[1] - 2 * DY - 0.05), (o[0], o[1] + 3 * DY + 0.05)], color="muted", width=0.5)
    pts = [(o[0] + i * DX, o[1] + v * DY) for i, v in enumerate(w)]
    c.path(pts, color="accent", width=1.2)
    for p in pts:
        c.point(p, r=1.4)
    c.point(pts[-1], r=2.0)


@figure("f11-scir-words", size=(W, H), alt=ALT)
def words(c):
    c.view(0, W, 0, H)
    plot(c, OL, LEFT)
    plot(c, OR, RIGHT)
    c.label((OL[0] + DX * (len(LEFT) - 1) / 2, OL[1] - 2 * DY - 0.12),
            r"\mathrm{loop}^{-1} \bullet \mathrm{loop}^{-1} \bullet \mathrm{loop} \bullet \mathrm{loop}^{-1}"
            r" \bullet \mathrm{loop}", pos="below",
            size="scriptsize")
    c.label((OR[0] + DX * (len(RIGHT) - 1) / 2, OR[1] - 2 * DY - 0.12),
            r"\mathrm{loop}^{3} \bullet \mathrm{loop}^{-5} \bullet \mathrm{loop}", pos="below", size="scriptsize")
