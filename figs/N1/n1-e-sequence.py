"""N1, Chapter 3, fig:cpl-e-sequence. The sequences (1 + 1/n)^n and (1 + 1/n)^(n+1) close in on e.

The lower points e_n = (1 + 1/n)^n increase: 2, 2.25, 2.37 and so on. The upper points f_n = (1 + 1/n)^(n+1)
decrease: 4, 3.375, 3.16 and so on. Every lower point lies below every upper point, and the gap f_n - e_n = e_n/n
shrinks to 0, so both sequences tend to the same number e = 2.71828... (the dashed line). The method: the program
checks with exact fractions that e_n increases, that f_n decreases and that f_n - e_n = e_n/n, for n up to 60.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def e_(n):
    return (1 + Fraction(1, n)) ** n


def f_(n):
    return (1 + Fraction(1, n)) ** (n + 1)


NMAX = 30
E = [e_(n) for n in range(1, 61)]
F = [f_(n) for n in range(1, 61)]
assert all(x < y for x, y in zip(E, E[1:])) and all(x > y for x, y in zip(F, F[1:]))
assert all(F[n - 1] - E[n - 1] == E[n - 1] / n for n in range(1, 61))
assert E[-1] < 2.718281828 < F[-1]

ALT = ("A plot over n = 1 to 30. A row of points starts at 2 and rises; a second row starts at 4 and falls. Both "
       "rows close in on a dashed horizontal line at about 2.718, marked e, the lower row from below and the upper "
       "row from above.")


@figure("n1-e-sequence", size=(FULL, 2.2), aspect="auto", alt=ALT)
def esequence(c):
    c.axes(0, NMAX + 0.5, 1.8, 4.1, xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20, 25, 30], yticks=[2, 3, 4],
           origin=(0, 1.8), zero="")
    c.segment((0, 2.718281828), (NMAX + 0.5, 2.718281828), color="muted", width=style.CTRL, dash="dashed")
    c.label((NMAX + 0.5, 2.718281828), "e", pos="right", color="muted", gap=2)
    for n in range(1, NMAX + 1):
        c.point((n, float(E[n - 1])), r=1.4, color="accent")
        c.point((n, float(F[n - 1])), r=1.4, color="ink", hollow=True)
    c.label((4, float(E[3])), "(1 + 1/n)^n", pos="below right", color="accent", size="footnotesize", gap=4)
    c.label((4, float(F[3])), "(1 + 1/n)^{n+1}", pos="above right", size="footnotesize", gap=4)
