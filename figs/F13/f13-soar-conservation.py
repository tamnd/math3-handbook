"""F13, Chapter 10, fig:soar-conservation. A model of arithmetic with strange numbers and some sets that formulas define.

A number of the model is a pair (k, n): (0, n) is the true number n, and (1, n) is c + n for a strange even number c and an integer n.
"""

from mhb.figlib import FULL, figure, tint

TRUE = [(0, n) for n in range(7)]
STRANGE = [(1, n) for n in range(-3, 4)]
C = (1, 0)
ROWS = [("x < 5", lambda p: p < (0, 5)), (r"\exists y \; x = y + y", lambda p: p[1] % 2 == 0), ("x < c", lambda p: p < C)]
MEMBERS = [[p for p in TRUE + STRANGE if f(p)] for _, f in ROWS]
assert [len(m) for m in MEMBERS] == [5, 7, 10]
assert MEMBERS[1] == [(0, 0), (0, 2), (0, 4), (0, 6), (1, -2), (1, 0), (1, 2)]
assert all(set(m) != set(TRUE) for m in MEMBERS)   # no row is the set of the true numbers

HI = 2.08
ALT = ("In the top row the numbers of a model stand on a line. On the left are the true numbers from 0 to 6 with "
       "dots after them. On the right, after a gap, are strange numbers from c minus 3 to c plus 3 with dots on "
       "both sides, where c is even, and only c minus 2, c and c plus 2 have their names written. Below are "
       "three rows with a formula at the left, and the number c is a parameter of the third one. The numbers "
       "that satisfy it have dark dots, and the others have small white ones. The formula x less than 5 gives "
       "five true numbers. The formula for the even numbers gives every second number on both sides. The formula "
       "x less than c gives all true numbers and the strange ones below c. In the last row, below a dashed line, "
       "all true numbers and no others have crosses, and at the left stand the words no formula.")


@figure("f13-soar-conservation", size=(FULL, HI), alt=ALT)
def conservation(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    d = 0.55

    def X(p):
        return 3.0 + d * p[1] if p[0] == 0 else 10.35 + d * p[1]

    top = H - 1.0
    c.rounded_rect(X((0, 0)) - 0.35, 0.1, X((0, 6)) + 0.75, H - 0.05, 0.15, color="muted", width=0.4, fill=tint("accent", 0.93), layer=0)
    c.text((X((0, 3)) + 0.2, H - 0.35), "true numbers", size="footnotesize", color="muted")
    c.text((X(C), H - 0.35), "strange numbers", size="footnotesize", color="muted")
    for n in range(7):
        c.label((X((0, n)), top), str(n), pos="center", size="footnotesize")
    for n, t in ((-2, "c-2"), (0, "c"), (2, "c+2")):
        c.label((X((1, n)), top), t, pos="center", size="footnotesize")

    def dots(y):
        for x in (X((0, 6)) + 0.45, X((1, -3)) - 0.45, X((1, 3)) + 0.45):
            c.label((x, y), r"\cdots", pos="center", size="footnotesize", color="muted")

    dots(top)
    ys = [top - 0.85, top - 1.6, top - 2.35, top - 3.45]
    for (t, _), m, y in zip(ROWS, MEMBERS, ys):
        c.label((0.05, y), t, pos="right", size="small", gap=0)
        dots(y)
        for p in TRUE + STRANGE:
            if p in m:
                c.point((X(p), y), color="accent", r=2.6)
            else:
                c.point((X(p), y), color="muted", hollow=True, r=1.3)
    c.segment((0.05, top - 2.9), (W - 0.05, top - 2.9), color="muted", width=0.6, dash="dashed")
    y = ys[-1]
    c.text((0.05, y), "no formula", pos="right", size="small", gap=0)
    dots(y)
    for p in TRUE + STRANGE:
        if p in TRUE:
            for s in (-1, 1):
                c.segment((X(p) - 0.09, y - 0.09 * s), (X(p) + 0.09, y + 0.09 * s), width=1.0)
        else:
            c.point((X(p), y), color="muted", hollow=True, r=1.3)
