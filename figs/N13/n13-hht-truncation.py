"""N13, Chapter 3, fig:hht-truncation. The truncated transforms of the block 1_[0,1] near its jump at 0.

H_e f(x) is 1/pi times the integral of 1/(x - y) over the y in [0, 1] with |x - y| > e. For 0 < e < 1/2 and
-1/2 < x < 1/2 it is (1/pi) log(e/(1 - x)) for |x| <= e and Hf(x) = (1/pi) log|x/(x - 1)| for |x| > e. The program
compares both cases with midpoint sums of the integral and checks the values -0.512, -0.954, -1.466 at 0.
"""

from math import log, pi

from mhb.figlib import figure

EPS = [0.2, 0.05, 0.01]


def Hf(x):
    return log(abs(x / (x - 1))) / pi


def H(e, x):
    return log(e / (1 - x)) / pi if abs(x) <= e else Hf(x)


def quad(a, b, x, n=4000):
    """The integral of 1/(x - y) over [a, b], with x outside, on a grid that is fine near x."""
    if b <= a:
        return 0.0
    u, v = sorted((abs(x - a), abs(x - b)))
    r = (v / u) ** (1 / n)
    s = sum(1 / (u * r ** (j + 0.5)) * (u * r ** (j + 1) - u * r ** j) for j in range(n))
    return s if x > b else -s


for e in EPS:
    for x in (-0.45, -0.1, -0.004, 0.0, 0.004, 0.03, 0.1, 0.25, 0.45):
        s = quad(0.0, min(1, x - e), x) + quad(max(0.0, x + e), 1.0, x)
        assert abs(s / pi - H(e, x)) < 1e-5
assert [round(H(e, 0), 3) for e in EPS] == [-0.512, -0.954, -1.466]

ALT = ("Graphs over -0.5 < x < 0.5. A thin curve Hf falls to minus infinity at 0 from both sides. Three thicker curves "
       "leave it at the distances 0.2, 0.05 and 0.01 from 0 and cross the axis at the heights -0.512, -0.954 and "
       "-1.466 as nearly flat pieces.")

LOW = -1.9
XS = [k / 4000 for k in range(-2000, 2001)]


@figure("n13-hht-truncation", size=(4.2, 2.6), aspect="auto", alt=ALT)
def truncation(c):
    c.axes(-0.5, 0.5, LOW, 0.12, xlabel="x", ylabel="", xticks=[-0.4, -0.2, 0.2, 0.4], yticks=[], over=0.03, zero="",
           bare="x0.4")
    for sign in (-1, 1):
        c.path([(x, Hf(x)) for x in XS if x * sign > 0 and Hf(x) >= LOW], color="muted", width=0.6)
    for e, w in zip(EPS, (1.5, 1.5, 1.5)):
        inner = [(-e + 2 * e * k / 60, H(e, -e + 2 * e * k / 60)) for k in range(61)]
        c.path(inner, color="accent", width=w)
        c.point((0, H(e, 0)), color="accent", r=1.4)
    c.label((-0.2, H(0.2, -0.2)), r"\varepsilon = 0.2", pos="below left", color="accent", size="scriptsize")
    c.label((-0.05, H(0.05, -0.05)), r"\varepsilon = 0.05", pos="left", color="accent", size="scriptsize", gap=5)
    c.label((-0.01, H(0.01, -0.01)), r"\varepsilon = 0.01", pos="left", color="accent", size="scriptsize", gap=5)
    c.label((0, H(0.2, 0)), "-0.512", pos="above left", size="scriptsize", gap=4)
    c.label((0.04, H(0.05, 0)), "-0.954", pos="right", size="scriptsize", gap=5)
    c.label((0.01, H(0.01, 0)), "-1.466", pos="right", size="scriptsize", gap=5)
    c.label((0.3, Hf(0.3)), "Hf", pos="below right", color="muted", size="scriptsize")
