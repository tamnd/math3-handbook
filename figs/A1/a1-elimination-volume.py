"""A1, Chapter 7, fig:elimination-volume. Elimination as two shears that keep the area 5.

The rows (2, 1) and (1, 3). (a) The parallelogram on the rows. (b) R2 -> R2 - 1/2 R1 gives (0, 5/2): the tip of the
second row moves along a line parallel to the first row. (c) R1 -> R1 - 2/5 R2 gives (2, 0): a rectangle with the
pivots 2 and 5/2 as sides. The method: the program applies the two row operations in exact fractions, checks the
area 5 after each step, and draws the shape of the step before dashed, with an arrow
for the move of the tip along a line parallel to the other row.
"""

from fractions import Fraction as F

from c7kit import det2

from mhb.figlib import FULL, figure, style

R1, R2 = (F(2), F(1)), (F(1), F(3))
S2 = (R2[0] - F(1, 2) * R1[0], R2[1] - F(1, 2) * R1[1])
S1 = (R1[0] - F(2, 5) * S2[0], R1[1] - F(2, 5) * S2[1])
assert S2 == (0, F(5, 2)) and S1 == (2, 0)
assert det2(R1, R2) == det2(R1, S2) == det2(S1, S2) == 5
STEPS = [(R1, R2, None), (R1, S2, (R2, S2)), (S1, S2, (R1, S1))]     # the rows, and the move of a tip


ALT = ("Each panel shows a shaded shape marked 5 on arrows r1 and r2. (a) A parallelogram. (b) r2 now points "
       "straight up; an arrow shows its tip sliding parallel to r1, the old shape dashed. (c) A rectangle, r1 flat "
       "and r2 upright; an arrow shows the tip of r1 sliding down, the old shape dashed.")


@figure("a1-elimination-volume", size=(FULL, 1.75), panels=3, alt=ALT)
def elimination(a, b, c):
    for k, (cv, (r1, r2, move)) in enumerate(zip((a, b, c), STEPS, strict=True)):
        cv.view(-0.5, 3.7, -0.4, 4.3)
        p, q = [tuple(float(x) for x in r) for r in (r1, r2)]
        cv.region([(0, 0), p, (p[0] + q[0], p[1] + q[1]), q], color="accent", k=0.8, edge="ink", width=style.CTRL)
        cv.arrow((0, 0), p, label=r"\mathbf{r}_1", pos="below right" if p[1] > 0 else "below")
        cv.arrow((0, 0), q, label=r"\mathbf{r}_2", pos="left")
        if k:                         # the shape of the step before, dashed, and the move of the tip
            o1, o2 = [tuple(float(x) for x in r) for r in STEPS[k - 1][:2]]
            cv.polygon([(0, 0), o1, (o1[0] + o2[0], o1[1] + o2[1]), o2], color="muted", width=style.CTRL,
                       dash="dashed")
            s, t = [tuple(float(x) for x in r) for r in move]
            cv.arrow(s, t, color="accent", width=style.CTRL)
        cv.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), "5", pos="center")
    a.caption = "the rows"
    b.caption = r"$R_2 \to R_2 - \tfrac12 R_1$"
    c.caption = r"$R_1 \to R_1 - \tfrac25 R_2$"
