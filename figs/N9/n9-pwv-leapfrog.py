"""N9, Chapter 6, fig:pwv-leapfrog. The leapfrog scheme after 18 steps with the Courant numbers 1 and 1.05.

The step in space is 0.1, c = 1, the start is max(0, 1 - x^2)^3 from rest with the start eq:pwv-leapfrog-start. The
program checks that the first row is exact up to rounding, and that the second one runs from -3.00 to 3.02.
"""

from mhb.figlib import FULL, figure

DELTA, STEPS, N = 0.1, 18, 40
XS = [DELTA * (j - N) for j in range(2 * N + 1)]


def g(x):
    return max(0.0, 1 - x * x) ** 3


def exact(x, t):
    return (g(x + t) + g(x - t)) / 2


def run(lam):
    old = [g(x) for x in XS]
    now = [0.0] + [old[j] + lam ** 2 / 2 * (old[j + 1] - 2 * old[j] + old[j - 1]) for j in range(1, 2 * N)] + [0.0]
    for _ in range(STEPS - 1):
        old, now = now, [0.0] + [2 * now[j] - old[j] + lam ** 2 * (now[j + 1] - 2 * now[j] + now[j - 1])
                                 for j in range(1, 2 * N)] + [0.0]
    return now


GOOD, BAD = run(1.0), run(1.05)
assert max(abs(v - exact(x, 1.8)) for x, v in zip(XS, GOOD)) < 1e-12
assert f"{min(BAD):.2f} {max(BAD):.2f}" == "-3.00 3.02"
assert abs(STEPS * 1.05 * DELTA - 1.89) < 1e-12

ALT = ("Two panels over x from -3 to 3. (a) The dots lie on a curve with two humps of the height 0.5 at x = -1.8 and "
       "x = 1.8. (b) The dots, joined by thin lines, jump up and down from point to point in the whole middle part, "
       "most strongly near x = -1 and x = 1, where they reach 3 and -3, and less at x = 0. The exact curve with its "
       "two low humps is a dark line through them, small against them.")


@figure("n9-pwv-leapfrog", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(left, right):
    for c, row, t, lo, hi, ticks, name in ((left, GOOD, 1.8, 0, 0.6, [0.5], r"$\lambda = 1$"),
                                           (right, BAD, 1.89, -3.3, 3.3, [-3, 3], r"$\lambda = 1.05$")):
        c.axes(-3.5, 3.6, lo, hi, xlabel="x", ylabel="", xticks=[-3, 3], yticks=ticks, over=0.04 * (hi - lo), zero="")
        keep = [(x, v) for x, v in zip(XS, row) if abs(x) < 3.05]
        if lo:
            c.path(keep, color="series2", width=0.4)
        c.function(lambda x, t=t: exact(x, t), -3.1, 3.1, n=300, color="ink", width=0.8)
        for p in keep:
            c.point(p, color="series2", r=1.1)
        c.caption = name
