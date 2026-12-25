"""P5, Chapter 1, fig:entr-table. The joint table of ex:entr-table as one bar for each value of Y.

The width of a bar is p(y), and its parts are the conditional law of X. The program checks the three conditional
entropies and their mean 0.785.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

T = np.array([[0.30, 0.10, 0.10], [0.05, 0.25, 0.20]])
PY = T.sum(axis=0)
LAW = T / PY
ENT = -(LAW * np.log2(LAW)).sum(axis=0)
assert np.allclose(LAW[0], [6 / 7, 2 / 7, 1 / 3]) and np.allclose(PY, [0.35, 0.35, 0.3])
assert np.allclose(ENT, [0.592, 0.863, 0.918], atol=5e-4) and np.isclose(PY @ ENT, 0.785, atol=5e-4)
FRAC = ((r"\tfrac67", r"\tfrac17"), (r"\tfrac27", r"\tfrac57"), (r"\tfrac13", r"\tfrac23"))

ALT = ("Three bars of the same height next to each other, for Y = 1, 2, 3, with the widths 0.35, 0.35 and 0.3. The "
       "lower part of each bar is the chance of a, which is 6/7, 2/7 and 1/3, and the upper part is the chance of b. "
       "The numbers 0.592, 0.863 and 0.918 stand above the bars.")


@figure("p5-entr-table", size=(0.8 * FULL, 2.3), aspect="auto", alt=ALT)
def table(c):
    x = 0.0
    for y in range(3):
        x1, cut, mid = x + PY[y], LAW[0][y], x + PY[y] / 2
        for y0, y1, k in ((0, cut, 0.6), (cut, 1, 0.9)):
            c.polygon([(x, y0), (x1, y0), (x1, y1), (x, y1)], fill=tint("accent", k), color="ink", width=0.7)
        c.label((mid, cut / 2), r"a{:}\; " + FRAC[y][0], pos="center")
        c.label((mid, (1 + cut) / 2), r"b{:}\; " + FRAC[y][1], pos="center", size="footnotesize" if cut > 0.8 else "")
        c.label((mid, 1), f"{ENT[y]:.3f}", pos="above", gap=4)
        c.label((mid, 0), f"Y = {y + 1}", pos="below", gap=4)
        c.label((mid, -0.13), f"{PY[y]:g}", pos="below", size="footnotesize", gap=4)
        x = x1 + 0.03
    c.label((0, 1), r"H(X \mid Y = y)", pos="above left", gap=4)
    c.label((0, -0.13), "p(y)", pos="below left", size="footnotesize", gap=4)
