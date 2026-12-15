"""S21, Chapter 4, fig:pas-opening. Rows 0 to 7 of Pascal's triangle. Each number inside a row is the sum of the two
numbers above it, as the arrows from 10 and 10 to 20 show."""

from math import comb

from mhb.figlib import FULL, figure

N = 7
DX, DY = 0.62, 0.5


def at(n, k):
    """The place of the number in row n and place k."""
    return ((k - n / 2) * DX, -n * DY)


def rows():
    """The rows 0 to N, built by sums of the two numbers above."""
    out = [[1]]
    for n in range(1, N + 1):
        prev = out[-1]
        out.append([1] + [prev[k - 1] + prev[k] for k in range(1, n)] + [1])
    return out


@figure("s21-pas-opening", size=(FULL * 0.75, 2.3), alt="A triangle of numbers in eight rows, numbered 0 to 7 on the left. The rows are 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1; 1 5 10 10 5 1; 1 6 15 20 15 6 1; 1 7 21 35 35 21 7 1. The two numbers 10 in row 5 and the 20 below them are in colour, with an arrow from each 10 to the 20.")
def opening(c):
    table = rows()
    assert all(table[n][k] == comb(n, k) for n in range(N + 1) for k in range(n + 1))
    hot = {(5, 2), (5, 3), (6, 3)}
    for n, row in enumerate(table):
        c.text((-(N / 2) * DX - 0.9, -n * DY), f"row {n}", pos="center", size="footnotesize", color="muted")
        for k, v in enumerate(row):
            c.label(at(n, k), str(v), pos="center", size="small", color="accent" if (n, k) in hot else "ink")
    for k in (2, 3):
        x0, y0 = at(5, k)
        x1, y1 = at(6, 3)
        c.arrow((x0 + 0.35 * (x1 - x0), y0 - 0.14), (x1 - 0.25 * (x1 - x0), y1 + 0.17), color="accent", width=0.8)
