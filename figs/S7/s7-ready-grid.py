"""S7, front matter, fig:s7-ready-grid. The pictures of questions 3, 5 and 7 of the test "Are you ready?". (a) A
pencil over a ruler from 0 to 10 cm, from the 2 cm mark to the 8.5 cm mark: 6.5 cm or 65 mm. (b) A shape on squares
with rows of 4, 5 and 2 squares: 11 squares. (c) An L shape with a bottom of 8 cm, a left side of 6 cm, a top of 3 cm
and a step 2 cm high: 8 x 2 + 3 x 4 = 28 square centimetres.

Method: the cells of (b) are listed and counted, and the corners of (c) come from the four given lengths; asserts
check the answers 65, 11 and 28, and the area of (c) by the shoelace formula.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_front import LIGHT, SHADE, kid, rect, ruler  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

START, END = 20, 85                                         # the pencil, in mm
assert END - START == 65
ROWS = {2: (0, 4), 1: (0, 5), 0: (1, 3)}                     # row y: from x to x
CELLS = [(x, y) for y, (a, b) in ROWS.items() for x in range(a, b)]
assert len(CELLS) == 11
BOTTOM, LEFT, TOP, STEP = 8, 6, 3, 2
L_SHAPE = [(0, 0), (BOTTOM, 0), (BOTTOM, STEP), (TOP, STEP), (TOP, LEFT), (0, LEFT)]
shoelace = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(L_SHAPE, L_SHAPE[1:] + L_SHAPE[:1])) / 2
assert shoelace == BOTTOM * STEP + TOP * (LEFT - STEP) == 28


@figure("s7-ready-grid", size=(FULL, 1.75), panels=3, ratios=(1.6, 1, 1.1), share=False, alt="A pencil over a ruler from the 2 centimetre mark to the 8.5 centimetre mark. A shape made of rows of 4, 5 and 2 squares. An L shape with sides 8, 6, 3 and 2 centimetres.")
def ready_grid(a, b, c):
    for k in (a, b, c):
        kid(k)
    X = ruler(a, 0, 100, u=0.6, at=(0.0, 0.0), h=0.8, size="small")
    y0, h = 0.25, 0.35
    rect(a, X(START), y0, X(END - 10), y0 + h, fill=SHADE)
    a.polygon([(X(END - 10), y0), (X(END), y0 + h / 2), (X(END - 10), y0 + h)], fill=LIGHT)
    for mm in (START, END):
        a.segment((X(mm), y0 + (h / 2 if mm == END else 0)), (X(mm), 0), color="muted", width=0.5, dash="dashed")
    a.caption = "a pencil"
    for x, y in CELLS:
        rect(b, x, y, x + 1, y + 1, fill=SHADE, width=0.6)
    b.caption = "count the squares"
    c.polygon(L_SHAPE, fill=LIGHT)
    for p, q, s, pos in (((0, 0), (BOTTOM, 0), f"{BOTTOM}\\text{{ cm}}", "below"),
                         ((0, 0), (0, LEFT), f"{LEFT}\\text{{ cm}}", "left"),
                         ((0, LEFT), (TOP, LEFT), f"{TOP}\\text{{ cm}}", "above"),
                         ((BOTTOM, 0), (BOTTOM, STEP), f"{STEP}\\text{{ cm}}", "right")):
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), s, pos=pos, size="normalsize")
    for v, u, w in ((L_SHAPE[0], L_SHAPE[1], L_SHAPE[5]), (L_SHAPE[3], L_SHAPE[2], L_SHAPE[4])):
        c.right_angle(v, u, w, s=5)
    c.caption = "an L shape"
