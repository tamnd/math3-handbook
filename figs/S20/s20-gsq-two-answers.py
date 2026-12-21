"""S20, Chapter 4, fig:gsq-two-answers (02-gsq-nth-term.md).

The two geometric sequences with a_3 = 18 and a_7 = 1458: 2 * 3^(n-1) (filled dots) and 2 * (-3)^(n-1) (hollow
dots), for n = 1 to 4. They agree at n = 1 and 3.
"""
from mhb.figlib import FULL, figure

P = [(n, 2 * 3 ** (n - 1)) for n in range(1, 5)]
M = [(n, 2 * (-3) ** (n - 1)) for n in range(1, 5)]
assert P[2][1] == 18 == M[2][1] and 2 * 3 ** 6 == 1458 == 2 * (-3) ** 6
assert [p[1] for p in P] == [2, 6, 18, 54] and [m[1] for m in M] == [2, -6, 18, -54]


@figure("s20-gsq-two-answers", size=(FULL * 0.7, 2.4), aspect="auto", alt="Axes with n from 0 to 4 and values from minus 60 to 60. Filled dots at 2, 6, 18 and 54 rise. Hollow dots at 2, minus 6, 18 and minus 54 jump above and below the axis. At n equal to 1 and 3 the two kinds of dots are at the same place.")
def two_answers(c):
    c.axes(0, 4.6, -65, 65, xlabel="n", ylabel="a_n", xticks=[1, 2, 3, 4], yticks=[-50, -25, 0, 25, 50],
           origin=(0, -65))
    c.segment((0, 0), (4.6, 0), color="muted", width=0.5)
    for m in M:
        c.point(m, color="ink", hollow=True, r=3.6)
    for p in P:
        c.point(p, color="accent", r=2.4)
    c.label((1, 2), "2", pos="above left", size="footnotesize")
    c.label((2, 6), "6", pos="above", size="footnotesize", color="accent")
    c.label((2, -6), "-6", pos="below", size="footnotesize")
    c.label((3, 18), "18", pos="above left", size="footnotesize")
    c.label((4, 54), "54 \\; (r = 3)", pos="left", size="footnotesize", color="accent")
    c.label((4, -54), "-54 \\; (r = -3)", pos="left", size="footnotesize", gap=5.2)   # clear of the hollow dot (r = 3.6)
