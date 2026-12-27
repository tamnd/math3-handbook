"""C9, Chapter 10, fig:latw-dual. The running lattice L and its dual, scaled by 11.

L = {(x, y) : y = 3x (mod 11)} and 11 L* = {(u, v) : u + 3v = 0 (mod 11)}. The program asserts that the turn by a
right angle, (x, y) -> (-y, x), maps L onto 11 L* in the window, that <w, v> is an integer for w = (3, -1)/11 and
every v in L, and that the lines <w, x> = j are 11 / sqrt(10) = 3.48 apart.
"""

from math import hypot

from mhb.figlib import figure, style

X0, X1, Y0, Y1 = -8.5, 8.5, -7, 7
L = [(x, y) for x in range(-8, 9) for y in range(-7, 8) if (y - 3 * x) % 11 == 0]
D = [(u, v) for u in range(-8, 9) for v in range(-7, 8) if (u + 3 * v) % 11 == 0]
assert {(-y, x) for (x, y) in L if abs(y) <= 7 and abs(x) <= 7} <= set(D)
assert {(v, -u) for (u, v) in D if abs(u) <= 7 and abs(v) <= 7} <= set(L)
assert all((3 * x - y) % 11 == 0 for (x, y) in L)
assert abs(11 / hypot(3, 1) - 3.4785) < 1e-4
JS = sorted({(3 * x - y) // 11 for (x, y) in L})
assert JS == [-2, -1, 0, 1, 2]

ALT = ("Dots of the lattice L and accent rings of the dual lattice scaled by 11, in a window around the origin. "
       "Five parallel grey lines of slope 3, the lines where the dual vector w takes the values -2 to 2, pass "
       "through every dot. The lines for 0, 1 and 2 are marked.")


@figure("c9-latw-dual", size=(4.28, 3.52), alt=ALT)
def dual(c):
    c.view(X0, X1, Y0, Y1)
    c.segment((X0, 0), (X1, 0), color="light", width=style.GRID)
    c.segment((0, Y0), (0, Y1), color="light", width=style.GRID)
    for j in JS:
        c.line((11 * j / 3, 0), (11 * j / 3 + 1, 3), color="muted", width=style.CONSTR)
    for p in D:
        c.point(p, color="accent", hollow=True, r=2.6)
    for p in L:
        c.point(p, color="ink", r=1.5)
    for j in (0, 1, 2):
        y = 6.2 if j < 2 else -1.4
        c.label(((11 * j + y) / 3, y), str(j), pos="right", size="footnotesize", halo=True, gap=3)
    c.arrow((0, 0), (3, -1), color="accent", width=style.VECTOR)
    c.label((3, -1), "11w", pos="below", color="accent", size="footnotesize", halo=True)
