"""F13, Chapter 11, fig:pdic-girard-hirst. The example function with its true numbers, and the order X.
"""

from functools import cmp_to_key

from mhb.figlib import FULL, figure

FIRST = [2, 0, 5, 3]


def f(j):
    return FIRST[j] if j < 4 else 2 * j


LAST = 8


def true_at(n, s):
    return all(f(k) > f(n) for k in range(n + 1, s + 1))


def below(m, n):
    """m below n in the order X."""
    return true_at(n, m) if n < m else not true_at(m, n)


FAR = 40   # from 4 on the values rise, so a longer look changes nothing
TRUE = [n for n in range(LAST + 1) if true_at(n, FAR)]
assert TRUE == [1, 3, 4, 5, 6, 7, 8]
ORDER = sorted(range(LAST + 1), key=cmp_to_key(lambda a, b: -1 if below(a, b) else 1))
assert ORDER == [0, 2, 8, 7, 6, 5, 4, 3, 1]
assert all(below(a, b) for i, a in enumerate(ORDER) for b in ORDER[i + 1:])

HI = 3.3
ALT = ("Above, a graph with the numbers 0 to 8 on the horizontal axis and the values of f as dots: 2, 0, 5, 3, 8, 10, 12, 14, 16. The dots at 0 and 2 are white, the others are full and colored. "
       "From each full dot a thin level line goes to the right, and no dot lies below it to the right. Below, a line with the same numbers in the order X, from left to right: 0, 2, dots, 8, 7, 6, 5, 4, 3, 1. "
       "The numbers 0 and 2 are white. Curved arrows lead from 1 at the right end to 3, to 4, to 5 and so on to the left.")


@figure("f13-pdic-girard-hirst", size=(FULL, HI), alt=ALT)
def girard_hirst(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    x0, x1, y0, dy = 1.6, w - 1.0, 2.95, 0.29
    dx = (x1 - x0) / LAST
    c.segment((x0 - 0.4, y0), (x1 + 0.5, y0), color="muted", width=0.5)
    c.segment((x0 - 0.4, y0), (x0 - 0.4, y0 + dy * 17), color="muted", width=0.5)
    for v in (0, 5, 10, 15):
        c.segment((x0 - 0.48, y0 + dy * v), (x0 - 0.4, y0 + dy * v), color="muted", width=0.5)
        c.label((x0 - 0.75, y0 + dy * v), str(v), pos="center", size="footnotesize", color="muted")
    c.label((x0 - 0.75, y0 + dy * 17.1), "f(j)", pos="center", size="footnotesize", color="muted")
    for j in range(LAST + 1):
        x, y, t = x0 + dx * j, y0 + dy * f(j), j in TRUE
        c.label((x, y0 - 0.32), str(j), pos="center", size="footnotesize")
        if t:
            c.segment((x, y), (x1 + 0.5, y), color="light", width=0.8)
    for j in range(LAST + 1):
        c.point((x0 + dx * j, y0 + dy * f(j)), color="accent" if j in TRUE else "ink", hollow=j not in TRUE, r=2.3)
    c.label((x1 + 0.72, y0 - 0.32), "j", pos="center", size="footnotesize", color="muted")
    y, slots = 0.65, len(ORDER)
    at = {n: x0 + (x1 - x0) * (i + (i >= 2)) / slots for i, n in enumerate(ORDER)}
    gap = x0 + (x1 - x0) * 2 / slots
    c.segment((x0 - 0.4, y), (gap - 0.35, y), color="muted", width=0.5)
    c.segment((gap + 0.35, y), (x1 + 0.4, y), color="muted", width=0.5)
    c.label((gap, y), r"\cdots", pos="center", size="small", color="muted")
    c.label((x0 - 0.85, y), "X", pos="center", size="small")
    for n in ORDER:
        c.point((at[n], y), color="accent" if n in TRUE else "ink", hollow=n not in TRUE, r=2.3)
        c.label((at[n], y - 0.38), str(n), pos="center", size="footnotesize")
    for a, b in zip(TRUE, TRUE[1:]):
        m, r = (at[a] + at[b]) / 2, (at[a] - at[b]) / 2
        assert r > 0
        c.arc((m, y + 0.05), r * 0.86, 25, 155, color="accent", width=0.8, arrow="->")
