"""D13, Chapter 12, fig:har-seats. A point of X in the proof of thm:har-shi, for p = 7, n = 3 and alpha = 0: the
point x = (0, 4, 1) of F_7^3, read as person i on seat x_i of a round table with the seats 0, ..., 6 in the clockwise
direction. Checked below: x lies on no hyperplane x_i - x_j = 0 or x_i - x_j = 1 (i < j) modulo 7, so it is in X; the
seat alpha - 1 = 6 is empty; and the empty seats in the clockwise order from seat 6 are 6, 2, 3, 5, named s_1 to s_4."""

import math

from mhb.figlib import figure

p, n = 7, 3
x = (0, 4, 1)                       # x[i - 1] is the seat of person i
for i in range(n):
    for j in range(i + 1, n):
        assert (x[i] - x[j]) % p != 0 and (x[i] - x[j] - 1) % p != 0
alpha = x[0]
assert alpha == 0
SEAT = {x[i]: i + 1 for i in range(n)}
start = (alpha - 1) % p
assert start not in SEAT
EMPTY = [s for s in ((start + k) % p for k in range(p)) if s not in SEAT]
assert EMPTY == [6, 2, 3, 5] and len(EMPTY) == p - n
NAME = {s: "s_%d" % (k + 1) for k, s in enumerate(EMPTY)}


def where(s, r):
    a = math.radians(90 - 360 * s / p)
    return (r * math.cos(a), r * math.sin(a))


ALT = ("A circle with seven seats marked on it, numbered 0 to 6 in the clockwise direction from the top. The seats 0, "
       "1 and 4 are filled dots with the persons 1, 3 and 2 written inside the circle next to them. The seats 6, 2, 3 "
       "and 5 are hollow dots, named s_1, s_2, s_3 and s_4 inside the circle.")


@figure("d13-har-seats", size=(2.3, 2.3), aspect="equal", alt=ALT)
def seats(c):
    c.circle((0, 0), 1.0, color="muted", width=0.6)
    for s in range(p):
        c.point(where(s, 1.0), hollow=s not in SEAT, r=2.2 if s not in SEAT else 2.0)
        c.label(where(s, 1.28), str(s), pos="center", size="footnotesize", color="muted")
        if s in SEAT:
            c.label(where(s, 0.72), str(SEAT[s]), pos="center", color="accent")
        else:
            c.label(where(s, 0.72), NAME[s], pos="center", size="footnotesize")
