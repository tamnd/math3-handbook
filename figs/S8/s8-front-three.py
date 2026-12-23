"""S8, front matter, fig:s8-front-three. One rule in three pictures: (a) rows of 1, 2 and 3 matchstick squares,
(b) the table of steps 1 to 4 and their matchsticks 4, 7, 10, 13, (c) the same pairs as points on a grid.

Method: the kit counts the matchsticks it draws; the table and the points use the rule 3 n + 1, and the code checks
that the drawn counts agree with it.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_front import check, matchstick_squares, plot_grid, table

STEPS = [1, 2, 3, 4]


def rule(n):
    return 3 * n + 1


ALT = ("(a) The pattern: step 1, step 2 and step 3, rows of 1, 2 and 3 squares of matchsticks. (b) The table: step "
       "1, 2, 3, 4 above sticks 4, 7, 10, 13. (c) The points: a grid 0 to 5 across and 0 to 16 up, with dots at 4, "
       "7, 10 and 13 above 1 to 4.")


@figure("s8-front-three", size=(FULL, 2.3), panels=3, ratios=(1.15, 1.1, 1.0), share=False, alt=ALT)
def front_three(pat, tab, grid):
    kid(pat)
    for k, n in enumerate([1, 2, 3]):
        y = -k * 1.55
        got = matchstick_squares(pat, n, at=(0, y))
        check(f"matchsticks of step {n}", got, rule(n))
        pat.text((-0.35, y + 0.5), f"step {n}", pos="left", size="normalsize")
    pat.caption = "the pattern"

    kid(tab)
    table(tab, [["step"] + [str(n) for n in STEPS], ["sticks"] + [str(rule(n)) for n in STEPS]], w=0.75,
          head=1.5)
    tab.caption = "the table"

    kid(grid)
    sy = 0.25
    plot_grid(grid, 5, 16, sy=sy, ystep=2, size="normalsize")
    for n in STEPS:
        grid.point((n, rule(n) * sy), r=2.6, color="accent")
    grid.caption = "the points"
