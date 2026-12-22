"""N16, Chapter 1, fig:mps-markov. The chain with the rows (0.9, 0.1), (0.5, 0.5) and its cylinders of length 3.

The program asserts that pi = (5/6, 1/6) is stationary, that the eight areas are the measures of the cylinders and
add to 1, that 010 has the measure 1/24, and that the words that begin with 0 fill the left column.
"""

from fractions import Fraction as Fr
from itertools import product

from mhb.figlib import FULL, figure

PI = (Fr(5, 6), Fr(1, 6))
P = ((Fr(9, 10), Fr(1, 10)), (Fr(1, 2), Fr(1, 2)))
assert all(sum(PI[i] * P[i][j] for i in (0, 1)) == PI[j] for j in (0, 1))


def boxes():
    out, x = {}, Fr(0)
    for a in (0, 1):
        y = Fr(0)
        for b, c in product((0, 1), repeat=2):
            h = P[a][b] * P[b][c]
            out[a, b, c] = (x, y, PI[a], h)
            y += h
        assert y == 1
        x += PI[a]
    assert x == 1
    return out


BOX = boxes()
AREA = {w: b[2] * b[3] for w, b in BOX.items()}
assert sum(AREA.values()) == 1 and AREA[0, 1, 0] == Fr(1, 24) and AREA[0, 0, 0] == Fr(27, 40)
assert all(sum(AREA[a, b, c] for a in (0, 1)) == PI[b] * P[b][c] for b in (0, 1) for c in (0, 1))

ALT = ("Left, two circles with the symbols 0 and 1. Arrows with 0.1 and 0.5 join them, and loops have 0.9 and 0.5. "
       "Right, the unit square with a wide column for the words that begin with 0 and a narrow column for 1. The box "
       "of 000 fills most of the wide column.")


@figure("n16-mps-markov", size=(FULL * 0.95, 2.7), panels=2, share=False, ratios=(1.15, 1.5), alt=ALT)
def markov(graph, square):
    r = 0.24
    a, b = (0.0, 0.0), (1.7, 0.0)
    for p, s in ((a, "0"), (b, "1")):
        graph.circle(p, r, color="ink", width=1.0)
        graph.label(p, s, pos="center")
    top = [(x / 40, 0.16 + 0.24 * (1 - (2 * x / 40 - 1.7) ** 2 / 1.46 ** 2)) for x in range(8, 61)]
    top = [(x, y) for x, y in top if 0.2 <= x <= 1.5]
    graph.curve(top, color="ink", width=0.9)
    graph.arrow(top[-2], (1.51, 0.14), color="ink", width=0.9)
    low = [(1.7 - x, -y) for x, y in top]
    graph.curve(low, color="ink", width=0.9)
    graph.arrow(low[-2], (0.19, -0.14), color="ink", width=0.9)
    graph.label((0.85, 0.42), "0.1", pos="above", size="footnotesize")
    graph.label((0.85, -0.42), "0.5", pos="below", size="footnotesize")
    graph.arc((-0.42, 0), 0.24, 48, 312, color="ink", width=0.9)
    graph.arrow((-0.3, -0.208), (-0.215, -0.11), color="ink", width=0.9)
    graph.arc((2.12, 0), 0.24, -132, 132, color="ink", width=0.9)
    graph.arrow((2.0, 0.208), (1.915, 0.11), color="ink", width=0.9)
    graph.label((-0.66, 0), "0.9", pos="left", size="footnotesize")
    graph.label((2.36, 0), "0.5", pos="right", size="footnotesize")
    s = 1.5
    for w, (x, y, dx, dy) in BOX.items():
        x, y, dx, dy = (float(v) for v in (x, y, dx, dy))
        x0, x1, y0, y1 = s * x, s * (x + dx), y, y + dy
        hit = w == (0, 1, 0)
        square.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent" if hit else "light",
                      k=0.45 if hit else (0.75 if (w[1] + w[2]) % 2 else 0.35), edge="ink", width=0.6)
        name = "".join(map(str, w))
        mid = (y0 + y1) / 2
        if w[0] == 0 and w[1] == 0:
            square.label(((x0 + x1) / 2, mid), name, pos="center", size="scriptsize")
        elif w[0] == 0:
            square.label((x0, mid + (0.015 if w == (0, 1, 1) else 0)), name, pos="left", size="scriptsize", gap=3)
        else:
            square.label((x1, mid), name, pos="right", size="scriptsize", gap=3)
    square.label((s * 5 / 12, 0), r"\tfrac56", pos="below", size="scriptsize")
    square.label((s * 11 / 12, 0), r"\tfrac16", pos="below", size="scriptsize")
