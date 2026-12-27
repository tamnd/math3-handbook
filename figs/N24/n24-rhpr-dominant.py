"""N24, Chapter 8, fig:rhpr-dominant. The way from the singular equation to the jump problem and back.

The program checks the three steps for the unit circle, a = 2, b = 1 and f(t) = t + 1/t with the Fourier series: C keeps the
frequencies n >= 0 inside, and S multiplies t^n by 1 for n >= 0 and by -1 for n < 0.
"""

from mhb.figlib import FULL, figure

A, B = 2, 1
F = {1: 1, -1: 1}
PHI = {n: c / (A + B if n >= 0 else A - B) for n, c in F.items()}           # a phi + b S phi = f
PLUS = {n: c for n, c in PHI.items() if n >= 0}                             # the limits of the Cauchy integral
MINUS = {n: -c for n, c in PHI.items() if n < 0}
for _n in F:
    _p, _m = PLUS.get(_n, 0), MINUS.get(_n, 0)
    assert abs(_p - _m - PHI[_n]) < 1e-15
    assert abs((A + B) * _p - (A - B) * _m - F[_n]) < 1e-15

ALT = ("Four boxes. Above on the left the equation a phi + b S phi = f. An arrow with the words Cauchy integral goes down to the "
       "jump problem (a + b) Phi plus - (a - b) Phi minus = f. An arrow with the words canonical solution X goes to the right to the "
       "function Phi with its limits. An arrow with the word difference goes up to phi = Phi plus - Phi minus.")
W, H, GAP, STEP = 4.7, 1.0, 2.5, 2.1


@figure("n24-rhpr-dominant", size=(FULL * 0.95, 1.9), alt=ALT)
def diagram(c):
    boxes = ((0, 0, r"a\varphi + bS\varphi = f"), (0, -STEP, r"(a + b)\Phi^+ - (a - b)\Phi^- = f"),
             (W + GAP, -STEP, r"\Phi, \ \Phi(\infty) = 0"), (W + GAP, 0, r"\varphi = \Phi^+ - \Phi^-"))
    for x, y, words in boxes:
        c.rounded_rect(x, y - H / 2, x + W, y + H / 2, 0.12, color="ink", width=0.8)
        c.label((x + W / 2, y), words, pos="center", size="footnotesize")
    c.arrow((W / 2, -H / 2), (W / 2, -STEP + H / 2), color="accent", width=1.1)
    c.label((W / 2, -STEP / 2), r"\Phi = C\varphi", pos="right", size="footnotesize", color="accent", gap=4)
    c.arrow((W, -STEP), (W + GAP, -STEP), color="accent", width=1.1)
    c.label((W + GAP / 2, -STEP), "X", pos="above", size="footnotesize", color="accent", gap=3)
    c.arrow((W + GAP + W / 2, -STEP + H / 2), (W + GAP + W / 2, -H / 2), color="accent", width=1.1)
    c.text((W + GAP + W / 2, -STEP / 2), "difference", pos="right", size="footnotesize", color="accent", gap=4)
