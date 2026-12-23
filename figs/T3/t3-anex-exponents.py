"""T3, Chapter 9, fig:anex-exponents. The exponents 1/4, 1/6 and 13/84 for zeta(1/2 + it), and 0, on a line."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

E = [(F(0), "0"), (F(13, 84), r"\frac{13}{84}"), (F(1, 6), r"\frac16"), (F(1, 4), r"\frac14")]
assert sorted(E) == E and abs(E[1][0] - 0.1548) < 5e-5 and E[2][0] - E[1][0] == F(1, 84)
ALT = ("A line from 0 to 0.25 with ticks at the multiples of 0.05. Four points lie on it: 0, which is hollow, then 13/84 and "
       "1/6 close together near 0.16, and 1/4 at the right end.")


@figure("t3-anex-exponents", size=(FULL, 0.75), aspect="auto", alt=ALT)
def exponents(c):
    c.view(-0.01, 0.275, -1, 1)
    c.arrow((0, 0), (0.27, 0), width=0.5)
    c.label((0.27, 0), r"\mu", pos="right", size="footnotesize")
    for k in range(6):
        c.tick((k / 20, 0), (0, 1), length=5)
        c.label((k / 20, 0), "0" if k == 0 else f"{k / 20:.2f}", pos="below", size="footnotesize", gap=4)
    for x, name in E:
        c.point((float(x), 0), color="accent", r=2.2, hollow=x == 0)
        if x:
            c.label((float(x), 0), name, pos="above left" if x == F(13, 84) else "above right" if x == F(1, 6) else "above",
                    size="footnotesize", gap=4)
