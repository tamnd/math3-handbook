"""A9, Chapter 1, fig:lalg-adjoint. The adjoint representation of sl_2 in the basis e, h, f.

Each panel shows one of the matrices ad e, ad h, ad f (columns: the images of e, h, f) above the line of f, h, e,
with arrows for what the map does: ad e sends f to h and h to -2e, one step to the right; ad f sends e to -h and h
to 2f, one step to the left; ad h scales f, h, e by -2, 0, 2. The program computes the matrices from the 2 x 2
matrices, and checks ad e ad f - ad f ad e = ad h.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

E = np.array([[0, 1], [0, 0]])
H = np.array([[1, 0], [0, -1]])
F = np.array([[0, 0], [1, 0]])
BASIS = [E, H, F]


def coords(m):
    """Coordinates of a trace-zero matrix in the basis e, h, f."""
    return [m[0, 1], m[0, 0], m[1, 0]]


def ad(x):
    return np.array([coords(x @ b - b @ x) for b in BASIS]).T


ADE, ADH, ADF = ad(E), ad(H), ad(F)
assert (ADE == [[0, -2, 0], [0, 0, 1], [0, 0, 0]]).all()
assert (ADH == np.diag([2, 0, -2])).all()
assert (ADF == [[0, 0, 0], [-1, 0, 0], [0, 2, 0]]).all()
assert (ADE @ ADF - ADF @ ADE == ADH).all()

ALT = ("Three panels. Each shows a 3 by 3 matrix above three dots f, h, e on a line. Under ad e, arrows go from f to "
       "h, marked 1, and from h to e, marked -2. Under ad h, the dots f, h, e carry the factors -2, 0 and 2. Under "
       "ad f, arrows go from e to h, marked -1, and from h to f, marked 2.")

XF, XH, XE = 0.0, 1.0, 2.0


def matrix(c, m, title):
    s = 0.32
    x0, y0 = 1.0 - 1.5 * s, 0.75
    for i in range(3):
        for j in range(3):
            x, y = x0 + j * s, y0 + (2 - i) * s
            fill = tint("accent", 0.7) if m[i, j] else "white"
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color="muted", width=0.4)
            c.label((x + s / 2, y + s / 2), str(m[i, j]), pos="center", size="scriptsize")
    c.label((1.0, y0 + 3 * s), title, pos="above", size="footnotesize")
    c.segment((-0.2, 0), (2.2, 0), color="muted", width=0.5)
    for x, n in ((XF, "f"), (XH, "h"), (XE, "e")):
        c.point((x, 0))
        c.label((x, 0), n, pos="below")


@figure("a9-lalg-adjoint", size=(FULL, 2.1), panels=3, alt=ALT)
def adjoint(a, b, c):
    matrix(a, ADE, r"\operatorname{ad} e")
    a.path([(XF, 0.08), (0.5, 0.35), (XH, 0.08)], color="accent", arrow="->", smooth=True)
    a.label((0.5, 0.35), "1", pos="above", size="footnotesize")
    a.path([(XH, 0.08), (1.5, 0.35), (XE, 0.08)], color="accent", arrow="->", smooth=True)
    a.label((1.5, 0.35), "-2", pos="above", size="footnotesize")
    matrix(b, ADH, r"\operatorname{ad} h")
    for x, v in ((XF, -2), (XH, 0), (XE, 2)):
        b.label((x, 0.1), r"\times" + f" ({v})" if v < 0 else r"\times " + str(v), pos="above", size="footnotesize",
                color="accent")
    matrix(c, ADF, r"\operatorname{ad} f")
    c.path([(XE, 0.08), (1.5, 0.35), (XH, 0.08)], color="accent", arrow="->", smooth=True)
    c.label((1.5, 0.35), "-1", pos="above", size="footnotesize")
    c.path([(XH, 0.08), (0.5, 0.35), (XF, 0.08)], color="accent", arrow="->", smooth=True)
    c.label((0.5, 0.35), "2", pos="above", size="footnotesize")
