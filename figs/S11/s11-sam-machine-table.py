"""S11, Chapter 4, fig:sam-machine-table. The table of values of 2(x + 3), 2x + 6 and 2x + 3 for x = -2 to 4, computed here.
The first two rows agree in every column (shaded, checked); the third row differs in every column (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [-2, -1, 0, 1, 2, 3, 4]


ALT = ("A table for x from minus 2 to 4. The tinted rows of 2 times the bracket x plus 3 and of 2x plus 6 are the "
       "same: 2, 4, 6, 8, 10, 12, 14. The row of 2x plus 3 reads minus 1, 1, 3, 5, 7, 9, 11.")


@figure("s11-sam-machine-table", alt=ALT)
def tikz(_canvas) -> str:
    fs = [("2(x + 3)", lambda x: 2 * (x + 3)), ("2x + 6", lambda x: 2 * x + 6), ("2x + 3", lambda x: 2 * x + 3)]
    vals = [[f(x) for x in XS] for _, f in fs]
    assert vals[0] == vals[1] and all(a != c for a, c in zip(vals[0], vals[2]))
    rows = [["x"] + [num(x) for x in XS]] + [[t] + [num(v) for v in r] for (t, _), r in zip(fs, vals)]
    shade = {(i, j) for i in (1, 2) for j in range(1, len(XS) + 1)}
    out = table(0, 0, rows, [1.9] + [0.8] * len(XS), shade=shade)
    out += text(1.9 + 0.8 * len(XS) + 0.2, -0.55 * 2.0, "the same", anchor="west", color="ink", size="\\small")
    out += f"\\draw[accent, line width={VECTOR}pt] ({1.9 + 0.8 * len(XS) + 0.1:.2f},{-0.6:.2f}) -- ({1.9 + 0.8 * len(XS) + 0.15:.2f},{-0.6:.2f}) -- ({1.9 + 0.8 * len(XS) + 0.15:.2f},{-1.6:.2f}) -- ({1.9 + 0.8 * len(XS) + 0.1:.2f},{-1.6:.2f});\n"
    return out
