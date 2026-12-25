"""T8, Chapter 5, fig:dgsc-real-zeros. F(x) = 2^x - x^2, and the quotient 1 - x^2/2^x with the zeros of its derivative.

The program finds the negative zero by bisection, and checks the three zeros and the two zeros 0 and 2/log 2 of the derivative.
"""

from math import log

from mhb.figlib import figure


def f(x):
    return 2 ** x - x * x


def g(x):
    return 1 - x * x / 2 ** x


a, b = -1.0, 0.0
for _ in range(60):
    m = (a + b) / 2
    a, b = (m, b) if f(m) < 0 else (a, m)
ZEROS = (a, 2.0, 4.0)
assert f"{a:.6f}" == "-0.766665" and f(2) == f(4) == g(2) == g(4) == 0 and f(3) < 0 < f(5)
E = 2 / log(2)
assert f"{E:.4f}" == "2.8854" and all(abs((g(x + 1e-5) - g(x - 1e-5)) / 2e-5) < 1e-6 for x in (0, E))
assert ZEROS[0] < 0 < ZEROS[1] < E < ZEROS[2]

ALT = ("Two graphs. Left: 2 to the x minus x squared, with filled points at its zeros -0.767, 2 and 4. Right: 1 minus x squared "
       "over 2 to the x, with the same zeros, and hollow points at the maximum for x = 0 and at the minimum for x = 2.885.")


@figure("t8-dgsc-real-zeros", size=(5.3, 2.5), panels=2, aspect="auto", alt=ALT)
def plot(p, q):
    for c, h, y0, y1, u, v in ((p, f, -1.6, 2.9, -1.35, 4.55), (q, g, -0.9, 1.45, -1.0, 5.4)):
        c.view(-1.75, 6.0, y0 - 0.25 * (y1 - y0) / 4, y1 + 0.5 * (y1 - y0) / 4)
        c.axes(-1.5, 5.6, y0, y1, xlabel="x", ylabel="", xticks=(), yticks=(), over=0.1, zero="")
        c.function(h, u, v, n=160, color="series1")
        for x in ZEROS:
            c.point((x, 0), color="series1", r=2.2)
        c.label((2, 0), "2", pos="below left", size="footnotesize")
        c.label((4, 0), "4", pos="below right", size="footnotesize")
    for x in (0, E):
        q.point((x, g(x)), color="series2", hollow=True, r=2.5)
    q.segment((E, 0), (E, g(E)), color="muted", width=0.5, dash="dashed")
    p.label((0.9, 2.1), "2^x - x^2", pos="right", color="series1", size="footnotesize")
    q.label((5.7, 1.2), "1 - x^2\\,2^{-x}", pos="left", color="series1", size="footnotesize")
