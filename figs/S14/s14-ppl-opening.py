"""S14, Chapter 5, fig:ppl-opening. Three streets on a grid: the long streets y = 1/2 x + 1 and y = 1/2 x - 4 never
meet, and the short street y = -2x + 6 crosses both at right angles, at (2, 2) and (4, -2)."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import LINE, dot, line, meet, plane
from halo_plane import halo   # the numbers of the axes on white boxes: a line runs through them

H = Fraction(1, 2)
LONG = (1, -4)
SM, SB = -2, 6
BOX = (-1, 8, -5, 6)


@figure("s14-ppl-opening", size=(FULL * 0.6, 3.2), alt="A coordinate plane from -1 to 8 across and -5 to 6 up. Two long parallel lines rise gently to the right, y = one half x + 1 and y = one half x - 4. A short street y = -2x + 6 falls steeply from one long line to the other. It meets them at (2, 2) and (4, -2), and a square mark shows a right angle at each crossing.")
def opening(c):
    P = plane(halo(c), *BOX, ux=0.4, uy=0.4)
    assert H * SM == -1
    for b in LONG:
        line(c, P, H, b, BOX, label=f"y = \\tfrac{{1}}{{2}}x {'+' if b > 0 else '-'} {abs(b)}", at=7, pos="above left" if b > 0 else "below right")
    q1, q2 = meet(H, LONG[0], SM, SB), meet(H, LONG[1], SM, SB)
    assert q1 == (2, 2) and q2 == (4, -2)
    a, z = (Fraction(3, 2), SM * Fraction(3, 2) + SB), (Fraction(9, 2), SM * Fraction(9, 2) + SB)
    c.path([P(a), P(z)], color="ink", width=LINE * 1.4)
    c.label(P(z), "y = -2x + 6", pos="right", size="small", gap=2.5)
    for q, b in ((q1, LONG[0]), (q2, LONG[1])):
        dot(c, P, q, label=f"({q[0]}, {q[1]})", pos=160, check=(SM, SB), size="scriptsize")   # above the long line
        c.right_angle(P(q), P((q[0] + 1, q[1] + H)), P((q[0] - H, q[1] + 1)))
