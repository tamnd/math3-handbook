"""T8, Chapter 9, fig:dsub-two-coordinates. The traces of the plane 6x_1 + 10x_2 + 15x_3 = 0 on x_2 = 0 and x_1 = 0.

On x_2 = 0 the trace is 6x_1 + 15x_3 = 0, the line through (5, 0, -2); on x_1 = 0 it is 10x_2 + 15x_3 = 0, the line
through (0, 3, -2). The program checks the numbers of Example 9.6: H = 15, g_1 = 3, g_2 = 5, and the denominators
5 >= sqrt(15) > 3.
"""

from math import gcd, sqrt

from mhb.figlib import figure

N = (6, 10, 15)
H = max(N)
assert gcd(gcd(*N[:2]), N[2]) == 1 and H == 15
G1, G2 = gcd(N[0], N[2]), gcd(N[1], N[2])
assert (G1, G2) == (3, 5) and G1 * G2 <= H
Q1, Q2 = N[2] // G1, N[2] // G2
assert (Q1, Q2) == (5, 3) and Q1 >= sqrt(H) > Q2 and int(sqrt(H) * 100) == 387
assert 6 * 5 + 15 * -2 == 0 and 10 * 3 + 15 * -2 == 0
R = 7


def lattice_on(a, b):
    """The integer points (s, t) with |s|, |t| <= R on the line a s + 15 t = 0."""
    return [(s, t) for s in range(-R, R + 1) for t in range(-R, R + 1) if a * s + N[2] * t == 0]


LEFT, RIGHT = lattice_on(N[0], 0), lattice_on(N[1], 0)
assert LEFT == [(-5, 2), (0, 0), (5, -2)] and RIGHT == [(-6, 4), (-3, 2), (0, 0), (3, -2), (6, -4)]

ALT = ("Two panels, each a square grid of integer points from -7 to 7. Left, with the axes x_1 and x_3, the line "
       "6x_1 + 15x_3 = 0 passes through the integer points (-5, 2), (0, 0) and (5, -2), five steps apart. Right, with "
       "the axes x_2 and x_3, the line 10x_2 + 15x_3 = 0 passes through (-6, 4), (-3, 2), (0, 0), (3, -2) and (6, -4), "
       "three steps apart.")


@figure("t8-dsub-two-coordinates", size=(5.3, 2.6), panels=2, alt=ALT)
def plot(a, b):
    for c, coef, pts, xl, name, cap, at in ((a, N[0], LEFT, "x_1", "(5, 0, -2)", "$x_2 = 0$", (5, -2)),
                                       (b, N[1], RIGHT, "x_2", "(0, 3, -2)", "$x_1 = 0$", (3, -2))):
        c.caption = cap
        c.view(-R - 0.6, R + 1.2, -R - 0.6, R + 1.0)
        c.scatter([(s, t) for s in range(-R, R + 1) for t in range(-R, R + 1)], color="muted", r=0.7)
        c.axes(-R, R, -R, R, xlabel=xl, ylabel="x_3", xticks=[-5, 5], yticks=[-5, 5], over=0.6)
        c.segment((-R, R * coef / N[2]), (R, -R * coef / N[2]), color="accent", width=1.0)
        for p in pts:
            c.point(p, color="accent", r=1.7)
        c.label(at, name, pos="below right", size="footnotesize", halo=True)
