"""A6, Chapter 2, fig:exsq-index. The kernel and the cokernel of two maps, and their index.

Left: multiplication by 3 on Z, on a window: the kernel is 0 and the image is 3Z, so the cokernel Z/3 has order 3 and
the index is 3 / 1 = 3. Right: multiplication by 2 on Z/6: the kernel is {0, 3} and the image is {0, 2, 4}, so the
cokernel has order 2 and the index is 2 / 2 = 1, as for every endomorphism of a finite module. The program computes
the kernels, images and indices.
"""

from mhb.figlib import figure

TOP = range(-2, 3)
BOT = range(-6, 7)
assert [n for n in TOP if 3 * n == 0] == [0]
IMG = {3 * n for n in TOP}
assert IMG == {m for m in BOT if m % 3 == 0}
KER6 = [x for x in range(6) if (2 * x) % 6 == 0]
IMG6 = sorted({(2 * x) % 6 for x in range(6)})
assert KER6 == [0, 3] and IMG6 == [0, 2, 4]
assert (6 // len(IMG6)) / len(KER6) == 1                     # index 1
assert 3 // 1 == 3                                           # |coker| / |ker| for 3 on Z

ALT = ("Two panels. Left: a top row of dots minus 2 to 2 and a bottom row minus 6 to 6, with an arrow from each top "
       "dot n to the bottom dot 3n; the multiples of 3 are coloured. Below: kernel 0, cokernel Z/3, index 3. Right: "
       "two rows of six dots 0 to 5 for Z/6, with an arrow from x to 2x; the dots 0 and 3 of the top row are "
       "coloured, and so are 0, 2, 4 of the bottom row. Below: kernel {0, 3}, cokernel Z/2, index 1.")

DX = 0.3


@figure("a6-exsq-index", size=(5.3, 1.9), panels=2, ratios=(1.4, 1.0), alt=ALT)
def index(left, right):
    for n in TOP:
        left.point((3 * n * DX, 1.0), str(n), pos="above", r=1.8, color="accent" if n == 0 else "ink",
                   size="scriptsize")
        left.arrow((3 * n * DX, 0.92), (3 * n * DX, 0.1), color="muted", width=0.4)
    for m in BOT:
        left.point((m * DX, 0.0), str(m), pos="below", r=1.8, color="accent" if m in IMG else "ink",
                   size="tiny")
    left.label((-6 * DX - 0.35, 1.0), r"\mathbb{Z}", pos="left", size="footnotesize")
    left.label((-6 * DX - 0.35, 0.0), r"\mathbb{Z}", pos="left", size="footnotesize")
    left.label((0, -0.7), r"\ker = 0,\ \operatorname{coker} \cong \mathbb{Z}/3,\ i = 3", pos="center",
               size="footnotesize")
    for x in range(6):
        right.point((x * DX * 1.6, 1.0), str(x), pos="above", r=1.8, color="accent" if x in KER6 else "ink",
                    size="scriptsize")
        right.point((x * DX * 1.6, 0.0), str(x), pos="below", r=1.8, color="accent" if x in IMG6 else "ink",
                    size="scriptsize")
        y = (2 * x) % 6
        right.arrow((x * DX * 1.6, 0.92), (y * DX * 1.6, 0.08), color="muted", width=0.4)
    right.label((5 * DX * 0.8, -0.7), r"\ker = \{0, 3\},\ \operatorname{coker} \cong \mathbb{Z}/2,\ i = 1",
                pos="center", size="footnotesize")
