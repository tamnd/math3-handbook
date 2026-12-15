"""S17, Chapter 1, fig:dom-intervals (04-dom-domain.md).

Four intervals on number lines from -3 to 5: [-1, 3], (-1, 3), [2, oo), (-oo, 1). Filled dots for included ends,
hollow dots for ends left out; rays run to the edge of the line.
"""
from mhb.figlib import WIDE, figure

ROWS = [("[-1, 3]", -1, 3, True, True), ("(-1, 3)", -1, 3, False, False),
        (r"[2, \infty)", 2, None, True, None), (r"(-\infty, 1)", None, 1, None, False)]
LO, HI = -3, 5
assert all((a is None or LO < a < HI) and (b is None or LO < b < HI) for _, a, b, _, _ in ROWS)


@figure("s17-dom-intervals", size=(WIDE, 2.4), aspect="equal", alt="Four number lines from -3 to 5. The first has a thick segment from -1 to 3 with filled ends. The second has the same segment with hollow ends. The third has a thick ray from a filled dot at 2 to the right. The fourth has a thick ray from a hollow dot at 1 to the left.")
def intervals(c):
    for k, (name, a, b, ca, cb) in enumerate(ROWS):
        y = -1.6 * k
        c.number_line(LO, HI, 1, y=y)
        x0 = LO - 0.4 if a is None else a
        x1 = HI + 0.4 if b is None else b
        c.segment((x0, y), (x1, y), color="accent", width=2.2, arrow="->" if b is None else ("<-" if a is None else ""))
        if a is not None:
            c.point((a, y), color="accent", hollow=not ca, r=2.4)
        if b is not None:
            c.point((b, y), color="accent", hollow=not cb, r=2.4)
        c.label((HI + 0.8, y), name, pos="right", size="footnotesize")
