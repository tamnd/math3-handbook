"""A1, Chapter 6, fig:derivative-matrix. The derivative of p = 2 - x + 3x^2 + x^3 as a graph and as a matrix.

(a) The graphs of p and of p' = -1 + 6x + 3x^2 on [-3, 1]. (b) The matrix [D]_B of the derivative in the basis
1, x, x^2, x^3 times the coordinates of p gives the coordinates of p'. The method: the program builds [D]_B column by
column from D x^k = k x^(k-1), multiplies it by (2, -1, 3, 1), and checks the result against the derivative of the
polynomial computed by numpy. The graph is drawn with the y-axis shrunk by 4, and the tick labels give true values.
"""

import numpy as np
from c3kit import cells

from mhb.figlib import FULL, figure, style

P = [2, -1, 3, 1]                                      # coefficients of 1, x, x^2, x^3
DB = [[k if i == k - 1 else 0 for k in range(4)] for i in range(4)]
assert DB == [[0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3], [0, 0, 0, 0]]
DP = (np.array(DB) @ np.array(P)).tolist()
assert DP == [-1, 6, 3, 0]
assert np.polynomial.polynomial.polyder(P).tolist() == DP[:3]
SY = 0.25                                              # the shrink of the y-axis


def p(x):
    return np.polynomial.polynomial.polyval(x, P)


def dp(x):
    return np.polynomial.polynomial.polyval(x, DP)


ALT = ("(a) For x from minus 3 to 1 and y from minus 4 to 8: p solid, p prime dashed. (b) The 4 by 4 matrix [D]B, "
       "rows marked 1, x, x squared, x cubed, with the shaded entries 1, 2, 3 above the diagonal and zeros "
       "elsewhere, times the column 2, minus 1, 3, 1, equals the column minus 1, 6, 3, 0.")


@figure("a1-derivative-matrix", size=(FULL, 2.0), panels=2, share=False, ratios=(1, 1.25), alt=ALT)
def derivative_matrix(a, b):
    ys = [-4, 0, 4, 8]
    n0 = len(a.items)
    a.axes(-3, 1.2, -5 * SY, 9 * SY, xticks=[-3, -2, -1, 1], yticks=[y * SY for y in ys],
           yticklabels=[str(y) if y else "" for y in ys])
    for it in a.items[n0:]:  # the dashed p' crosses the tick -2: set the tick labels on a halo
        if it["kind"] == "label":
            it["halo"] = True
    a.curve([(x, SY * p(x)) for x in np.linspace(-3, 1, 120)])
    a.curve([(x, SY * dp(x)) for x in np.linspace(-3, 1, 120)], color="ink", width=style.VECTOR, dash="dashed")
    a.label((1, SY * p(1)), "p", pos="right", color="accent")
    a.label((1, SY * dp(1)), "p'", pos="right")
    cells(b, DB, at=(0, 0), strong={(0, 1), (1, 2), (2, 3)}, name=r"[D]_{\mathcal{B}}")
    cells(b, [[x] for x in P], at=(4.7, 0), tinted={(i, 0) for i in range(4)}, name=r"[p]_{\mathcal{B}}")
    b.label((6.3, -2), "=", pos="center")
    cells(b, [[x] for x in DP], at=(6.9, 0), tinted={(i, 0) for i in range(4)}, name=r"[p']_{\mathcal{B}}")
    for i, name in enumerate(("1", "x", "x^2", "x^3")):
        b.label((-0.3, -i - 0.5), name, pos="left", size="footnotesize", color="muted")
    a.caption = r"$p$ and $p'$"
    b.caption = "the same step in coordinates"
