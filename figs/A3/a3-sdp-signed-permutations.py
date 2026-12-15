"""A3, Chapter 7, fig:sdp-signed-permutations. The eight symmetries of the square as signed permutations.

The square has corners (1, 1), (-1, 1), (-1, -1), (1, -1). A symmetry is a linear map, so it is fixed by the images of
e_1 (solid arrow) and e_2 (dashed arrow), and each image is +e_j or -e_j. The program lists the 2^2 2! = 8 pairs of a
permutation of the two axes and two signs, and checks that each maps the corners of the square to corners.
"""

from itertools import permutations, product

from mhb.figlib import FULL, figure

SYMS = []
for sigma in permutations(range(2)):
    for signs in product((1, -1), repeat=2):
        SYMS.append((sigma, signs))
assert len(SYMS) == 8


def image(sym, v):
    """The image of v: the coordinate i of v goes to the axis sigma(i) with the sign signs[i]."""
    sigma, signs = sym
    w = [0, 0]
    for i in range(2):
        w[sigma[i]] = signs[i] * v[i]
    return tuple(w)


CORNERS = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
for s in SYMS:
    assert sorted(image(s, c) for c in CORNERS) == sorted(CORNERS)


def formula(sym):
    names = ["x", "y"]
    w = ["", ""]
    sigma, signs = sym
    for i in range(2):
        w[sigma[i]] = ("" if signs[i] > 0 else "-") + names[i]
    return f"({w[0]}, {w[1]})"


ORDER = sorted(SYMS, key=lambda s: (s[0] != (0, 1), [-x for x in s[1]]))

ALT = ("Eight small squares in two rows. Each shows the images of the two unit vectors along the axes, a solid arrow for "
       "e1 and a dashed arrow for e2, and below it the formula of the map, such as (x, y) goes to (-y, x). The top row "
       "keeps the axes and changes signs; the bottom row exchanges the axes.")


@figure("a3-sdp-signed-permutations", size=(FULL, 2.5), alt=ALT)
def signed(c):
    for n, s in enumerate(ORDER):
        ox, oy = 2.6 * (n % 4), -2.7 * (n // 4)
        c.polygon([(ox + 0.8, oy + 0.8), (ox - 0.8, oy + 0.8), (ox - 0.8, oy - 0.8), (ox + 0.8, oy - 0.8)],
                  color="light", width=0.5)
        e1, e2 = image(s, (1, 0)), image(s, (0, 1))
        c.arrow((ox, oy), (ox + 0.75 * e1[0], oy + 0.75 * e1[1]), color="series1", width=0.9)
        c.arrow((ox, oy), (ox + 0.75 * e2[0], oy + 0.75 * e2[1]), color="series2", width=0.9, dash="dashed")
        c.label((ox, oy - 1.25), r"(x, y) \mapsto " + formula(s), pos="center", size="scriptsize")
