"""C5, Chapter 10, fig:jll-subgaussian. The two-sided tails P(|X| >= s) of three variables with variance proxy 1: a
standard normal variable, a random sign and a variable uniform on [-1, 1], with the sub-Gaussian bound
2 exp(-s^2/2) of Section 10.2, for s from 0 to 4 on a logarithmic scale. The sign and the uniform variable have no
tail beyond s = 1, so their lines drop to the bottom of the plot there. The program checks the tails and the bounds
at s = 2 and s = 3 that the text quotes, and that each tail lies below the bound."""

import math

from mhb.figlib import FULL, figure

FLOOR = 1e-4


def normal_tail(s):
    return math.erfc(s / math.sqrt(2))


def bound(s):
    return 2 * math.exp(-s * s / 2)


S = [i / 50 for i in range(201)]
assert [round(normal_tail(2), 4), round(bound(2), 3)] == [0.0455, 0.271]
assert [round(normal_tail(3), 4), round(bound(3), 4)] == [0.0027, 0.0222]
assert all(normal_tail(s) <= bound(s) and max(1 - s, 0) <= bound(s) for s in S)
assert all(bound(s) >= 1 for s in S if s <= 1) and bound(4) > FLOOR

ALT = ("A plot of tail probabilities against s from 0 to 4 on a logarithmic scale from 0.0001 to 2. The dashed "
       "bound 2 exp(-s^2/2) starts at 2 and falls to about 0.0007 at s = 4. The normal tail starts at 1 and falls "
       "below the bound everywhere, and it leaves the plot near s = 3.9. The sign tail stays at 1 up to s = 1, and the "
       "uniform tail falls from 1 towards 0 on [0, 1]. Both lines end at s = 1, beyond which both tails are 0.")


def y(v):
    return math.log10(max(v, FLOOR))


@figure("c5-jll-subgaussian", size=(FULL, 2.3), aspect="auto", alt=ALT)
def subgaussian(c):
    c.axes(0, 4.1, -4, y(2), xlabel="s", ylabel="", xticks=[1, 2, 3, 4], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["0.0001", "0.001", "0.01", "0.1", "1"], origin=(0, -4), zero="", over=0.05)
    c.path([(s, y(bound(s))) for s in S], color="ink", width=0.8, dash="dashed")
    c.path([(s, y(normal_tail(s))) for s in S if normal_tail(s) >= FLOOR], color="series1", width=0.9)
    c.path([(0, 0), (1, 0)], color="series2", width=0.9, dash="dash dot")
    c.path([(s, y(1 - s)) for s in S if s < 1], color="series3", width=0.9, dash="dotted")
    c.label((2.6, y(bound(2.6))), r"2 e^{-s^2/2}", pos="above right", size="scriptsize")
    c.label((2.5, y(normal_tail(2.5))), "normal", pos="below left", color="series1", size="scriptsize",
            math=False)
    c.label((0.85, 0), "sign", pos="below", color="series2", size="scriptsize", math=False)
    c.label((0.6, y(0.4)), "uniform", pos="left", color="series3", size="scriptsize", math=False)
