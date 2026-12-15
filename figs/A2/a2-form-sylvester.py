"""A2, Chapter 10, fig:form-sylvester. Two orthogonal bases of the form x^2 - y^2.

The regions Q > 0 (coloured) and Q < 0 (grey) of Q(x, y) = x^2 - y^2 are split by the lines y = x and y = -x.
The standard basis and the basis w_1 = (2, 1), w_2 = (1, 2) are both orthogonal for B(u, v) = u_1 v_1 - u_2 v_2.
The method: the program checks B(w_1, w_2) = 0, Q(w_1) = 3 and Q(w_2) = -3, so each basis has one vector in each
region, as the law of inertia says.
"""

from mhb.figlib import HALF, figure


def B(u, v):
    return u[0] * v[0] - u[1] * v[1]


e1, e2, w1, w2 = (1, 0), (0, 1), (2, 1), (1, 2)
assert B(e1, e2) == 0 and B(w1, w2) == 0
assert B(w1, w1) == 3 and B(w2, w2) == -3 and B(e1, e1) == 1 and B(e2, e2) == -1
R = 2.6

ALT = ("A square with its two diagonals drawn as lines through the centre. The left and right wedges are coloured, "
       "the top and bottom wedges are grey. Black arrows e1 to the right and e2 up. Coloured arrows w1 to (2, 1) in "
       "the right wedge and w2 to (1, 2) in the top wedge, mirror images in the diagonal.")


@figure("a2-form-sylvester", size=(HALF + 0.6, 2.8), alt=ALT)
def sylvester(c):
    c.view(-R, R, -R, R)
    c.region([(0, 0), (R, R), (R, -R)], color="accent")
    c.region([(0, 0), (-R, R), (-R, -R)], color="accent")
    c.region([(0, 0), (R, R), (-R, R)], color="muted", k=0.8)
    c.region([(0, 0), (R, -R), (-R, -R)], color="muted", k=0.8)
    c.line((0, 0), (1, 1), color="ink")
    c.line((0, 0), (1, -1), color="ink")
    c.arrow((0, 0), e1, label="e_1", pos="below")
    c.arrow((0, 0), e2, label="e_2", pos="left")
    c.arrow((0, 0), w1, color="accent", label="w_1", pos="right")
    c.arrow((0, 0), w2, color="accent", label="w_2", pos="above")
    c.text((-1.9, 0.35), "$Q > 0$")
    c.text((0, -1.95), "$Q < 0$")
