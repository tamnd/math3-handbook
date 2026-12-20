"""F7, Chapter 8, fig:indt-system-t. The recursor of System T unfolding on the numeral 3.

TRACE is what ExampleNormalize prints (examples/F7/indt): the term R a g 3 and each term after one step, with a and
g free. The program reads the argument of R in each row, writes it as a stack of S over 0, and checks that each step
removes one constructor and adds one g, so that the four steps match the four constructors of 3.
"""

import re

from f7indt import tex

from mhb.figlib import FULL, figure

TRACE = """\
R a g 3
g 2 (R a g 2)
g 2 (g 1 (R a g 1))
g 2 (g 1 (g 0 (R a g 0)))
g 2 (g 1 (g 0 a))"""
ROWS = TRACE.splitlines()
ARGS = [re.search(r"R a g (\d)", r) for r in ROWS]
assert [int(m.group(1)) for m in ARGS[:-1]] == [3, 2, 1, 0] and ARGS[-1] is None
assert [r.count("g ") - 1 for r in ROWS[:-1]] == [0, 1, 2, 3] and ROWS[-1].count("g ") == 3


def numeral(k):
    s = "0"
    for i in range(k):
        s = "S\\," + (f"({s})" if i else s)
    return s


def row_tex(r):
    return re.sub(r"\b(\d)\b", r"\\underline{\1}", tex(r))


H = 1.85
ALT = ("Five rows of terms with an arrow marked iota between each two rows: R a g 3; g 2 (R a g 2); g 2 (g 1 (R a "
       "g 1)); g 2 (g 1 (g 0 (R a g 0))); g 2 (g 1 (g 0 a)). On the right of each row, the argument of R as "
       "constructors: S (S (S 0)), then S (S 0), then S 0, then 0, then no recursor left.")


@figure("f7-indt-system-t", size=(FULL, H), alt=ALT)
def system_t(c):
    c.view(0, FULL, 0, H)
    x0, xr, dy = 0.35, 2.7, 0.36
    ys = [H - 0.3 - i * dy for i in range(len(ROWS))]
    c.text((xr, H - 0.02), "argument of R", pos="below right", size="scriptsize", color="muted")
    for i, (y, r, m) in enumerate(zip(ys, ROWS, ARGS)):
        c.label((x0, y), row_tex(r), pos="right", gap=0, size="footnotesize")
        if m:
            c.label((xr, y), numeral(int(m.group(1))), pos="right", gap=0, size="footnotesize",
                    color="series1")
        else:
            c.text((xr, y), "no recursor left", pos="right", size="scriptsize", color="muted")
        if i:
            c.arrow((x0 - 0.18, ys[i - 1] - 0.07), (x0 - 0.18, y + 0.07), width=0.6, color="series2")
            c.label((x0 - 0.2, (ys[i - 1] + y) / 2), r"\iota", pos="left", size="scriptsize", color="series2")
