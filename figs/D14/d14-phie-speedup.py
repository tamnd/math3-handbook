"""D14, Chapter 4, fig:phie-speedup. A run of t steps, cut into k parts by k - 1 named configurations.

The program checks the exponents of the caption: with t = n^2.4, s = n^0.4 and k = n, the names have k s = n^1.4
letters and a part has t / k = n^1.4 steps.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

T_EXP, S_EXP, K_EXP = F(12, 5), F(2, 5), F(1)
assert K_EXP + S_EXP == T_EXP - K_EXP == F(7, 5)
assert F(6, 5) * F(7, 5) == F(42, 25) < 2

ALT = ("A long horizontal line for a run, with a brace above it and the text t steps, cut into k parts. Short "
       "vertical bars cut it into parts. They are named C start, C 1, C 2, C 3, then dots, C k minus 1 and C accept. "
       "The third part, from C 2 to C 3, is shaded. Dashed lines lead from its two ends to a longer line below, "
       "where C 2 goes to C 3 by an arrow with the text t over k steps. Beside the lower line is the text: the "
       "second player picks one of the parts.")


@figure("d14-phie-speedup", size=(FULL, 2.6), alt=ALT)
def speedup(c):
    xs = [0.0, 1.6, 3.2, 4.8, 8.2, 9.8]
    names = [r"C_{\mathrm{start}}", "C_1", "C_2", "C_3", "C_{k-1}", r"C_{\mathrm{acc}}"]
    y, low = 3.0, 0.7
    c.polygon([(xs[2], y - 0.3), (xs[3], y - 0.3), (xs[3], y + 0.3), (xs[2], y + 0.3)], color=None,
              fill=tint("accent", 0.7))
    c.segment((xs[0], y), (5.9, y), width=0.9)
    c.segment((7.1, y), (xs[-1], y), width=0.9)
    c.label((6.5, y), r"\cdots", pos="center")
    for x, n in zip(xs, names):
        c.segment((x, y - 0.3), (x, y + 0.3), width=1.6)
        c.label((x, y - 0.36), n, pos="below", size="footnotesize")
    c.brace((xs[0], y + 0.5), (xs[-1], y + 0.5), r"t \text{ steps, cut into } k \text{ parts}")
    left, right = 2.0, 6.0
    c.segment((xs[2], y - 0.95), (left, low + 0.4), color="muted", width=0.6, dash="dashed")
    c.segment((xs[3], y - 0.95), (right, low + 0.4), color="muted", width=0.6, dash="dashed")
    c.polygon([(left, low - 0.3), (right, low - 0.3), (right, low + 0.3), (left, low + 0.3)], color=None,
              fill=tint("accent", 0.7))
    c.arrow((left, low), (right - 0.05, low), color="accent", width=1.2)
    for x, n in ((left, "C_2"), (right, "C_3")):
        c.segment((x, low - 0.3), (x, low + 0.3), width=1.6)
        c.label((x, low - 0.36), n, pos="below", size="footnotesize")
    c.label(((left + right) / 2, low - 0.36), r"t/k \text{ steps}", pos="below", size="footnotesize")
    c.text((6.4, low + 0.2), "the second player picks", pos="right", size="footnotesize")
    c.text((6.4, low - 0.2), "one of the parts", pos="right", size="footnotesize")
    c.view(-0.5, 10.3, -0.35, 4.35)
