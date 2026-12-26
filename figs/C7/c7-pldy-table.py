"""C7, Chapter 2, fig:pldy-table. The rules for the dual of a linear program that maximizes.

The program checks the rules by weak duality on small numbers: for each kind of row and each allowed sign of its
multiplier y, the product y (b - ax) is at least 0, and for each kind of unknown x and its dual row, the product
(yA - c) x is at least 0. The sum of these products is yb - cx, so the rules give an upper bound. It also checks that
no larger set of signs would do."""

from mhb.figlib import FULL, figure, tint

VALS = (-2, -1, 0, 1, 2)
OK = {"<=": lambda t: t <= 0, "=": lambda t: t == 0, ">=": lambda t: t >= 0, "free": lambda t: True}
ROWS = [("<=", ">="), ("=", "free"), (">=", "<=")]      # sign of ax - b, sign of y
COLS = [(">=", ">="), ("free", "="), ("<=", "<=")]      # sign of x, sign of yA - c
for kind, sign in ROWS:
    good = {y for y in VALS if all(y * -s >= 0 for s in VALS if OK[kind](s))}
    assert good == {y for y in VALS if OK[sign](y)}
for kind, sign in COLS:
    good = {d for d in VALS if all(d * x >= 0 for x in VALS if OK[kind](x))}
    assert good == {d for d in VALS if OK[sign](d)}

LEFT = [(r"a_i x \le b_i", r"y_i \ge 0"), (r"a_i x = b_i", r"y_i \text{ free}"), (r"a_i x \ge b_i", r"y_i \le 0")]
RIGHT = [(r"x_j \ge 0", r"yA_j \ge c_j"), (r"x_j \text{ free}", r"yA_j = c_j"), (r"x_j \le 0", r"yA_j \le c_j")]

ALT = ("Two tables with two columns, primal (max) and dual (min). Left table: the row a_i x at most b_i goes with y_i at least "
       "0, the equation a_i x = b_i with y_i free, the row a_i x at least b_i with y_i at most 0. Right table: x_j at "
       "least 0 goes with yA_j at least c_j, x_j free with the equation yA_j = c_j, x_j at most 0 with yA_j at most "
       "c_j.")


def table(c, rows):
    c.view(0, 4, -0.15, 4.1)
    c.polygon([(0, 1), (4, 1), (4, 2), (0, 2)], fill=tint("accent", 0.88), color=None)
    for y in (0, 3, 4):
        c.segment((0, y), (4, y), color="ink", width=0.8)
    c.text((1, 3.5), "primal (max)", pos="center", size="footnotesize")
    c.text((3, 3.5), "dual (min)", pos="center", size="footnotesize")
    for i, (p, d) in enumerate(rows):
        c.label((1, 2.5 - i), p, pos="center", size="footnotesize")
        c.arrow((1.8, 2.5 - i), (2.2, 2.5 - i), color="muted", width=0.8)
        c.label((3, 2.5 - i), d, pos="center", size="footnotesize")


@figure("c7-pldy-table", size=(FULL, 1.75), panels=2, aspect="auto", alt=ALT)
def rules(a, b):
    table(a, LEFT)
    a.caption = "rows of the primal"
    table(b, RIGHT)
    b.caption = "unknowns of the primal"
