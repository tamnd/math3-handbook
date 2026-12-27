"""C7, Chapter 7, fig:tuni-opening. Six shifts as intervals of a day with eight hours, and a cheapest plan.

The program finds the cheapest plan by trying all plans with at most 5 people on a shift, and checks the cost 57 and
the people in each hour."""

from itertools import product

from mhb.figlib import FULL, figure, tint

SHIFTS = {"A": (1, 4, 9), "B": (3, 6, 8), "C": (5, 8, 9), "D": (1, 2, 5), "E": (4, 5, 4), "F": (6, 8, 7)}
NEED = [2, 2, 3, 5, 4, 3, 3, 2]


def staff(plan):
    return [sum(k for k, (a, b, _) in zip(plan, SHIFTS.values()) if a <= h <= b) for h in range(1, 9)]


def cost(plan):
    return sum(k * s[2] for k, s in zip(plan, SHIFTS.values()))


GOOD = [p for p in product(range(6), repeat=6) if all(s >= n for s, n in zip(staff(p), NEED))]
BEST = min(cost(p) for p in GOOD)
PLAN = (2, 1, 1, 0, 2, 2)
assert BEST == 57 and PLAN in GOOD and cost(PLAN) == 57
HERE = staff(PLAN)
assert HERE == [2, 2, 3, 5, 4, 4, 3, 3]

ALT = ("Eight columns for the hours 1 to 8. Six bars show the shifts: A covers the hours 1 to 4, B 3 to 6, C 5 to 8, D 1 to 2, E 4 to 5 "
       "and F 6 to 8. On the right are the pay 9, 8, 9, 5, 4, 7 and the people 2, 1, 1, 0, 2, 2. The bar of D is empty. Two rows at the "
       "bottom show the people needed, 2, 2, 3, 5, 4, 3, 3, 2, and the people there, 2, 2, 3, 5, 4, 4, 3, 3.")


@figure("c7-tuni-opening", size=(FULL, 2.6), alt=ALT, aspect="auto")
def opening(c):
    c.view(-2.0, 11.2, -2.7, 7.2)
    for h in range(9):
        c.segment((h, -2.3), (h, 6.1), color="light", width=0.4)
    for h in range(1, 9):
        c.label((h - 0.5, 6.6), str(h), pos="center", size="footnotesize", color="muted")
    c.text((-0.25, 6.6), "hour", pos="left", size="footnotesize", color="muted")
    c.text((9.0, 6.6), "pay", pos="center", size="footnotesize", color="muted")
    c.text((10.4, 6.6), "people", pos="center", size="footnotesize", color="muted")
    for i, ((name, (a, b, pay)), k) in enumerate(zip(SHIFTS.items(), PLAN)):
        y = 5.4 - i
        c.polygon([(a - 1 + 0.06, y - 0.3), (b - 0.06, y - 0.3), (b - 0.06, y + 0.3), (a - 1 + 0.06, y + 0.3)],
                  fill=tint("accent", 0.55) if k else "white", color="accent" if k else "muted", width=0.8)
        c.label((-0.25, y), name, pos="left")
        c.label((9.0, y), str(pay), pos="center")
        c.label((10.4, y), str(k), pos="center")
    c.segment((-1.9, -0.35), (11.0, -0.35), color="muted", width=0.5)
    for y, name, row in ((-1.0, "needed", NEED), (-1.95, "there", HERE)):
        c.text((-0.25, y), name, pos="left", size="footnotesize")
        for h, k in enumerate(row):
            c.label((h + 0.5, y), str(k), pos="center", size="footnotesize")
