"""S20, Chapter 4, fig:gsq-semicircle (04-gsq-middle.md).

The semicircle on a diameter of length a + c = 13 with a = 4, c = 9. Its radius is 6.5, the mean. The half chord at
the point P = (4, 0) has length sqrt(6.5^2 - 2.5^2) = 6 = sqrt(ac). The triangle with the diameter and the top Q of
the half chord has a right angle at Q.
"""
from mhb.figlib import figure

A, C = 4, 9
M = (A + C) / 2
H = (M ** 2 - (A - M) ** 2) ** 0.5
assert abs(H - 6) < 1e-12 and abs(H * H - A * C) < 1e-12
Q = (A, H)
assert abs(Q[0] * (Q[0] - (A + C)) + Q[1] ** 2) < 1e-12      # QO . QE = 0, the right angle at Q


@figure("s20-gsq-semicircle", size=(4.0, 2.25), alt="A semicircle over a diameter split into a part a equal to 4 on the left and c equal to 9 on the right. At the split point a vertical half chord of length 6 goes up to the circle. From the centre a dashed radius of length 6.5 goes straight up. Thin lines join the top of the half chord to both ends of the diameter.")
def semicircle(c):
    c.arc((M, 0), M, 0, 180, color="ink")
    c.segment((0, 0), (A + C, 0), color="ink")
    c.segment((A, 0), Q, color="accent", width=1.2)
    c.segment((M, 0), (M, M), color="muted", dash="dashed")
    c.segment((0, 0), Q, color="muted", width=0.5)
    c.segment(Q, (A + C, 0), color="muted", width=0.5)
    c.right_angle((A, 0), (A + C, 0), Q)
    c.point(Q, color="accent", r=2.0)
    c.label((A, H / 2), "\\sqrt{ac} = 6", pos="left", size="footnotesize", color="accent")
    c.label((M, M * 0.86), "\\tfrac{a + c}{2} = 6.5", pos="right", size="footnotesize", color="muted")
    c.brace((A, -0.3), (0, -0.3), "a = 4", size="footnotesize")
    c.brace((A + C, -0.3), (A, -0.3), "c = 9", size="footnotesize")
