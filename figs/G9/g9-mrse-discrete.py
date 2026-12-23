"""G9, Chapter 6, fig:mrse-discrete. A discrete gradient on a torus of 6 x 6 squares and the paths from the critical square.

The torus is the product of two circles with 6 vertices k and 6 edges k + 1/2. On the circle the vertex 1 and the edge 4.5 are
critical, and each other vertex is paired with the edge towards 1. A cell (a, b) of the product is paired in the first direction
if a is not critical, and in the second if a is critical and b is not. The program checks that each cell is in at most one pair,
follows all paths from the critical square, multiplies the signs, and finds two paths to each critical edge with the sum 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, V0, E0 = 6, 1.0, 4.5


def is_edge(a):
    return a % 1 == 0.5


def partner(a):
    """The other cell of the pair of a on the circle, or None."""
    if a in (V0, E0):
        return None
    d = -0.5 if V0 < a < E0 else 0.5          # the way to the vertex 1 that does not use the critical edge
    return (a + d) % N if not is_edge(a) else (a - d) % N


CELLS = [(a / 2, b / 2) for a in range(2 * N) for b in range(2 * N)]


def dim(c):
    return is_edge(c[0]) + is_edge(c[1])


def mate(c):
    a, b = c
    if partner(a) is not None:
        return partner(a), b
    if partner(b) is not None:
        return a, partner(b)
    return None


for c in CELLS:
    if mate(c) is not None:
        assert mate(mate(c)) == c and abs(dim(mate(c)) - dim(c)) == 1
PAIRS = [(c, mate(c)) for c in CELLS if mate(c) is not None and dim(mate(c)) > dim(c)]
FREE = [c for c in CELLS if mate(c) is None]
assert sorted(FREE) == [(1.0, 1.0), (1.0, 4.5), (4.5, 1.0), (4.5, 4.5)] and len(PAIRS) == 70


def boundary(c):
    """The faces of c with their signs: d(a x b) = da x b + (-1)^dim(a) a x db."""
    a, b = c
    out = []
    if is_edge(a):
        out += [(((a + 0.5) % N, b), 1), (((a - 0.5) % N, b), -1)]
    if is_edge(b):
        s = -1 if is_edge(a) else 1
        out += [((a, (b + 0.5) % N), s), ((a, (b - 0.5) % N), -s)]
    return out


def paths(cell, sign, trail):
    """All paths down from the faces of the critical square, as (critical edge, weight, cells on the way)."""
    if cell in FREE:
        return [(cell, sign, trail + [cell])]
    up = mate(cell)
    if dim(up) < dim(cell):
        return []
    inc = dict(boundary(up))
    return [p for f, s in boundary(up) if f != cell for p in paths(f, -sign * inc[cell] * s, trail + [cell, up])]


SQUARE = (4.5, 4.5)
PATHS = [p for f, s in boundary(SQUARE) for p in paths(f, s, [SQUARE])]
assert len(PATHS) == 4
for e in ((1.0, 4.5), (4.5, 1.0)):
    assert sorted(w for c, w, _ in PATHS if c == e) == [-1, 1]

ALT = ("Two copies of a grid of six by six squares, whose opposite sides belong together. On the left, short arrows from vertices "
       "into edges and from edges into squares fill the grid. One vertex, one vertical and one horizontal edge and one square are "
       "marked and have no arrow. On the right, four paths leave the marked square, to the left, to the right, up and down. The "
       "left and the right path end at the marked vertical edge, one with the sign plus and one with the sign minus. The other "
       "two end at the marked horizontal edge in the same way.")


def base(ax):
    ax.view(-0.35, N + 0.35, -0.35, N + 0.35)
    ax.region([(4, 4), (5, 4), (5, 5), (4, 5)], color="series2", k=0.55)
    ax.grid(0, N, 0, N)
    ax.polygon([(0, 0), (N, 0), (N, N), (0, N)], color="muted", width=0.6)
    ax.segment((1, 4), (1, 5), color="series2", width=2.4)
    ax.segment((4, 1), (5, 1), color="series2", width=2.4)


@figure("g9-mrse-discrete", size=(FULL * 0.92, 2.55), panels=2, alt=ALT)
def discrete(a, b):
    base(a)
    for c, d in PAIRS:
        step = (np.array(d) - c + N / 2) % N - N / 2
        assert abs(step).sum() == 0.5
        for dx in (0, N):
            for dy in (0, N):
                p = np.array(c) + (dx, dy)
                if (p + step).max() <= N and p.max() <= N:
                    a.arrow(p, p + 0.92 * step, color="series1", width=0.7)
    a.point((1, 1), color="series2", r=2.8)
    base(b)
    b.point((1, 1), color="series2", r=2.8)
    for _, w, trail in PATHS:
        k = 0 if trail[1][1] == 4.5 else 1            # the direction of the path
        d = np.zeros(2)
        d[k] = (trail[1][k] - 4.5) * 2
        length = ((trail[-1][k] - 4.5) * d[k]) % N
        p = np.array(SQUARE)
        rest = length
        while rest > 1e-9:                             # cut the path at the side of the square and go on at the other side
            room = (N - p[k]) if d[k] > 0 else p[k]
            go = min(room, rest)
            last = go >= rest - 1e-9
            q = p + (go - (0.1 if last else 0)) * d
            (b.arrow if last else b.segment)(p, q, color="series1", width=1.2)
            if last:
                at = p + (go - 0.5) * d
                b.label(at, "+" if w > 0 else "-", pos=("above" if k == 0 else "right"), gap=3)
            rest -= go
            p = p + go * d - N * d if not last else p
