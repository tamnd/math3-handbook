"""F13, Chapter 9, fig:barm-smash. The lengths of four numbers against the length n of x, with logarithmic axes.

For each n the program takes the largest x with n digits. The length of 2^x is then x + 1 = 2^n.
"""

import math

from mhb.figlib import FULL, figure

N = range(2, 65)


def lengths(n):
    x = 2 ** n - 1
    smash = 2 ** (x.bit_length() ** 2)
    return x.bit_length(), (x * x).bit_length(), smash.bit_length(), x + 1


ROWS = {n: lengths(n) for n in N}
assert all(ROWS[n] == (n, 2 * n, n * n + 1, 2 ** n) for n in N)
assert all(ROWS[n][3] > ROWS[n][2] for n in N if n >= 5) and ROWS[4][3] < ROWS[4][2]

HI, TOP = 3.1, 12.9   # the logarithm of the largest length in the picture
ALT = ("Four curves over the length n of x, from 2 to 64. The marks on the horizontal axis are 2, 4, 8, 16, 32 and 64, at equal distances. The "
       "marks on the vertical axis are 1, 4, 16, 64, 256, 1024 and 4096, also at equal distances. The lengths of x and of x times x are two "
       "parallel straight lines with a small slope. The length of x smash x is nearly a straight line, twice as steep, and ends above 4096. "
       "The length of two to the power x is a dark curve that bends upward. It crosses the line of x smash x "
       "between 4 and 5 and leaves the picture at the top, near n equal to 13.")


@figure("f13-barm-smash", size=(FULL, HI), alt=ALT)
def smash(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, y0, x1, y1 = 1.3, 0.85, W - 1.5, H - 0.25
    ux, uy = (x1 - x0) / 5, (y1 - y0) / TOP

    def at(n, v):
        return x0 + (math.log2(n) - 1) * ux, y0 + math.log2(v) * uy

    for k in range(0, 13, 2):
        c.segment((x0, y0 + k * uy), (x1, y0 + k * uy), color="light", width=0.4)
        c.label((x0 - 0.15, y0 + k * uy), str(2 ** k), pos="left", size="footnotesize", gap=0)
    for k in range(1, 7):
        x = x0 + (k - 1) * ux
        c.tick((x, y0), (1, 0))
        c.label((x, y0 - 0.28), str(2 ** k), pos="center", size="footnotesize")
    c.segment((x0, y0), (x1, y0), width=0.5)
    c.segment((x0, y0), (x0, y1), width=0.5)
    c.label(((x0 + x1) / 2, 0.2), r"n \text{, the length of } x", pos="center", size="footnotesize", color="muted")
    names = ("x", r"x \cdot x", r"x \mathbin{\#} x")
    for j, name in enumerate(names):
        pts = [at(n, ROWS[n][j]) for n in N]
        c.polyline(pts, color="ink", width=0.8)
        c.label((x1 + 0.15, pts[-1][1]), name, pos="right", size="small", gap=0)
    m = [2 + i / 20 for i in range(0, 221) if 2 + i / 20 <= TOP]
    pts = [at(n, 2 ** n) for n in m]
    c.curve(pts)
    c.label((pts[-1][0] - 0.2, y1 - 0.3), "2^x", pos="left", color="accent", gap=0)
