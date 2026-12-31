"""F11, Chapter 1, fig:mltt-universes. The universes U0, U1, U2 as nested regions, with some types in each.

Each type in the picture has a level, computed by the rules of the chapter: the base types have level 0, the universe
U_i has level i + 1, and a function type has the larger level of its two sides. The program computes the levels, and
checks that each type stands inside the region of its level and outside the regions below it. Since the tower is
cumulative, the region of U_i contains the region of U_(i-1).
"""

from mhb.figlib import FULL, figure

H = 2.3
# The types of the picture: a name in TeX, a term to compute the level from, and the place of the label.
BASE = ("0", "1", "2", "N", "Z", "Fin3")


def level(t):
    """The smallest i with t : U_i."""
    if t in BASE:
        return 0
    if t[0] == "U":
        return t[1] + 1
    if t[0] == "->":
        return max(level(t[1]), level(t[2]))
    raise ValueError(t)


TYPES = [
    (r"\mathbf{0}", "0", (0.75, 0.55)), (r"\mathbf{1}", "1", (1.25, 0.55)), (r"\mathbf{2}", "2", (1.75, 0.55)),
    (r"\mathbb{N}", "N", (0.75, 1.0)), (r"\mathbb{Z}", "Z", (1.25, 1.0)), (r"\mathrm{Fin}(3)", "Fin3", (1.85, 1.0)),
    (r"\mathcal{U}_0", ("U", 0), (3.05, 0.6)), (r"\mathbb{N} \to \mathcal{U}_0", ("->", "N", ("U", 0)), (3.1, 1.15)),
    (r"\mathcal{U}_1", ("U", 1), (4.4, 1.0)),
]
# The regions: U_i is the rectangle from (0.3, 0.2) to its corner, with the label at its top left.
REGIONS = {0: (2.4, 1.45), 1: (3.85, 1.85), 2: (5.1, 2.2)}
X0, Y0 = 0.3, 0.2


def inside(p, i):
    x1, y1 = REGIONS[i]
    return X0 < p[0] < x1 - 0.2 and Y0 < p[1] < y1 - 0.25


for _name, t, p in TYPES:
    k = level(t)
    assert all(inside(p, i) for i in range(k, 3)) and not any(inside(p, i) for i in range(k))
assert all(REGIONS[i][0] < REGIONS[i + 1][0] and REGIONS[i][1] < REGIONS[i + 1][1] for i in (0, 1))
assert REGIONS[2][0] < FULL and REGIONS[2][1] < H
ALT = ("Three nested rounded rectangles labelled U 0, U 1 and U 2, from the inside out. The inner one contains the types "
       "0, 1, 2, N, Z and Fin 3. The middle one also contains U 0 and the type N to U 0. The outer one also contains "
       "U 1.")


@figure("f11-mltt-universes", size=(FULL, H), alt=ALT)
def universes_figure(c):
    c.view(0, FULL, 0, H)
    for i in (2, 1, 0):
        x1, y1 = REGIONS[i]
        c.rounded_rect(X0 - 0.12 * i, Y0 - 0.06 * i, x1, y1, 0.12, color=("series1", "series2", "series3")[i],
                       width=0.7)
        c.label((x1 - 0.1, y1 - 0.08), rf"\mathcal{{U}}_{i}", pos="below left", color=("series1", "series2", "series3")[i],
                size="footnotesize")
    for name, t, p in TYPES:
        c.label(p, name, pos="center", size="footnotesize")
