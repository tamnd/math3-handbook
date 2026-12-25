"""N9, Chapter 5, fig:pht-schemes. The explicit scheme on a block with lambda = 0.45 and 0.55, N = 20, 20 steps.

The program checks the ranges of the values: 0 to 0.709 for 0.45, and -1.48 to 2.73 for 0.55.
"""

from mhb.figlib import FULL, figure

N, STEPS = 20, 20
START = [1.0 if 6 <= j <= 14 else 0.0 for j in range(N + 1)]


def run(lam):
    u = list(START)
    for _ in range(STEPS):
        u = [0.0] + [u[j] + lam * (u[j + 1] - 2 * u[j] + u[j - 1]) for j in range(1, N)] + [0.0]
    return u


GOOD, BAD = run(0.45), run(0.55)
assert min(GOOD) == 0 and round(max(GOOD), 3) == 0.709
assert round(min(BAD), 2) == -1.48 and round(max(BAD), 2) == 2.73

ALT = ("Two panels with a thin block of the height 1 between x = 0.3 and 0.7 and 21 dots. (a) The dots lie on a smooth hill "
       "with the top 0.71. (b) The dots jump up and down from point to point, between -1.48 and 2.73.")


@figure("n9-pht-schemes", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def schemes(left, right):
    for c, u, lo, hi, over, ticks, name in ((left, GOOD, 0, 1.1, 0.06, [0.5, 1], "$\\lambda = 0.45$"),
                                            (right, BAD, -1.7, 2.9, 0.2, [-1, 1, 2], "$\\lambda = 0.55$")):
        c.axes(0, 1, lo, hi, xlabel="x", ylabel="", xticks=[0.3, 0.7, 1], yticks=ticks, over=over if lo else 0.06,
               halo=("x0.3", "x0.7"))
        c.path([(0, 0), (0.3, 0), (0.3, 1), (0.7, 1), (0.7, 0), (1, 0)], color="muted", width=0.6)
        c.path([(j / N, v) for j, v in enumerate(u)], color="series2", width=0.5)
        for j, v in enumerate(u):
            c.point((j / N, v), color="series2", r=1.2)
        c.caption = name
