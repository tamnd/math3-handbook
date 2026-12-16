"""P2, Chapter 4, fig:mle-uniform (02-mle-estimators.md). The likelihood of theta for a uniform(0, theta) sample.

The data are five values with the maximum 4.7. L(theta) = theta^(-5) for theta >= 4.7 and 0 below. The program asserts
that L has no critical point: it is 0 left of the maximum, jumps there, and falls to the right, so the maximum of L is
at theta = max x_i, where the derivative does not vanish.
"""

from mhb.figlib import FULL, figure, style

DATA = [2.1, 4.7, 0.8, 3.9, 3.2]
M = max(DATA)
N = len(DATA)
SCALE = 1000


def lik(t):
    return t ** (-N) if t >= M else 0.0


assert M == 4.7
grid = [3 + i / 1000 for i in range(5001)]
assert max(grid, key=lik) == M
assert all(lik(u) > lik(v) for u, v in zip(grid, grid[1:]) if u >= M)
assert abs(SCALE * lik(M) - 0.4357) < 1e-3

ALT = ("The likelihood of theta for five values with the maximum 4.7. The curve is 0 from theta 3 up to 4.7, jumps to "
       "its largest value at 4.7, marked by a dot, and then falls like theta to the power minus 5. The five data "
       "values are shown as ticks on the axis.")


@figure("p2-mle-uniform", size=(FULL, 1.8), aspect="auto", alt=ALT)
def uniform(a):
    a.axes(0, 8, 0, 0.5, xlabel=r"\theta", ylabel=r"10^3 L(\theta)", xticks=[1, 2, 3, 4, 5, 6, 7, 8],
           yticks=[0.2, 0.4], over=0.25, zero="0")
    a.segment((0, 0), (M, 0), color="accent", width=style.CURVE)
    a.function(lambda t: SCALE * lik(t), M, 8, color="accent", width=style.CURVE)
    a.segment((M, 0), (M, SCALE * lik(M)), color="ink", width=style.CTRL, dash="dashed")
    a.point((M, 0), color="accent", hollow=True)
    a.point((M, SCALE * lik(M)), color="accent")
    a.label((M, SCALE * lik(M)), r"\hat\theta = \max_i x_i = 4.7", pos="right", size="scriptsize")
    for x in DATA:
        a.point((x, 0), color="ink", r=1.3)
    a.label((1.9, 0.04), r"\text{data}", pos="above", size="scriptsize")
