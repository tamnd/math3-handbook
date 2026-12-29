"""D13, Chapter 2, fig:lnx-judge. The poset 2 + 1 (a < b, and c apart) and its three linear extensions, each drawn as
a column from bottom to top, split by the question "a or c?". Checked: the extensions are the orders of a, b, c that
put a before b, there are three of them, a comes before c in two of them, and the extensions in each color are the
ones the text names."""

from itertools import permutations

from mhb.figlib import figure

LESS = {("a", "b")}
EXT = [p for p in permutations("abc") if all(p.index(x) < p.index(y) for x, y in LESS)]
assert sorted("".join(p) for p in EXT) == ["abc", "acb", "cab"]
COLS = ["cab", "acb", "abc"]                       # the order of the columns, left to right
assert sorted(COLS) == sorted("".join(p) for p in EXT)
A_FIRST = [w for w in COLS if w.index("a") < w.index("c")]
assert A_FIRST == ["acb", "abc"] and len(COLS) - len(A_FIRST) == 1

ALT = ("Left: the poset 2 + 1, a dot a with a line up to a dot b, and a dot c on its own. Right: three columns of "
       "three dots, the linear extensions read from bottom to top: c, a, b; then a, c, b; then a, b, c. The first "
       "column is in one color and has the label c before a. The other two columns are in a second color, with a "
       "brace and the label a before c.")


@figure("d13-lnx-judge", size=(3.4, 1.9), aspect="equal", alt=ALT)
def judge(c):
    c.segment((0, 0), (0, 1.2), color="ink", width=0.8)
    c.point((0, 0), label="a", pos="left", r=2.4)
    c.point((0, 1.2), label="b", pos="left", r=2.4)
    c.point((0.8, 0.6), label="c", pos="right", r=2.4)
    c.text((0.4, -0.75), "2 + 1", size="footnotesize")
    for k, w in enumerate(COLS):
        x = 2.4 + 1.0 * k
        col = "series1" if w in A_FIRST else "series2"
        c.segment((x, 0), (x, 1.2), color=col, width=0.8)
        for i, name in enumerate(w):
            c.point((x, 0.6 * i), label=name, pos="right", r=2.4, color=col, lcolor="ink")
    c.text((2.4, -0.75), "c before a", size="footnotesize", color="series2")
    c.brace((4.6, -0.3), (3.2, -0.3), color="series1")
    c.text((3.9, -0.75), "a before c", size="footnotesize", color="series1")
