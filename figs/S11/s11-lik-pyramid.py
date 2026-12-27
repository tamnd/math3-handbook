"""S11, Chapter 3, fig:lik-pyramid. A number pyramid of three rows: each brick is the sum of the two bricks under
it. The bottom row is x, 5, 2x - 1; the upper bricks are left empty for the reader. Each brick is kept as a pair
(a, b) for ax + b; the program computes the top, 3x + 9 = 3(x + 3), and asserts that it is a multiple of 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

BOTTOM = [(1, 0), (0, 5), (2, -1)]
W, H = 2.0, 0.75


ALT = ("A number pyramid of three rows of bricks. The bottom row holds x, 5 and 2x minus 1. The two bricks of the "
       "middle row and the one brick at the top are empty.")


@figure("s11-lik-pyramid", alt=ALT)
def tikz(_canvas) -> str:
    rows = [BOTTOM]
    while len(rows[-1]) > 1:
        r = rows[-1]
        rows.append([(p[0] + q[0], p[1] + q[1]) for p, q in zip(r, r[1:])])
    top = rows[-1][0]
    assert top == (3, 9) and top[0] % 3 == 0 and top[1] % 3 == 0
    out = ""
    for k, r in enumerate(rows):
        for i, (a, b) in enumerate(r):
            x0, y0 = k * W / 2 + i * W, k * H
            fill = "accent!20" if k == 0 else "white"
            out += f"\\filldraw[draw=ink, fill={fill}, line width={VECTOR}pt] ({x0:.2f},{y0:.2f}) rectangle ({x0 + W:.2f},{y0 + H:.2f});\n"
            if k == 0:
                out += text(x0 + W / 2, y0 + H / 2, f"${lin(a, b)}$")
    return out
