"""S21, Chapter 9, fig:idp-opening (index.md).

The probability of at least one six in n rolls of one die, 1 - (5/6)^n, and of at least one double six in n rolls
of two dice, 1 - (35/36)^n, for n = 1 to 30. The first passes 1/2 at n = 4 (about 0.518); the second is about
0.491 at n = 24 and passes 1/2 at n = 25.
"""
from mhb.figlib import FULL, figure

one = {n: 1 - (5 / 6) ** n for n in range(1, 31)}
two = {n: 1 - (35 / 36) ** n for n in range(1, 31)}
assert one[3] < 0.5 < one[4] and round(one[4], 3) == 0.518
assert two[24] < 0.5 < two[25] and round(two[24], 3) == 0.491
SY = 20  # one unit of probability is drawn as 20 units, to match the n axis


@figure("s21-idp-opening", size=(FULL * 0.85, 2.3), alt="A graph against the number of rolls n, from 1 to 30. The upper dots, for one six with one die, rise fast and pass one half at n equal to 4. The lower dots, for a double six with two dice, rise slowly and pass the dashed line at one half only at n equal to 25. The dots for n equal to 4 and n equal to 24 are marked.")
def opening(c):
    c.axes(0, 31, 0, SY, xlabel="n", ylabel="", xticks=[4, 10, 20, 24, 30],
           yticks=[0, SY / 2, SY], yticklabels=["0", r"\tfrac{1}{2}", "1"], zero="")
    c.helper((0, SY / 2), (30, SY / 2))
    for n in range(1, 31):
        c.point((n, SY * one[n]), color="series1", r=1.4 if n != 4 else 2.4)
        c.point((n, SY * two[n]), color="series2", r=1.4 if n != 24 else 2.4)
    c.label((4, SY * one[4]), r"0.518", pos="above left", size="footnotesize")
    c.label((24, SY * two[24]), r"0.491", pos="below right", size="footnotesize")
    c.text((30, SY * one[30]), "one six, one die", pos="below left", size="footnotesize", gap=4.5)
    c.text((21, SY * 0.3), "double six, two dice", pos="center", size="footnotesize")
