"""F1, Chapter 2, fig:quant-quantifier-grid. Two predicates on the grid of pairs from 1 to 5.

(a) x + y = 6: each column has a dot, no row is full. (b) x <= y: the row y = 5 is full. The program checks the
two quantifier statements on each grid.
"""

from mhb.figlib import FULL, figure, tint

N = range(1, 6)


def forall_exists(P):
    return all(any(P(x, y) for y in N) for x in N)


def exists_forall(P):
    return any(all(P(x, y) for x in N) for y in N)


def P_a(x, y):
    return x + y == 6


def P_b(x, y):
    return x <= y


assert forall_exists(P_a) and not exists_forall(P_a)
assert forall_exists(P_b) and exists_forall(P_b)
FULL_ROWS_B = [y for y in N if all(P_b(x, y) for x in N)]
assert FULL_ROWS_B == [5]

ALT = ("Two five by five grids of points with x across and y up. (a) Dots on the anti-diagonal where x plus y is 6: "
       "one in each column, and no full row. (b) Dots on and above the diagonal where x is at most y; the top row "
       "y equals 5 is full and is highlighted.")

S = 0.42


def grid(c, P, full_rows):
    for y in full_rows:
        c.rounded_rect(S * 0.6, S * y - 0.15, S * 5.4, S * y + 0.15, 0.08, color=None, fill=tint("accent", 0.8))
    for x in N:
        for y in N:
            if P(x, y):
                c.point((S * x, S * y), color="accent", r=2.6)
            else:
                c.point((S * x, S * y), color="muted", hollow=True, r=1.6)
    for k in N:
        c.label((S * k, S * 0.35), str(k), pos="below", size="footnotesize")
        c.label((S * 0.35, S * k), str(k), pos="left", size="footnotesize")
    c.label((S * 3, S * -0.35), "x", pos="below")
    c.label((S * -0.3, S * 3), "y", pos="left")


@figure("f1-quantifier-grid", size=(FULL, 2.3), panels=2, alt=ALT)
def quant_grid(a, b):
    grid(a, P_a, [])
    a.caption = r"$x + y = 6$"
    grid(b, P_b, FULL_ROWS_B)
    b.caption = r"$x \le y$"
