"""F9, Chapter 2, fig:cstr-hod. The classes L, HOD and V, and which of the inclusions can be equalities."""

from mhb.figlib import FULL, figure, tint

BOXES = [(0.0, 0.0, 3.6, 3.2), (0.35, 0.3, 3.0, 2.45), (0.7, 0.6, 2.1, 1.65)]       # V, HOD, L
assert all(a[0] < b[0] and a[1] < b[1] and a[2] > b[2] and a[3] > b[3] for a, b in zip(BOXES, BOXES[1:]))
ROWS = [                                            # L = HOD?  HOD = V?  and where this happens
    (True, True, r"\text{if } \mathbf{V} = \mathbf{L}"),
    (True, False, r"\text{some extensions } \mathbf{L}[G]"),
    (False, True, r"\text{sets coded into } 2^\kappa"),
]
assert len({r[:2] for r in ROWS}) == 3

ALT = ("Left, three nested frames: L inside HOD inside V. Right, a table with three rows. L = HOD = V, if V = L. L = HOD "
       "and HOD is not V, in some extensions L[G]. L is not HOD and HOD = V, when all sets are coded into the function "
       "2 to the kappa.")


@figure("f9-cstr-hod", size=(FULL * 0.95, 1.8), alt=ALT)
def hod(c):
    for b, fill, name in zip(BOXES, (None, tint("accent", 0.93), tint("accent", 0.82)),
                             (r"\mathbf{V}", r"\mathbf{HOD}", r"\mathbf{L}")):
        c.rounded_rect(*b, 0.2, color="ink", width=0.8, fill=fill)
        c.label((b[0], b[3]), name, pos="below right", size="footnotesize", gap=4)
    x0, y0, dy = 4.5, 2.4, 0.75
    for i, (a, b, why) in enumerate(ROWS):
        y = y0 - i * dy
        c.label((x0, y), rf"\mathbf{{L}} {'=' if a else chr(92) + 'ne'} \mathbf{{HOD}} {'=' if b else chr(92) + 'ne'} "
                r"\mathbf{V}", pos="right", size="footnotesize", color="accent")
        c.label((x0 + 2.55, y), why, pos="right", size="footnotesize")
        if i:
            c.segment((x0, y + dy / 2), (x0 + 5.6, y + dy / 2), color="light", width=0.5)
