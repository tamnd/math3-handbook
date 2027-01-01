"""F12, Chapter 6, fig:arab-types. The twenty-five kinds of equation of degree at most 3 in Khayyam's list (Woepcke
1851, pp. 9-12), in three columns by the number of terms: 6 with two terms, 12 with three and 7 with four. A kind is
a split of some of the four terms (number c, roots bx, squares ax^2, cube x^3) into two nonempty sides, with the
highest term written on the left. The six kinds of al-Khwarizmi are the ones without a cube. The program counts the
kinds itself and checks (3^4 - 2 * 2^4 + 1)/2 = 25, the split 6/12/7, and 19 kinds with a cube."""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure  # noqa: E402

TERMS = ["c", "bx", "ax^2", "x^3"]  # index = degree
LEAD = ["c", "x", "x^2", "x^3"]


def side(ds, top):
    return " + ".join(LEAD[d] if d == top else TERMS[d] for d in sorted(ds, reverse=True))


KINDS = []
for code in itertools.product((0, 1, 2), repeat=4):
    left = [d for d in range(4) if code[d] == 1]
    right = [d for d in range(4) if code[d] == 2]
    if not left or not right or max(left) < max(right):
        continue
    top = max(left)
    rhs = " + ".join(TERMS[d] for d in sorted(right, reverse=True))
    KINDS.append((len(left) + len(right), top, side(left, top) + " = " + rhs))
KINDS.sort(key=lambda k: (k[0], -k[1] if k[1] < 3 else -3, k[2]))
assert len(KINDS) == (3 ** 4 - 2 * 2 ** 4 + 1) // 2 == 25
COLS = {n: [k for k in KINDS if k[0] == n] for n in (2, 3, 4)}
assert [len(COLS[n]) for n in (2, 3, 4)] == [6, 12, 7]
assert sum(1 for k in KINDS if k[1] == 3) == 19 and sum(1 for k in KINDS if k[1] < 3) == 6
for n in (2, 3, 4):  # the kinds without a cube first in each column
    COLS[n].sort(key=lambda k: (k[1] == 3, k[2]))
assert "x^3 + bx = c" in [k[2] for k in COLS[3]] and "x^3 + c = bx" in [k[2] for k in COLS[3]]
assert "x^2 + bx = c" in [k[2] for k in COLS[3]] and "x^2 = bx + c" in [k[2] for k in COLS[3]]

ALT = ("Three columns of equations headed two terms (6), three terms (12) and four terms (7). The first column has "
       "x = c, x^2 = bx and x^2 = c, then x^3 = ax^2, x^3 = bx and x^3 = c. The second has the three compound kinds "
       "of al-Khwarizmi, then nine kinds with a cube, such as x^3 + bx = c and x^3 + c = bx. The third has the seven "
       "kinds with all four terms. The six kinds without a cube are in one color, and the nineteen with a cube are "
       "in another.")


@figure("f12-arab-types", size=(4.25, 2.7), aspect="auto", alt=ALT)
def draw(cv):
    xs = {2: 0.0, 3: 3.3, 4: 7.0}
    heads = {2: "two terms (6)", 3: "three terms (12)", 4: "four terms (7)"}
    for n in (2, 3, 4):
        cv.text((xs[n], 13.2), heads[n], pos="right", size="footnotesize")
        for i, (_, top, eq) in enumerate(COLS[n]):
            cv.label((xs[n], 12 - i), eq, pos="right", size="footnotesize",
                     color="series1" if top == 3 else "series2")
    cv.segment((0.0, 12.6), (10.4, 12.6), color="muted", width=0.4)
