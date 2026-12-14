"""S11, Chapter 7, fig:bot-sign-table. The table of the two sides of 5x - 3 = 2x + 9 for x = 1 to 5. The
sides agree at x = 4 only (checked), not at x = 2, the answer that a sign error gives."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

XS = [1, 2, 3, 4, 5]


def tikz() -> str:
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
