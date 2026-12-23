"""T5, Chapter 5, fig:lext-krasner. The three cube roots of 2 over Q_2 and the open disk around one of them.

The distance of two of the roots is |cbrt 2| |1 - zeta|. The program checks that the norm 3 of 1 - zeta is odd, so
that all distances are 2^(-1/3). The points are the corners of a triangle with equal sides.
"""

from math import cos, hypot, pi, sin

from mhb.figlib import FULL, figure, tint

NORM = 1 + 1 + 1          # x^2 + x + 1 at x = 1, the norm of 1 - zeta
assert NORM % 2 == 1
R = 2.0
A, A1, A2 = (0.0, 0.0), (R * cos(pi / 6), R * sin(pi / 6)), (R * cos(pi / 6), -R * sin(pi / 6))
assert abs(hypot(A1[0] - A2[0], A1[1] - A2[1]) - R) < 1e-9
B = (-0.75, 0.55)
assert hypot(*B) < R

ALT = ("A circle drawn with dashes around the point a, which passes through the two points a' and a''. The three points "
       "have equal distances 2^(-1/3). Inside the circle there is another point b near a, and a text says that K(b) "
       "contains K(a).")


@figure("t5-lext-krasner", size=(FULL * 0.9, 2.5), aspect="equal", alt=ALT)
def plot(c):
    c.view(-2.2, 6.2, -2.15, 2.15)
    c.circle(A, R, color="accent", width=1.0, dash="dashed", fill=tint("accent", 0.88))
    c.segment(A, A1, color="ink", width=0.8)
    c.segment(A, A2, color="ink", width=0.8)
    c.segment(A1, A2, color="ink", width=0.8)
    c.segment(A, B, color="accent", width=1.3)
    c.point(A, color="ink", r=2.6)
    c.point(A1, color="ink", r=2.6)
    c.point(A2, color="ink", r=2.6)
    c.point(B, color="accent", r=2.6)
    c.label((-0.1, -0.05), r"a = \sqrt[3]2", pos="below left", size="footnotesize")
    c.label((A1[0] + 0.05, A1[1]), r"a' = a\zeta", pos="right", size="footnotesize")
    c.label((A2[0] + 0.05, A2[1]), r"a'' = a\zeta^2", pos="right", size="footnotesize")
    c.label(B, "b", pos="above left", size="footnotesize", color="accent")
    c.label((A1[0] - 0.05, 0), "2^{-1/3}", pos="left", size="scriptsize", color="muted")
    c.label((4.0, 1.25), r"\lvert b - a \rvert < 2^{-1/3}", pos="right", size="footnotesize")
    c.label((4.0, 0.0), r"K(a) \subseteq K(b)", pos="right", size="footnotesize")
    c.arrow((4.9, 0.95), (4.9, 0.35), color="ink", width=1.0)
