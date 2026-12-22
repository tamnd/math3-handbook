"""A9, Chapter 10, fig:pbw-weyl-compare. U(sl_2) and the Weyl algebra side by side.

The program checks ef - fe = h on the modules V(m) for m = 0, ..., 5, of dimension m + 1, and that the trace of h is 0.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

for m in range(6):
    n = m + 1
    e, f = np.zeros((n, n)), np.zeros((n, n))
    for i in range(m):
        e[i, i + 1], f[i + 1, i] = m - i, i + 1
    h = e @ f - f @ e
    assert (h == np.diag([m - 2 * i for i in range(n)])).all() and np.trace(h) == 0

ALT = ("A table with two columns. U(sl_2) over C: a rule ef - fe = h, graded algebra C[f, h, e], irreducible modules of "
       "dimension 1, 2, 3, 4 and so on, drawn as rows of dots. The Weyl algebra: the rule dx - xd = 1, graded algebra "
       "k[x, xi], no module of finite dimension except 0.")


@figure("a9-pbw-weyl-compare", size=(FULL, 2.6), alt=ALT)
def compare(c):
    L, R, W = 1.2, 3.55, 1.1
    for x, head, rule, gr in ((L, r"U(\mathfrak{sl}_2)", r"ef - fe = h", r"\mathbb{C}[f, h, e]"),
                              (R, r"A_1(k)", r"\partial x - x\partial = 1", r"k[x, \xi]")):
        c.rounded_rect(x - W, 0, x + W, 2.4, 0.08, fill=tint("accent", 0.95), color="accent", width=0.6)
        c.label((x, 2.2), head, pos="center", size="footnotesize")
        c.label((x, 1.8), rule, pos="center", size="footnotesize")
        c.label((x, 1.4), gr, pos="center", size="footnotesize")
    for i in range(1, 5):
        y = 1.05 - 0.22 * (i - 1)
        for j in range(i):
            c.point((L - 0.35 + 0.2 * (j - (i - 1) / 2), y), color="accent")
        c.label((L + 0.35, y), f"V({i - 1})", pos="center", size="footnotesize")
    c.label((L, 0.13), r"\cdots", pos="center", size="footnotesize")
    c.text((R, 0.8), "only the module 0", size="footnotesize")
    c.label((R, 0.5), r"0 = \operatorname{tr}(1) = \dim V", pos="center", size="footnotesize")
    for y, t in ((1.8, "rule"), (1.4, "gr"), (0.72, "modules")):
        c.text((-0.02, y), t, pos="left", size="footnotesize", color="muted")
