"""S8, Chapter 2, fig:grw-table. The table of the matchstick squares: steps 1 to 5 with 4, 7, 10, 13, 16 sticks,
the jumps +3 above the table, a gap of dots, and step 10 with 1 + 3 x 10 = 31 in a tinted column.

Method: the numbers come from the rule 3 n + 1; the code checks the jumps and step 10.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_grw import check, table

STEPS = [1, 2, 3, 4, 5]


def rule(n):
    return 3 * n + 1


check("step 10", rule(10), 31)


ALT = ("A table with two rows, step and sticks. Steps 1 to 5 have 4, 7, 10, 13 and 16 sticks, with arcs marked +3 "
       "above, going from each step to the next. Then a column with three dots, and a tinted last column: step 10, "
       "31 sticks, with 1 + 3 times 10 written under it.")


@figure("s8-grw-table", size=(FULL, 1.9), alt=ALT)
def tab(c):
    kid(c)
    w, head = 0.85, 1.6
    rows = [["step"] + [str(n) for n in STEPS] + ["", "10"],
            ["sticks"] + [str(rule(n)) for n in STEPS] + ["", "31"]]
    table(c, rows, w=w, head=head, shade=(7,))
    for k in range(len(STEPS) - 1):
        check("jump", rule(STEPS[k + 1]) - rule(STEPS[k]), 3)
        x0 = head + (k + 0.5) * w
        c.arc((x0 + w / 2, 0.02), w / 2 - 0.05, 20, 160, color="accent", width=0.7)
        c.label((x0 + w / 2, w / 2 - 0.01), "+3", pos="above", size="normalsize", color="accent")
    for j in range(3):
        c.point((head + 5 * w + 0.25 + j * 0.17, -1.05), r=1.2)
    c.label((head + 6.5 * w, -1.4), r"1 + 3 \times 10", pos="below", size="normalsize")
