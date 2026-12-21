"""D4, Chapter 5, fig:lll-vdw. A 2-coloring of [34] with no monochromatic 4-term arithmetic progression.

The method: a backtracking search colors 1, 2, 3, ... in turn, tries color 0 before color 1, gives the number 1 the
color 0, and goes back when the new number ends a monochromatic progression a, a + r, a + 2r, a + 3r. The picture is
the first coloring of [34] that the search finds, in two rows of 17. The program checks that no 4-term progression
in [34] is monochromatic, and that the same search finds no good coloring of [35], so W(4) = 35. It also checks that
the bound of prop:lll-van-der-waerden for k = 4 is floor(2^3 * 3/(16e)) = 0, which says nothing.
"""

import math

from mhb.figlib import FULL, figure

K = 4


def search(n, k, stop):
    x = [None] * (n + 1)
    found = []

    def ok(v):
        return not any(all(x[v - i * r] == x[v] for i in range(1, k)) for r in range(1, (v - 1) // (k - 1) + 1))

    def go(v):
        if v > n:
            found.append(x[1:])
            return stop
        for c in (0, 1):
            if v == 1 and c == 1:
                continue
            x[v] = c
            if ok(v) and go(v + 1):
                return True
        x[v] = None
        return False

    go(1)
    return found


X = search(34, K, True)[0]
assert len(X) == 34
assert not any(len({X[a - 1 + i * r] for i in range(K)}) == 1
               for r in range(1, 12) for a in range(1, 35 - 3 * r))
assert search(35, K, False) == []
assert math.floor(2 ** (K - 1) * (K - 1) / (math.e * K * K)) == 0

ALT = ("The numbers 1 to 34 in two rows of 17 squares, each square shaded in one of two colors. No four squares in "
       "one color have numbers that form an arithmetic progression.")


@figure("d4-lll-vdw", size=(FULL, 1.1), aspect="equal", alt=ALT)
def vdw(c):
    for i, col in enumerate(X):
        x, y = i % 17, -1.5 * (i // 17)
        c.region([(x, y), (x + 0.9, y), (x + 0.9, y + 0.9), (x, y + 0.9)], color="series1" if col == 0 else "series2",
                 k=0.35, edge="ink", width=0.4)
        c.label((x + 0.45, y + 0.45), str(i + 1), pos="center", size="scriptsize")
