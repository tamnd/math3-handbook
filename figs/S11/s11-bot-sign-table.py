"""S11, Chapter 7, fig:bot-sign-table. The table of the two sides of 5x - 3 = 2x + 9 for x = 1 to 5. The
sides agree at x = 4 only (checked), not at x = 2, the answer that a sign error gives."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

XS = [1, 2, 3, 4, 5]


ALT = ("A table for x from 1 to 5. The row of 5x minus 3 reads 2, 7, 12, 17, 22, and the row of 2x plus 9 reads "
       "11, 13, 15, 17, 19. In the column of 4 the two values 17 have a frame, and an arrow from above says 17 "
       "equals 17. An arrow from below points to the column of 2 and says that 7 is not equal to 13.")


@figure("s11-bot-sign-table", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("5x - 3", lambda x: 5 * x - 3), ("2x + 9", lambda x: 2 * x + 9)], XS, mark_equal=True,
                             first=1.6, colw=0.9)
    assert [x for x, p, q in zip(XS, *vals) if p == q] == [4]
    j = XS.index(2)
    cx = 1.6 + j * 0.9 + 0.45
    code += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=4pt]}}] ({cx:.2f},-2.05) -- ({cx:.2f},-1.72);\n"
    code += text(cx, -2.3, "$x = 2$: $7 \\ne 13$", size="\\small", anchor="north")
    j = XS.index(4)
    cx = 1.6 + j * 0.9 + 0.45
    code += f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=4pt]}}] ({cx:.2f},0.55) -- ({cx:.2f},0.08);\n"
    code += text(cx, 0.6, "$17 = 17$", size="\\small", anchor="south")
    return code
