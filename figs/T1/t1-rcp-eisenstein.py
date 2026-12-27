"""T1, Chapter 4, fig:rcp-eisenstein. Eisenstein's lemma for p = 11 and a = 7.

Above each x = k, k = 1, ..., 5, the points (k, y) with 1 <= y <= floor(7k/11) lie under the line y = 7x/11. The
columns have 0, 1, 1, 2 and 3 points, so T = 7 and (7/11) = (-1)^7 = -1. The other grid points up to y = 3 are light.
The program checks T against Euler's criterion.
"""

from mhb.figlib import figure

P, A = 11, 7
H = (P - 1) // 2
COLS = [A * k // P for k in range(1, H + 1)]
assert COLS == [0, 1, 1, 2, 3] and sum(COLS) == 7 and pow(A, H, P) == P - 1

ALT = ("Grid points with x from 1 to 5 and y from 1 to 3, and the line y = 7x/11 from the origin. The points under "
       "the line are filled blue: none above x = 1, one above x = 2 and x = 3, two above x = 4, three above x = 5. "
       "Below each column its count is written: 0, 1, 1, 2, 3, which add up to 7.")


@figure("t1-rcp-eisenstein", size=(3.0, 1.9), alt=ALT)
def cols(c):
    s = 0.45
    c.segment((0, 0), (5.8 * s, 0), color="muted", width=0.4)
    c.segment((0, 0), (0, 3.9 * s), color="muted", width=0.4)
    c.segment((0, 0), (5.5 * s, 5.5 * s * A / P), color="ink", width=0.8)
    for k in range(1, H + 1):
        for y in range(1, 4):
            if y <= COLS[k - 1]:
                c.point((k * s, y * s), color="series1", r=2.2)
            else:
                c.point((k * s, y * s), color="light", r=1.2)
        c.label((k * s, 0), str(k), pos="below", size="scriptsize", color="muted")
        c.label((k * s, -0.42), str(COLS[k - 1]), pos="center", size="scriptsize", color="series1")
    for y in range(1, 4):
        c.label((0, y * s), str(y), pos="left", size="scriptsize", color="muted")
    c.label((5.5 * s, 3.5 * s), r"y = \tfrac{7}{11}x", pos="right", size="scriptsize")
    c.text((-0.25, -0.42), r"$\lfloor 7k/11 \rfloor$", pos="left", size="scriptsize", color="series1")
