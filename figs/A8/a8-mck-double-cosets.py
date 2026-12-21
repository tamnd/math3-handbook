"""A8, Chapter 6, fig:mck-double-cosets. The double cosets of the Young subgroup Y in S_4, as a grid of cosets.

The program builds S_4 as permutations of {1, 2, 3, 4}, composed from right to left, and Y = <(1 2), (3 4)>. It finds
the double cosets Y g Y by brute force and checks that there are three, Y, Y(2 3)Y and Y(1 3)(2 4)Y, of sizes 4, 16
and 4, each equal to |Y| |Y| / |Y n gYg^-1|. It sorts the six left cosets gY and the six right cosets Yg by their
double coset, and fills each cell of the 6 by 6 grid with the number of elements in both cosets. It checks that the
cells of Y and of Y(1 3)(2 4)Y hold 4 elements, that the 16 cells of the middle block hold 1 element each, and that
all other cells are empty.
"""

import itertools

from mhb.figlib import FULL, figure, tint

N = 4
G = list(itertools.permutations(range(N)))
E = tuple(range(N))


def mul(p, q):
    return tuple(p[q[i]] for i in range(N))


def inv(p):
    out = [0] * N
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def perm(*cycs):
    p = list(range(N))
    for cyc in cycs:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a - 1] = b - 1
    return tuple(p)


Y = sorted({E, perm((1, 2)), perm((3, 4)), perm((1, 2), (3, 4))})
REPS = [E, perm((2, 3)), perm((1, 3), (2, 4))]
DCS = [{mul(mul(h, g), k) for h in Y for k in Y} for g in REPS]
assert [len(d) for d in DCS] == [4, 16, 4] and sorted(set().union(*DCS)) == sorted(G)
for g, d in zip(REPS, DCS):
    conj = {mul(mul(g, k), inv(g)) for k in Y}
    assert len(d) == len(Y) * len(Y) // len(set(Y) & conj)


def cosets(side):
    out = []
    for d in DCS:
        part = []
        for g in sorted(d):
            cs = frozenset(mul(g, y) for y in Y) if side == "left" else frozenset(mul(y, g) for y in Y)
            if cs not in part:
                part.append(cs)
        out.extend(part)
    return out


LEFT, RIGHT = cosets("left"), cosets("right")
assert len(LEFT) == len(RIGHT) == 6
COUNT = [[len(a & b) for b in RIGHT] for a in LEFT]
BLOCK = [0, 1, 1, 1, 1, 2]
for i in range(6):
    for j in range(6):
        want = 0 if BLOCK[i] != BLOCK[j] else (4 if BLOCK[i] != 1 else 1)
        assert COUNT[i][j] == want
assert sum(map(sum, COUNT)) == 24

ALT = ("A 6 by 6 grid of cells, rows for the left cosets gY and columns for the right cosets Yg. The top left cell "
       "holds 4 elements and is the double coset Y. A 4 by 4 block in the middle has 16 cells with 1 element each and "
       "is the double coset Y(2 3)Y. The bottom right cell holds 4 elements and is the double coset Y(1 3)(2 4)Y. "
       "All other cells are empty.")
COLS = ["series1", "series2", "series3"]
NAMES = ["Y", r"Y(2\ 3)Y", r"Y(1\ 3)(2\ 4)Y"]


@figure("a8-mck-double-cosets", size=(FULL, 2.9), alt=ALT)
def grid(c):
    x0, w, h = 2.6, 1.2, 0.55
    top = 6 * h
    for i in range(6):
        for j in range(6):
            if COUNT[i][j]:
                x, y = x0 + j * w, top - (i + 1) * h
                c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=None,
                          fill=tint(COLS[BLOCK[i]], 0.75), layer=0)
                c.label((x + w / 2, y + h / 2), str(COUNT[i][j]), pos="center", size="footnotesize")
    for k in range(7):
        c.segment((x0 + k * w, 0), (x0 + k * w, top), color="muted", width=0.4)
        c.segment((x0, k * h), (x0 + 6 * w, k * h), color="muted", width=0.4)
    c.text((x0 - 0.2, top / 2), "left cosets", pos="left", size="footnotesize", color="muted")
    c.text((x0 + 3 * w, top + 0.3), "right cosets", pos="center", size="footnotesize", color="muted")
    for b, (i0, i1) in enumerate(((0, 1), (1, 5), (5, 6))):
        y = top - (i0 + i1) / 2 * h
        c.label((x0 + 6 * w + 0.25, y), NAMES[b], pos="right", size="footnotesize", color=COLS[b])
