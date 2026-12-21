"""A8, Chapter 6, fig:mck-opening. The double cosets of H = {1, (1 2)} in S_3 as a grid of left and right cosets.

The program builds S_3 as permutations of {1, 2, 3}, composed from right to left, and the left cosets gH and the right
cosets Hg of H = {1, (1 2)}. It puts the cosets in the order H, (1 3)H, (2 3)H and H, H(1 3), H(2 3), and fills each
cell with the elements in both cosets. It checks that the cell of H holds the 2 elements of H, that the other cells of
the first row and column are empty, and that each of the 4 cells of the lower right block holds one element. It checks
that this block is the double coset H(1 3)H, of size 4 = |H| |H| / |H n (1 3)H(1 3)|.
"""

import itertools

from mhb.figlib import FULL, figure, tint

N = 3
G = list(itertools.permutations(range(N)))
E = tuple(range(N))


def mul(p, q):
    return tuple(p[q[i]] for i in range(N))


def inv(p):
    out = [0] * N
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def swap(a, b):
    p = list(range(N))
    p[a - 1], p[b - 1] = b - 1, a - 1
    return tuple(p)


def cycles(p):
    seen, out = set(), []
    for i in range(N):
        if i in seen or p[i] == i:
            continue
        cyc, j = [], i
        while j not in seen:
            seen.add(j)
            cyc.append(str(j + 1))
            j = p[j]
        out.append("(" + r"\ ".join(cyc) + ")")
    return "".join(out) or "1"


H = [E, swap(1, 2)]
REPS = [E, swap(1, 3), swap(2, 3)]
LEFT = [{mul(g, h) for h in H} for g in REPS]
RIGHT = [{mul(h, g) for h in H} for g in REPS]
assert sorted(set().union(*LEFT)) == sorted(G) and sorted(set().union(*RIGHT)) == sorted(G)
CELLS = [[sorted(a & b) for b in RIGHT] for a in LEFT]
SIZES = [[len(x) for x in row] for row in CELLS]
assert SIZES == [[2, 0, 0], [0, 1, 1], [0, 1, 1]]
s = swap(1, 3)
DC = {mul(mul(h, s), k) for h in H for k in H}
assert DC == set().union(*(set(CELLS[i][j]) for i in (1, 2) for j in (1, 2)))
CONJ = {mul(mul(s, h), inv(s)) for h in H}
assert len(DC) == 4 == len(H) * len(H) // len(set(H) & CONJ)
TEXT = [[", ".join(cycles(p) for p in sorted(x, key=lambda p: (p != E, cycles(p)))) for x in row] for row in CELLS]

ALT = ("A 3 by 3 grid. The rows are the left cosets H, (1 3)H and (2 3)H, and the columns are the right cosets H, "
       "H(1 3) and H(2 3). The top left cell is tinted and holds 1 and (1 2). The rest of the first row and column is "
       "empty. The four cells of the lower right block each hold one element, and an outline marks the block as the "
       "double coset H(1 3)H.")
ROWS = ["H", r"(1\ 3)H", r"(2\ 3)H"]
COLS = ["H", r"H(1\ 3)", r"H(2\ 3)"]


@figure("a8-mck-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    x0, w, h = 2.4, 3.2, 1.0
    top = 3 * h
    c.polygon([(x0, top - h), (x0 + w, top - h), (x0 + w, top), (x0, top)], color=None,
              fill=tint("accent", 0.8), layer=0)
    for k in range(4):
        c.segment((x0 + k * w, 0), (x0 + k * w, top), color="muted", width=0.5)
        c.segment((x0, k * h), (x0 + 3 * w, k * h), color="muted", width=0.5)
    c.polygon([(x0 + w, 0), (x0 + 3 * w, 0), (x0 + 3 * w, 2 * h), (x0 + w, 2 * h)], color="ink", width=1.2)
    for j, name in enumerate(COLS):
        c.label((x0 + (j + 0.5) * w, top + 0.3), name, pos="center", size="footnotesize")
    for i, name in enumerate(ROWS):
        y = top - (i + 0.5) * h
        c.label((x0 - 0.2, y), name, pos="left", size="footnotesize")
        for j in range(3):
            if TEXT[i][j]:
                c.label((x0 + (j + 0.5) * w, y), TEXT[i][j], pos="center", size="footnotesize")
    c.label((x0 + 3 * w + 0.2, h), r"H(1\ 3)H", pos="right", size="footnotesize")
