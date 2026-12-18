"""F5, Chapter 1, fig:rgm-division. The registers of the division program on 17 and 5, step by step (prop:rgm-div).

Each line is a register against the step t. R1 counts the 17 down. R2 and R3 trade the 5 back and forth: each time
R2 runs out, R0 gains 1 and R3 pours back into R2. At t = 124 the run halts with the quotient 3 in R0 and the
remainder 2 in R3. The program checks the run against the machine of f5kit: 124 steps, the final configuration
(9; 3, 0, 2, 2, 0), and quotient and remainder for all x <= 30 and 1 <= y <= 6.
"""

from f5kit import DIV, trace

from mhb.figlib import FILL, FULL, figure

TR = trace(DIV, 17, 5)
assert len(TR) == 125 and TR[-1] == (9, (3, 0, 2, 2, 0))
for x in range(31):
    for y in range(1, 7):
        r = trace(DIV, x, y)[-1][1]
        assert r[0] == x // y and r[3] == x % y, (x, y)

SX, SY = 25.0, 8.0
ALT = ("A plot of four registers against the step t from 0 to 124. R1 falls in steps from 17 to 0. R2 falls from 5 "
       "to 0 and climbs back three times, and R3 does the opposite. R0 climbs from 0 to 3, one unit each time R2 "
       "runs out. At the end R0 is 3 and R3 is 2.")
KEY = [r"R_0\text{: the quotient, ends at } 3", r"R_1\text{: } x = 17\text{, counted down}",
       r"R_2\text{: } y = 5\text{, counted down}", r"R_3\text{: poured back, ends at the remainder } 2"]


@figure("f5-rgm-division", size=(FULL, 2.4), alt=ALT)
def division(c):
    c.view(-0.4, 5.4, -0.35, 2.55)
    c.axes(0, 5.0, 0, 2.15, xlabel="t", ylabel="", xticks=[k / SX for k in range(0, 125, 25)] + [124 / SX],
           xticklabels=[str(k) for k in range(0, 125, 25)] + ["124"], yticks=[k / SY for k in (0, 5, 10, 15)],
           yticklabels=["0", "5", "10", "15"], grid=True)
    c.rounded_rect(2.45, 1.6, 5.35, 2.42, 0.05, color="white", width=0.1, fill="white", layer=FILL)
    for r in range(4):
        pts = []
        for t, (_, regs) in enumerate(TR):
            y = regs[r] / SY
            if pts:
                pts.append((t / SX, pts[-1][1]))
            pts.append((t / SX, y))
        c.polyline(pts, color=f"series{r + 1}", width=0.9)
        y = 2.3 - 0.2 * r
        c.path([(2.55, y), (2.8, y)], color=f"series{r + 1}", width=1.2)
        c.label((2.85, y), KEY[r], pos="right", size="footnotesize")
