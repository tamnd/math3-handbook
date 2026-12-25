"""A2, Chapter 1, fig:fld-c-over-r. The complex numbers as a vector space over R, with the basis 1, i.

Panel (a): z = 3 + 2i is the combination 3 * 1 + 2 * i, so its coordinates in the basis 1, i are (3, 2). Panel (b):
multiplication by w = 1 + i is a map of C that is linear over R; it sends 1 to 1 + i and i to -1 + i, so its matrix
in the basis 1, i is [[1, -1], [1, 1]], and it maps the unit square to a square turned by 45 degrees and stretched by
sqrt 2. The program checks the matrix against complex multiplication.
"""

import numpy as np

from mhb.figlib import FILL, FULL, figure, style, tint

Z = 3 + 2j
W = 1 + 1j
MAT = np.array([[W.real, -W.imag], [W.imag, W.real]])
for u in (1, 1j, 2 - 3j, Z):
    v = MAT @ np.array([u.real, u.imag])
    assert np.allclose(v, [(W * u).real, (W * u).imag])
assert np.allclose(MAT, [[1, -1], [1, 1]])

ALT = ("Two panels of the complex plane. Left: the arrows 1 and i from 0, and the point z = 3 + 2i reached by three "
       "steps of 1 and two steps of i. Right: the unit square with corners 0, 1, 1 + i and i, and its image under "
       "multiplication by 1 + i, a square with corners 0, 1 + i, 2i and -1 + i.")


@figure("a2-fld-c-over-r", size=(FULL, 2.0), panels=2, alt=ALT)
def c_over_r(a, b):
    a.axes(-0.5, 3.6, -0.5, 2.6, xlabel=r"\mathrm{Re}", ylabel=r"\mathrm{Im}", xticks=(2, 3), yticks=(2,))
    a.arrow((0, 0), (1, 0), color="accent", width=style.CURVE, label="1", pos="below")
    a.arrow((0, 0), (0, 1), color="accent", width=style.CURVE, label="i", pos="right")
    a.segment((0, 0), (3, 0), color="muted", width=style.CTRL, dash="dashed")
    a.segment((3, 0), (3, 2), color="muted", width=style.CTRL, dash="dashed")
    a.point((3, 2), label=r"z = 3\cdot 1 + 2\cdot i", pos="above left")
    a.caption = "coordinates $(3, 2)$"
    b.axes(-1.6, 1.6, -0.5, 2.3, xlabel=r"\mathrm{Re}", ylabel=r"\mathrm{Im}", xticks=(-1, 1), yticks=())
    img = [MAT @ np.array(p) for p in [(0, 0), (1, 0), (1, 1), (0, 1)]]
    b.path(img, closed=True, color=None, fill=tint("accent", 0.85), layer=FILL)
    b.path(img, closed=True, color="accent", width=style.CURVE)
    b.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=0.6, dash="dashed")
    b.label((1, 0.5), "1", pos="right", size="footnotesize")
    b.label(img[1], "1 + i", pos="right", size="footnotesize")
    b.label(img[3], "-1 + i", pos="left", size="footnotesize")
    b.label(img[2], "2i", pos="right", size="footnotesize")
    b.caption = "multiplication by $1 + i$"
