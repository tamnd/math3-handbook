"""P8, Chapter 1, fig:sgv-psi2. The function F(s) = E exp(X^2/s^2) for three laws, with the level 2.

Uniform on [-1, 1]: the series of 1/(k! (2k + 1) s^(2k)). A random sign: exp(1/s^2). Standard Gaussian:
(1 - 2/s^2)^(-1/2) for s > sqrt 2. The program finds the three places where F = 2 and checks the norms 0.773,
1/sqrt(log 2) = 1.201 and sqrt(8/3) = 1.633.
"""

import math

from mhb.figlib import WIDE, figure


def uniform(s):
    return sum(s ** (-2 * k) / (math.factorial(k) * (2 * k + 1)) for k in range(40))


def sign(s):
    return math.exp(1 / (s * s))


def gauss(s):
    return (1 - 2 / (s * s)) ** -0.5


def solve(f, level, lo, hi):
    """The s in (lo, hi) with f(s) = level, for a decreasing f."""
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > level else (lo, m)
    return hi


LAWS = [(uniform, "series1", 0.4), (sign, "series2", 0.4), (gauss, "series3", math.sqrt(2) + 1e-9)]
NORMS = [solve(f, 2, lo, 9) for f, _, lo in LAWS]
assert math.isclose(NORMS[0], 0.7727077, rel_tol=1e-6)
assert math.isclose(NORMS[1], 1 / math.sqrt(math.log(2)), rel_tol=1e-12)
assert math.isclose(NORMS[2], math.sqrt(8 / 3), rel_tol=1e-12)
TOP, END = 4.0, 3.0

ALT = ("Three falling curves over the axis of s. Each crosses the dashed level 2 once, at 0.773 for the uniform law, "
       "at 1.201 for a random sign and at 1.633 for a Gaussian variable. All three tend to 1.")


@figure("p8-sgv-psi2", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def psi2(c):
    c.axes(0.4, END + 0.12, 0.7, TOP + 0.25, xlabel="s", ylabel="", xticks=[0.5, 1, 1.5, 2, 2.5, 3], yticks=[1, 2, 3, 4],
           origin=(0.4, 0.7), over=0.0, zero="")
    c.segment((0.4, 2), (END, 2), color="muted", width=0.6, dash="dashed")
    for (f, col, lo), s in zip(LAWS, NORMS):
        s0 = solve(f, TOP, lo, 9)
        c.curve([(s0 + (END - s0) * (i / 160) ** 2, f(s0 + (END - s0) * (i / 160) ** 2)) for i in range(161)],
                color=col)
        c.point((s, 2), color=col, r=1.7)
        c.label((s, 2), f"{s:.3f}", pos="above right", size="footnotesize", color=col, gap=2.5)
    for (f, col, lo), word, y, pos in zip(LAWS, ("uniform", "sign", "Gaussian"), (2.55, 3.5, 3.5),
                                          ("right", "right", "right")):
        c.label((solve(f, y, lo, 9), y), word, pos=pos, math=False, size="footnotesize", color=col, gap=3)
