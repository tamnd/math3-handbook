"""T3, Chapter 8, fig:ansg-bad-term. The main term of a class divided by its share, with an assumed zero 0.99.

The program checks the values of the text at x = 10^10 and x = 10^100."""
from mhb.figlib import FULL, figure


def bad(u):
    """x^(-0.01)/0.99 for x = 10^u."""
    return 10 ** (-0.01 * u) / 0.99


assert abs(bad(10) - 0.8024) < 5e-5
assert abs(1 - bad(100) - 0.899) < 5e-4 and abs(1 + bad(100) - 1.101) < 5e-4
U = [1 + 199 * k / 100 for k in range(101)]
ALT = ("Horizontal axis x from 1 to ten to the 200, logarithmic, vertical axis from 0 to 2. A dashed curve starts near 2 "
       "and falls, a solid curve starts near 0 and rises. Both come slowly near the dotted horizontal line at height 1, "
       "and at the right they almost touch it.")


@figure("t3-ansg-bad-term", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def bad_term(c):
    c.axes(0, 4, 0, 2, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], origin=(0, 0), over=0.13, zero="",
           xticklabels=[f"10^{{{k}}}" for k in (50, 100, 150, 200)], yticks=[1, 2])
    c.segment((0, 1), (4, 1), color="ink", dash="dotted", width=1.0)
    c.curve([(u / 50, 1 + bad(u)) for u in U], color="series2", dash="dashed", width=1.2)
    c.curve([(u / 50, 1 - bad(u)) for u in U], color="series1", width=1.2)
    c.label((0.8, 1 + bad(40)), r"\chi_1(a) = -1", pos="above right", size="footnotesize", gap=3)
    c.label((0.8, 1 - bad(40)), r"\chi_1(a) = 1", pos="below right", size="footnotesize", gap=3)
