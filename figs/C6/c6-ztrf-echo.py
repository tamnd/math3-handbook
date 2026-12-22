"""C6, Chapter 5, fig:ztrf-echo. An echo and the filter that removes it.

The record is y[n] = x[n] + 0.6 x[n-40]. The inverse filter has the taps (-0.6)^k at the times 40k. The program checks
that the taps at 0 and 40 leave x[n] - 0.36 x[n-80], and that all the taps give x back."""

import math

from mhb.figlib import FULL, figure

from _ltis import Ax

A, D, N, L = 0.6, 40, 140, 26


def x(n):
    return math.sin(math.pi * n / L) ** 2 * math.sin(2 * math.pi * n / 9) if 0 <= n <= L else 0.0


def y(n):
    return x(n) + A * x(n - D)


def back(n, terms):
    return sum((-A) ** k * y(n - k * D) for k in range(terms))


assert all(abs(back(n, 2) - (x(n) - 0.36 * x(n - 2 * D))) < 1e-12 for n in range(N))
assert all(abs(back(n, 20) - x(n)) < 1e-12 for n in range(N))

ALT = ("Three plots. The first has the short sound above and the record below, in which a copy of the sound follows "
       "at 40 with the size 0.6. The second shows stems at 0, 40, 80, 120 and 160 with the heights 1, -0.6, 0.36, "
       "-0.216 and 0.13. The third has two rows: a dashed curve with the sound and a small copy at 80, and a solid "
       "curve with only the sound.")


@figure("c6-ztrf-echo", size=(FULL, 1.8), panels=3, aspect="equal", alt=ALT)
def echo(cs):
    w = 1.42
    a, b, c = cs
    for k in cs:
        k.view(-0.2, 1.72, -0.2, 1.42)
    tk = [(40, "40"), (80, "80"), (120, "120")]

    def rows(can, f, g):
        up = Ax(can, (0, N), (-1, 1), w, 0.6, low=0.72, xticks=[(t, "") for t, _ in tk], over=0.08, bare=True)
        lo = Ax(can, (0, N), (-1, 1), w, 0.6, low=0.0, xticks=[(t, "") for t, _ in tk], over=0.08, bare=True,
                xlabel="n")
        for t, s in tk:
            can.label(lo(t, -0.72), s, pos="below", size="scriptsize", gap=0)
        ts = [i / 4 for i in range(4 * N + 1)]
        up.curve([(t, f(t)) for t in ts], color="accent", dash="dashed", width=1.0)
        lo.curve([(t, g(t)) for t in ts], color="accent", width=1.0)

    rows(a, x, y)
    a.label((0.75, 1.2), "x", size="scriptsize", pos="center")
    a.label((0.95, 0.52), "y", size="scriptsize", pos="center")
    a.caption = "the sound and the record"
    ax = Ax(b, (-8, 175), (-1.1, 1.1), w, 1.2, low=0.04, xticks=[(40, ""), (80, "80"), (120, ""), (160, "160")],
            yticks=[(1, "1"), (-0.6, "-0.6"), (0.36, "")], xlabel="n", over=0.08)
    ax.stems([(40 * k, (-A) ** k) for k in range(5)], color="accent")
    b.label(ax(80, 0.36), "0.36", pos="above", size="scriptsize")
    b.caption = "the inverse filter"
    rows(c, lambda t: back(t, 2), lambda t: back(t, 20))
    c.label((0.75, 1.32), "two taps", math=False, size="scriptsize", pos="center")
    c.label((0.75, 0.55), "all taps", math=False, size="scriptsize", pos="center")
    c.caption = "after the filter"
