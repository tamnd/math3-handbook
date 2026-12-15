"""S4, Chapter 10, fig:kgl-glasses. A bottle of 1 L of juice fills 4 glasses of 250 mL. A brace under the glasses
says 1000 mL.

Method: the glasses come from 1000 // 250 = 4; the code checks that 4 x 250 = 1000.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import bottle, glass  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

GLASS = 250
N = 1000 // GLASS
assert N * GLASS == 1000 and N == 4


@figure("s4-kgl-glasses", size=(WIDE, 1.9), alt="A bottle with the label 1 L, an arrow, and four full glasses, each with 250 millilitres. Together the glasses hold 1000 millilitres.")
def glasses(c):
    kid(c, "normalsize")
    bottle(c, 0.0, 0.0, w=0.85, h=2.2, text="1\\ \\text{L}", size="large")
    c.arrow((1.15, 0.9), (2.0, 0.9), width=1.0)
    x0 = 2.4
    for i in range(N):
        x = x0 + i * 1.0
        glass(c, x, 0.0, 0.62, 1.0, 0.85)
        c.label((x + 0.31, 1.05), f"{GLASS}\\ \\text{{mL}}", pos="above", size="footnotesize", gap=0.8)
    c.brace((x0 + (N - 1) * 1.0 + 0.7, -0.12), (x0 - 0.08, -0.12), "1000\\ \\text{mL}", size="normalsize")
