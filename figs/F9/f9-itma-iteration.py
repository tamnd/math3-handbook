"""F9, Chapter 9, fig:itma-iteration. The tower of the models of an iteration, and a real that appears early."""

from mhb.figlib import FULL, figure, tint

BARS = [(0.0, "M", "0"), (2.0, "M[G_1]", "1"), (5.6, r"M[G_\beta]", r"\beta"), (8.0, r"M[G_{\beta + 1}]", r"\beta + 1"),
        (11.8, r"M[G_\kappa]", r"\kappa")]
START, REAL_Y = 5.6, 1.15


def height(x):
    return 0.7 + 0.17 * x


assert REAL_Y < height(START) and REAL_Y > height(2.0)        # the real is new after the step 1 and is there at beta

ALT = ("A region that grows from left to right, cut by five vertical lines. They are the models M, M[G_1], "
       "M[G_beta], M[G_(beta + 1)] and M[G_kappa], with the steps 0, 1, beta, beta + 1 and kappa below. An arrow with "
       "the label H_beta goes from the third to the fourth. A point with the words a real lies on the line of "
       "M[G_beta], higher than the top of the line of M[G_1]. A dashed line joins it to a point on the last line.")


@figure("f9-itma-iteration", size=(FULL * 0.95, 2.3), alt=ALT)
def iteration(c):
    end = BARS[-1][0]
    c.polygon([(0, 0), (end, 0), (end, height(end)), (0, height(0))], color="muted", width=0.5,
              fill=tint("accent", 0.9))
    for x, name, step in BARS:
        c.segment((x, 0), (x, height(x)), color="ink", width=1.1)
        c.label((x, height(x) + 0.08), name, pos="above", size="footnotesize")
        c.label((x, -0.35), step, pos="center", size="footnotesize", color="muted")
    for x in (3.8, 9.9):
        c.label((x, height(x) + 0.35), r"\cdots", pos="center", size="footnotesize")
        c.label((x, -0.35), r"\cdots", pos="center", size="footnotesize", color="muted")
    c.segment((5.75, 0.5), (7.85, 0.5), color="accent", width=1.1, arrow="->")
    c.label((6.8, 0.54), r"H_\beta", pos="above", size="footnotesize", color="accent")
    c.segment((START, REAL_Y), (end, REAL_Y), color="ink", width=0.7, dash="dashed")
    c.point((START, REAL_Y), r=2.6)
    c.point((end, REAL_Y), r=2.6)
    c.text((START - 0.1, REAL_Y), "a real", pos="left", size="footnotesize")
