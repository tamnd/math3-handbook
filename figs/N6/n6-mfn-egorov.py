"""N6, Chapter 4, fig:mfn-egorov. The powers x^n converge uniformly off a short interval near 1.

The curves are x^n on [0, 1] for n = 1, 2, 4, 8, 16, 32. On [0, 0.9] each x^n is at most 0.9^n, its value at 0.9,
marked by a dot. Since 0.9^n < 0.1 exactly when n >= 22, all x^n with n >= 22 stay below the dashed line at 0.1 on
[0, 0.9]. On the shaded interval (0.9, 1] the curves rise to 1 and the convergence is not uniform.

The program checks the threshold 22 and the bound x^n <= 0.9^n on a grid of [0, 0.9].
"""

from mhb.figlib import FULL, figure

NS = [1, 2, 4, 8, 16, 32]
N0 = next(n for n in range(1, 100) if 0.9 ** n < 0.1)
assert N0 == 22 and 0.9 ** 21 > 0.1
assert all((i / 1000) ** n <= 0.9 ** n for n in NS for i in range(901))

ALT = ("The curves x to the power n on the unit interval for n = 1, 2, 4, 8, 16 and 32, all from 0 to 1, each "
       "steeper near 1 than the last. The strip from 0.9 to 1 is shaded. A dot marks each curve at x = 0.9, at "
       "heights 0.9, 0.81, 0.66, 0.43, 0.19 and 0.03, and a dashed line runs at height 0.1.")


@figure("n6-mfn-egorov", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def egorov(p):
    p.region([(0.9, 0), (1, 0), (1, 1), (0.9, 1)], color="muted", k=0.8)
    p.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="", xticks=[0.5, 0.9, 1], yticks=[0.1, 0.5, 1], over=0.1)
    p.segment((0, 0.1), (0.9, 0.1), color="muted", width=0.5, dash="dashed")
    for n in NS:
        p.function(lambda x, n=n: x ** n, 0, 1, n=200, color="accent", width=0.9)
        p.point((0.9, 0.9 ** n), color="ink", r=1.3)
    p.label((0.62, 0.62), "x", pos="above left", size="footnotesize")
    p.label((0.952, 0.16), "x^{32}", pos="right", size="footnotesize")
