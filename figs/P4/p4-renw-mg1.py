"""P4, Chapter 7, fig:renw-mg1. The Pollaczek-Khinchine formula for three service laws with the mean 1.

L = rho + rho^2 E[B^2] / (2 (1 - rho)) with E[B^2] = 1, 2 and 3 for the constant, the exponential and the gamma law
with shape 1/2. The dots are the simulated values of the Go program at rho = 0.8, and the program checks that each is
within 0.05 of the formula.
"""

from mhb.figlib import WIDE, figure

LAWS = [("constant", 1, 2.404, "series1"), ("exponential", 2, 3.963, "series2"),
        ("gamma, shape 1/2", 3, 5.609, "series3")]


def mean_length(rho, m2):
    return rho + rho * rho * m2 / (2 * (1 - rho))


assert all(abs(mean_length(0.8, m2) - sim) < 0.05 for _, m2, sim, _ in LAWS)
END = 0.87

ALT = ("Three curves that rise from 0 with the load rho, slowly at first and steeply near 1. At the load 0.8 the "
       "constant law gives 2.4, the exponential law 4 and the gamma law with shape one half 5.6, each marked by a dot.")


@figure("p4-renw-mg1", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def mg1(c):
    c.axes(0, 1, 0, 10, xlabel=r"\rho", ylabel="L", xticks=[0.2, 0.4, 0.6, 0.8, 1], yticks=[2, 4, 6, 8, 10], over=0.03)
    c.path([(1, 0), (1, 10)], color="muted", width=0.6, dash="dashed")
    for name, m2, sim, col in LAWS:
        c.curve([(END * i / 200, mean_length(END * i / 200, m2)) for i in range(201)], color=col, width=1.0)
        c.point((0.8, sim), color=col, r=1.9)
    c.label((0.05, 8.6), "gamma, shape 1/2", pos="right", size="footnotesize", color="series3", math=False)
    c.label((0.05, 7.4), "exponential", pos="right", size="footnotesize", color="series2", math=False)
    c.label((0.05, 6.2), "constant", pos="right", size="footnotesize", color="series1", math=False)
