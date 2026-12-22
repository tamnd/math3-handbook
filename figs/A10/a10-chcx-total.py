"""A10, Chapter 1, fig:chcx-total. A double complex in the first quadrant, its diagonals and the signs.

The dots are the pairs (p, q) with 0 <= p, q <= 3. Horizontal arrows are d_I and vertical arrows are d_II. The vertical
arrows in the columns with odd p are coloured, since the total differential takes them with a minus sign. The
diagonals p + q = 1, 2, 3 are dashed. The program checks that with these signs the two paths around each square
cancel.
"""

from mhb.figlib import FULL, figure

M = 4
for p in range(M):
    for q in range(M):
        first_right = 1 * (-1) ** (p + 1)      # d_I, then d_II from the column p + 1
        first_up = (-1) ** p * 1               # d_II from the column p, then d_I
        assert first_right + first_up == 0

ALT = ("A grid of four by four dots, with p to the right and q upwards. Arrows go from each dot to the right and "
       "upwards. The upward arrows in the columns p equal to 1 and 3 are coloured and carry a minus sign. Dashed "
       "diagonals join the dots with p plus q equal to 1, 2 and 3, and they are labelled Tot with these degrees.")

DX, DY = 1.05, 0.72


@figure("a10-chcx-total", size=(FULL, 3.1), alt=ALT)
def total(c):
    at = lambda p, q: (p * DX, q * DY)
    for n in (1, 2, 3):
        (x0, y0), (x1, y1) = at(-0.35, n + 0.35), at(n + 0.35, -0.35)
        c.segment((x0, y0), (x1, y1), color="muted", width=0.6, dash="dashed")
        c.label((x1 + 0.04, y1 - 0.02), rf"\operatorname{{Tot}}^{n}", pos="below right", size="footnotesize", color="muted")
    for p in range(M):
        for q in range(M):
            x, y = at(p, q)
            c.arrow((x + 0.09, y), (x + DX - 0.1, y), color="ink", width=0.6)
            c.arrow((x, y + 0.09), (x, y + DY - 0.1), color="accent" if p % 2 else "ink", width=0.8 if p % 2 else 0.6)
            if p % 2:
                c.label((x + 0.02, y + DY / 2), "-", pos="right", size="footnotesize", color="accent")
            c.point((x, y), r=2.2, color="ink")
    c.label((DX * 0.5, 3 * DY + 0.02), "d_I", pos="above", size="footnotesize")
    c.label((-0.02, DY * 3.5), r"d_{II}", pos="left", size="footnotesize")
    c.label((4 * DX + 0.25, 0), "p", pos="center")
    c.label((0, 4 * DY + 0.18), "q", pos="center")
