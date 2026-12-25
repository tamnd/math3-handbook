"""T8, Chapter 5, fig:dgsc-exponentials. The table of e^(x_i y_j) for x = (1, t) and y = (log 2, log 3, log 5).

The program checks the six numbers for some values of t.
"""

from math import exp, isclose, log

from mhb.figlib import figure

for t in (0.5, 1.7, 2.0):
    for i, x in enumerate((1, t)):
        for p in (2, 3, 5):
            assert isclose(exp(x * log(p)), p if i == 0 else p ** t)
TABLE = [["2", "3", "5"], ["2^t", "3^t", "5^t"]]

ALT = ("A table with the rows x = 1 and x = t and the columns y = log 2, log 3, log 5. The entries are 2, 3, 5 in the first row "
       "and 2 to the t, 3 to the t, 5 to the t in the second row. A dashed frame is around the four entries for 2 and 3.")


@figure("t8-dgsc-exponentials", size=(4.4, 1.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.75, 4.1, -0.2, 3.0)
    for j, s in enumerate((r"\log2", r"\log3", r"\log5")):
        c.label((0.65 + 1.3 * j, 2.6), s, pos="center", color="series2", size="footnotesize")
    for i, s in enumerate(("1", "t")):
        c.label((-0.55, 1.6 - i), s, pos="center", color="series1", size="footnotesize")
    c.label((-1.3, 1.1), "x_i", pos="center", color="series1", size="footnotesize")
    c.label((-0.55, 2.6), "y_j", pos="center", color="series2", size="footnotesize")
    for k in range(4):
        c.segment((1.3 * k, 0.1), (1.3 * k, 2.1), color="muted", width=0.5)
    for k in range(3):
        c.segment((0, 0.1 + k), (3.9, 0.1 + k), color="muted", width=0.5)
    for i in range(2):
        for j in range(3):
            c.label((0.65 + 1.3 * j, 1.6 - i), TABLE[i][j], pos="center")
    c.polygon([(0.09, 0.17), (2.51, 0.17), (2.51, 2.03), (0.09, 2.03)], color="series3", width=1, dash="dashed")
