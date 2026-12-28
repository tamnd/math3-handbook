"""A15, Chapter 8, fig:pslq-bruhat. The six cells BwB of GL_3(q): the ones of w and l(w) free entries."""

from itertools import permutations

from mhb.figlib import FULL, figure, tint

CELLS = [((1, 2, 3), "1"), ((2, 1, 3), r"(1\,2)"), ((1, 3, 2), r"(2\,3)"), ((2, 3, 1), r"(1\,2\,3)"), ((3, 1, 2), r"(1\,3\,2)"), ((3, 2, 1), r"(1\,3)")]


def stars(w):
    """The places above the 1 of their column and left of the 1 of their row."""
    return {(i, j) for i in (1, 2, 3) for j in (1, 2, 3) if i < w[j - 1] and w.index(i) + 1 > j}


def inversions(w):
    return sum(w[i] > w[j] for i in range(3) for j in range(i + 1, 3))


assert {w for w, _ in CELLS} == set(permutations((1, 2, 3)))
assert all(len(stars(w)) == inversions(w) for w, _ in CELLS) and [inversions(w) for w, _ in CELLS] == [0, 1, 1, 2, 2, 3]
ALT = ("Six squares with three times three entries, side by side. The first has ones on the diagonal and no star. The next two, for (1 2) and (2 3), have one star. "
       "Then (1 2 3) and (1 3 2) have two stars each, and (1 3) has three stars. The cells with stars are shaded, the other entries are 0. Below each square is the number of stars as the length of w.")


@figure("a15-pslq-bruhat", size=(FULL, 1.55), alt=ALT)
def bruhat(c):
    s, gap = 0.62, 2.45
    for k, (w, name) in enumerate(CELLS):
        x0 = gap * k
        for i in range(3):
            for j in range(3):
                x, y = x0 + s * j, -s * i
                star, one = (i + 1, j + 1) in stars(w), w[j] == i + 1
                c.path([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], closed=True, color="muted", width=0.5, fill=tint("accent", 0.75) if star else None)
                c.label((x + s / 2, y - s / 2), "*" if star else "1" if one else "0", pos="center", size="small", color="ink" if star or one else "muted")
        c.label((x0 + 1.5 * s, 0.38), name, pos="center", size="small")
        c.label((x0 + 1.5 * s, -3 * s - 0.4), rf"\ell(w) = {inversions(w)}", pos="center", size="small", color="accent")
