"""F1, Chapter 2, fig:quant-unique-point. Truth sets on the number line with no, one and two points.

The program solves x^2 = -1, 2x + 1 = 7 and x^2 = 4 over the integers in a window and checks the counts 0, 1, 2
(the real solutions of these three equations are integers or do not exist).
"""

from mhb.figlib import FULL, figure, tint

WINDOW = range(-4, 5)
EQS = [
    (lambda x: x * x == -1, r"$x^2 = -1$"),
    (lambda x: 2 * x + 1 == 7, r"$2x + 1 = 7$"),
    (lambda x: x * x == 4, r"$x^2 = 4$"),
]
SOLS = [[x for x in WINDOW if f(x)] for f, _ in EQS]
assert SOLS == [[], [3], [-2, 2]]

ALT = ("Three number lines from minus 4 to 4. (a) No point is marked. (b) The point 3 is marked. (c) The points minus 2 "
       "and 2 are marked.")


def line(c, sols, caption, note):
    c.number_line(-4, 4, 1, labels=True, every=1, size="scriptsize")
    for x in sols:
        c.point((x, 0), color="accent", r=2.8)
    c.text((0, 0.75), note, pos="center", size="footnotesize")
    c.caption = caption


@figure("f1-unique-point", size=(FULL, 1.15), panels=3, alt=ALT)
def unique(a, b, c):
    line(a, SOLS[0], EQS[0][1], "no point")
    line(b, SOLS[1], EQS[1][1], "exactly one point")
    line(c, SOLS[2], EQS[2][1], "two points")
