"""N6, Chapter 4, fig:mfn-distribution. A function and its distribution function.

On [0, 1] with Lebesgue measure, f(x) = 2x on [0, 1/2], 1 on [1/2, 3/4] and 4x - 2 on [3/4, 1]. Its distribution
function is lambda(t) = m{f > t} = 1 - t/2 for 0 <= t < 1, (2 - t)/4 for 1 <= t < 2 and 0 for t >= 2. It jumps from
1/2 to 1/4 at t = 1, by m{f = 1} = 1/4, the length of the flat piece of f. Left: f, with the flat piece in a second
colour. Right: lambda, with a hollow dot for the left limit and a filled dot for the value at the jump.

The program checks the formula for lambda against a count of grid points with f > t.
"""

from mhb.figlib import FULL, figure


def f(x):
    if x <= 0.5:
        return 2 * x
    if x <= 0.75:
        return 1.0
    return 4 * x - 2


def lam(t):
    if t < 1:
        return 1 - t / 2
    if t < 2:
        return (2 - t) / 4
    return 0.0


M = 40000
MID = [(i + 0.5) / M for i in range(M)]
for j in range(0, 230):
    t = j / 100
    count = sum(1 for x in MID if f(x) > t) / M
    assert abs(count - lam(t)) < 1e-3, (t, count, lam(t))

ALT = ("Two panels. Left: a function on the unit interval that rises in a line from 0 to 1, stays flat at 1 from "
       "1/2 to 3/4, and then rises steeply to 2. Right: its distribution function, a line falling from 1 to 1/2 as "
       "t goes from 0 to 1, a jump down to 1/4 at t = 1, a line falling to 0 at t = 2, and 0 after that.")


@figure("n6-mfn-distribution", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def distribution(a, b):
    a.axes(0, 1.05, 0, 2.1, xlabel="x", ylabel="", xticks=[0.5, 0.75, 1],
           xticklabels=[r"\tfrac12", r"\tfrac34", "1"], yticks=[1, 2], over=0.1)
    a.path([(0, 0), (0.5, 1)], color="series1", width=1.2)
    a.path([(0.5, 1), (0.75, 1)], color="series2", width=2.2)
    a.path([(0.75, 1), (1, 2)], color="series1", width=1.2)
    a.caption = r"$f$"
    b.axes(0, 2.4, 0, 1.05, xlabel="t", ylabel="", xticks=[1, 2], yticks=[0.25, 0.5, 1],
           yticklabels=[r"\tfrac14", r"\tfrac12", "1"], over=0.1)
    b.path([(0, 1), (1, 0.5)], color="series1", width=1.2)
    b.path([(1, 0.25), (2, 0), (2.4, 0)], color="series1", width=1.2)
    b.segment((1, 0.5), (1, 0.25), color="muted", width=0.5, dash="dashed")
    b.point((1, 0.5), color="series1", hollow=True, r=1.6)
    b.point((1, 0.25), color="series1", r=1.6)
    b.caption = r"$\lambda_f(t) = m\{f > t\}$"
