"""S3, Chapter 11, fig:tws-check. Work back to check the eggs. The top row of machines goes forward: 6 goes into "times 3" and 18 comes out, then 18 goes into "take away 7" and 11 comes out. The bottom row runs from right to left with the opposite machines under them: 11 goes into "add 7" and 18 comes out, then 18 goes into "divide by 3" and 6 comes out.

Method: machine() of the school kit for the forward row; the back row is machine_box() with back=True at the same places, with arrows from right to left and the numbers over the belts. The code checks the forward and the back numbers.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid, machine, machine_box

from s3kit import check

W, GAP, YB = 1.4, 1.2, -1.7
FWD = [r"\times 3", "- 7"]
BACK = [r"\div 3", "+ 7"]


ALT = ("Two rows of machines. Top row, forward: 6 goes into a machine marked times 3 and 18 comes out; 18 goes into "
       "a machine marked minus 7 and 11 comes out at the right. Bottom row, back, with dashed machines and arrows "
       "to the left: 11 goes into plus 7 and 18 comes out; 18 goes into divide by 3 and 6 comes out at the left.")


@figure("s3-tws-check", size=(FULL, 2.0), alt=ALT)
def work_back(c):
    kid(c)
    check("forward", [6 * 3, 6 * 3 - 7], [18, 11])
    check("back", [11 + 7, (11 + 7) // 3], [18, 6])
    mids = machine(c, FWD, ["6", "18", "11"], w=W, gap=GAP)
    for i, op in enumerate(BACK):
        b = i * (GAP + W) + GAP
        machine_box(c, (b + W / 2, YB), op, W, back=True)
    for i, v in enumerate(["6", "18", "11"]):
        a = i * (GAP + W)
        c.arrow((a + GAP - (0.05 if i < len(BACK) else 0.0), YB), (a + (0.26 if i else 0.0), YB))
        c.label((mids[i], YB + 0.3), v, pos="above", size="large", color="accent", gap=1.5)
    c.text((-0.2, 0), "forward", pos="left", color="muted")
    c.text((-0.2, YB), "back", pos="left", color="muted")
