"""D6, Chapter 1, fig:ptab-excited. The five excited diagrams of (2, 1) in (4, 3, 2, 1).

The program starts from the cells of (2, 1) and makes excited moves until no new set appears. It checks that there are
five diagrams, that the products of the hook lengths outside them are 27, 135, 135, 675 and 1575, and that Naruse's
formula gives 7! times the sum of the inverses = 272.
"""

from fractions import Fraction
from math import factorial, prod

from mhb.figlib import FULL, figure, style, tint

LAM, MU = (4, 3, 2, 1), (2, 1)
CONJ = [sum(r > j for r in LAM) for j in range(LAM[0])]
CELLS = {(i, j) for i, r in enumerate(LAM) for j in range(r)}
HOOK = {(i, j): LAM[i] - j + CONJ[j] - i - 1 for i, j in CELLS}


def moves(d):
    for i, j in d:
        new = {(i + 1, j), (i, j + 1), (i + 1, j + 1)}
        if new <= CELLS and not new & d:
            yield frozenset(d - {(i, j)} | {(i + 1, j + 1)})


D0 = frozenset((i, j) for i, r in enumerate(MU) for j in range(r))
ALL, todo, ARROWS = {D0}, [D0], set()
while todo:
    d = todo.pop()
    for e in moves(d):
        ARROWS.add((d, e))
        if e not in ALL:
            ALL.add(e)
            todo.append(e)
D1, D2 = frozenset({(0, 0), (1, 2), (1, 0)}), frozenset({(0, 0), (0, 1), (2, 1)})
D3, D4 = frozenset({(0, 0), (1, 2), (2, 1)}), frozenset({(1, 1), (1, 2), (2, 1)})
assert ALL == {D0, D1, D2, D3, D4} and ARROWS == {(D0, D1), (D0, D2), (D1, D3), (D2, D3), (D3, D4)}
P = {d: prod(HOOK[q] for q in CELLS - d) for d in ALL}
assert [P[d] for d in (D0, D1, D2, D3, D4)] == [27, 135, 135, 675, 1575]
assert factorial(7) * sum(Fraction(1, p) for p in P.values()) == 272

B = 0.25
W = 4 * B
STEP = W + 0.4
UP = 0.66
AT = {D0: (0, 0), D1: (STEP, UP), D2: (STEP, -UP), D3: (2 * STEP, 0), D4: (3 * STEP, 0)}   # the center left

ALT = ("Five copies of the diagram of 4 3 2 1, each with three colored cells. The first has the cells of 2 1. Two arrows "
       "go from it, one to the copy where the cell (1, 2) has moved to (2, 3), and one to the copy where (2, 1) has "
       "moved to (3, 2). Arrows from both lead to the copy with (1, 1), (2, 3) and (3, 2). The last arrow leads to the "
       "copy with (2, 2), (2, 3) and (3, 2). The products below are 27, 135, 135, 675 and 1575.")


@figure("d6-ptab-excited", size=(FULL, 2.6), alt=ALT)
def excited(c):
    for d, (x0, ym) in AT.items():
        y0 = ym + W / 2
        for i, j in CELLS:
            x, y = x0 + j * B, y0 - i * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6,
                      fill=tint("accent", 0.5) if (i, j) in d else None)
            if (i, j) not in d:
                c.label((x + B / 2, y - B / 2), str(HOOK[i, j]), pos="center", size="footnotesize")
        c.label((x0 + 2.6 * B, y0 - 3.5 * B), str(P[d]), pos="center", size="small", color="accent")
    for a, b in ARROWS:
        (x, y), (u, v) = AT[a], AT[b]
        s = (v - y) / UP if v != y else 0
        c.arrow((x + W + 0.06, y + 0.3 + 0.18 * s), (u - 0.08, v + 0.3 - 0.18 * s), width=style.VECTOR)
