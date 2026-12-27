"""F8 Chapter 8, fig:omty-prime. The prime model of ACF_0 inside three other models.

The box of the algebraic closure of Q stands on the left. Three boxes on the right stand for the algebraic closure
of Q(t), the field C and the algebraic closure of Q(t_1, t_2), with transcendence degrees 1, 2^aleph_0 and 2 over Q.
The program checks that the three boxes on the right do not overlap and that they lie to the right of the left box.
"""

from mhb.figlib import FULL, figure, tint

LEFT = (0.0, 0.9, 1.8, 1.7)  # x0, y0, x1, y1
RIGHT = [(4.0, 2.0, 6.6, 2.7), (4.0, 0.95, 6.6, 1.65), (4.0, -0.1, 6.6, 0.6)]
NAMES = [r"\overline{\mathbb{Q}(t)}", r"\mathbb{C}", r"\overline{\mathbb{Q}(t_1, t_2)}"]

assert all(b[3] < a[1] for a, b in zip(RIGHT, RIGHT[1:]))
assert LEFT[2] < min(r[0] for r in RIGHT)

ALT = ("On the left a box with the algebraic closure of the rationals. Three arrows go from it to three boxes on the "
       "right: the algebraic closure of Q(t), the complex numbers, and the algebraic closure of Q(t1, t2). Each "
       "arrow is an elementary embedding.")


def mid(b):
    return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)


@figure("f8-omty-prime", size=(FULL * 0.8, 1.8), alt=ALT)
def prime(c):
    c.rounded_rect(*LEFT, 0.15, fill=tint("accent", 0.8), color="accent", width=0.7)
    c.label(mid(LEFT), r"\overline{\mathbb{Q}}", pos="center", size="footnotesize")
    c.text((mid(LEFT)[0], LEFT[1]), "prime model", pos="below", size="scriptsize", gap=3)
    for b, n in zip(RIGHT, NAMES):
        c.rounded_rect(*b, 0.15, color="muted", width=0.6)
        c.label(mid(b), n, pos="center", size="footnotesize")
        c.arrow((LEFT[2] + 0.1, mid(LEFT)[1]), (b[0] - 0.1, mid(b)[1]), color="ink", width=0.6)
