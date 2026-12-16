"""F2, Chapter 10, fig:pa-q-countermodel. The model of Q with two new points a and b, each its own successor, and the
table of x + y on the kinds of elements.

The program computes the table from the definition in the proof of prop:pa-q-not-commutative and checks Q4 and Q5
on a sample of elements, and that a + b differs from b + a.
"""

from mhb.figlib import FULL, figure

NEW = ("a", "b")


def succ(x):
    return x if x in NEW else x + 1


def add(x, y):
    if y in NEW:
        return y
    if x in NEW:
        return x
    return x + y


SAMPLE = [0, 1, 2, 5, "a", "b"]
assert all(add(x, 0) == x for x in SAMPLE)
assert all(add(x, succ(y)) == succ(add(x, y)) for x in SAMPLE for y in SAMPLE)
assert add("a", "b") == "b" and add("b", "a") == "a"

ROWS = [("n", ["n + m", "a", "b"]), ("a", ["a", "a", "b"]), ("b", ["b", "a", "b"])]
assert [add(x, y) for x, y in [("a", 3), ("a", "a"), ("a", "b"), ("b", 3), ("b", "a"), ("b", "b")]] == \
    ["a", "a", "b", "b", "a", "b"]

ALT = ("Left: points 0, 1, 2, 3 joined by successor arrows, followed by dots, and two separate points a and b, each "
       "with a loop arrow to itself. Right: a table of x plus y, with rows n, a, b for x and columns m, a, b for y. "
       "Row n reads n plus m, a, b. Row a reads a, a, b. Row b reads b, a, b. The entries a plus b equal to b and b "
       "plus a equal to a are marked in accent.")

H_IN = 1.45


@figure("f2-pa-q-countermodel", size=(FULL, H_IN), alt=ALT)
def q_countermodel(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = 2.3
    for k in range(4):
        c.point((0.5 + 0.9 * k, y), label=rf"{k}", pos="below", size="footnotesize")
        c.arrow((0.62 + 0.9 * k, y), (1.28 + 0.9 * k, y), color="muted", width=0.5)
    c.label((4.25, y), r"\cdots", pos="center", size="footnotesize")
    for x, name in ((1.4, "a"), (3.2, "b")):
        p = (x, 0.75)
        c.point(p, label=name, pos="below", color="accent", size="footnotesize")
        c.arc((x, 1.05), 0.28, -60, 240, color="muted", width=0.5, arrow="->")
    # table
    x0, y0, dx, dy = 6.4, 2.75, 1.45, 0.6
    c.label((x0, y0), r"x + y", pos="center", size="footnotesize")
    for j, h in enumerate(["m", "a", "b"]):
        c.label((x0 + dx * (j + 1), y0), h, pos="center", size="footnotesize")
    c.segment((x0 - 0.6, y0 - 0.3), (x0 + 3.5 * dx, y0 - 0.3), color="muted", width=0.4)
    c.segment((x0 + 0.6, y0 + 0.3), (x0 + 0.6, y0 - 0.3 - 3 * dy), color="muted", width=0.4)
    for i, (rname, cells) in enumerate(ROWS):
        yy = y0 - dy * (i + 1)
        c.label((x0, yy), rname, pos="center", size="footnotesize")
        for j, v in enumerate(cells):
            hot = (rname, j) in (("a", 2), ("b", 1))
            c.label((x0 + dx * (j + 1), yy), v, pos="center", size="footnotesize", color="accent" if hot else "ink")
