"""T8, Chapter 6, fig:dbak-extrapolation. The order T_J / N^2 against log S_J / log N for n = 2 and J = 0, ..., 80.

The program checks with fractions that one step adds 1/16 to the exponent, that the last exponent is 2n + 2 = 6, and that the
gain S_J * T_J and L * rho have the same exponent in each step.
"""

from fractions import Fraction as Q

from mhb.figlib import figure

n = 2
J1 = 16 * n * n + 8 * n
S = [1 + Q(J, 8 * n) for J in range(J1 + 1)]
T = [Q(1, 2**J) for J in range(J1 + 1)]
L = 2 - Q(1, 4 * n)
assert J1 == 80 and S[-1] == 2 * n + 2
for J in range(J1):
    assert S[J + 1] - S[J] == Q(1, 16) and T[J] == 2 * T[J + 1]
    assert S[J] + 2 == L + 1 + Q(J + 2, 8 * n) > L + S[J + 1]

ALT = ("Axes with the exponent of the number of points from 1 to 6 and the order from 0 to 1. A staircase starts at (1, 1) and "
       "halves its height in each short step to the right. After about eight steps it is close to the axis and goes on to the dashed "
       "line at 6.")


@figure("t8-dbak-extrapolation", size=(4.8, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(0.55, 6.75, -0.2, 1.17)
    c.axes(1, 6.2, 0, 1, xlabel=r"\frac{\log S_J}{\log N}", ylabel=r"T_J/N^2", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.25, 0.5, 1],
           yticklabels=[r"\frac14", r"\frac12", "1"], over=0, zero="")
    steps = []
    for J in range(J1):
        steps += [(float(S[J]), float(T[J])), (float(S[J + 1]), float(T[J]))]
    steps.append((6.0, float(T[-1])))
    c.path(steps, color="accent", width=0.7)
    for J in range(J1 + 1):
        c.point((float(S[J]), float(T[J])), color="accent", r=1.3 if J < 8 else 0.8)
    c.segment((6, 0), (6, 1), color="ink", width=0.8, dash="dashed")
    c.label((6, 0.8), "S_J = N^6", pos="left", color="ink", size="footnotesize")
    for J in (0, 1, 2):
        c.label((float(S[J]) + 0.05, float(T[J]) + 0.01), f"J = {J}", pos="above right" if J == 0 else "right", size="footnotesize")
