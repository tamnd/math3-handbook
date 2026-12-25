"""N13, Chapter 3, fig:hht-opening. The Hilbert transform of the block 1_[0,1].

H 1_[0,1](x) = (1/pi) log|x/(x - 1)|. The program compares this formula with a midpoint sum of the integral at four
points outside the block, and it checks the value (1/pi) log 2 = 0.2206 at x = 2 and the decay like 1/(pi x).
"""

from math import log, pi

from mhb.figlib import figure


def H(x):
    return log(abs(x / (x - 1))) / pi


for x in (-2.0, -0.5, 1.5, 2.0):
    n = 20000
    s = sum(1 / (x - (j + 0.5) / n) for j in range(n)) / (n * pi)
    assert abs(s - H(x)) < 1e-6
assert abs(H(2) - log(2) / pi) < 1e-15 and round(H(2), 4) == 0.2206
assert abs(1000 * pi * H(1000) - 1) < 1e-3 and abs(1000 * pi * H(-1000) + 1) < 1e-3

TOP = 1.35
ALT = ("Graphs over -3 < x < 4. A dashed block of height 1 over [0, 1]. The transform is negative for x < 1/2, falls "
       "to minus infinity at 0 from both sides, rises through 0 at x = 1/2 to plus infinity at 1, and then decreases. "
       "A dot at x = 2 has the height 0.2206. A thin curve 1/(pi x) is near the transform for large |x|.")


def pieces(f, a, b, n=600):
    pts = [(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]
    return [p for p in pts if abs(p[1]) <= TOP]


@figure("n13-hht-opening", size=(4.4, 2.5), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-3, 4, -TOP, TOP, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1], over=0.15)
    c.path([(-2, -0.03), (-2, 0.03)], color="ink", width=0.5)
    c.path([(-0.04, -1), (0.04, -1)], color="ink", width=0.5)
    c.label((-2, 0), r"-2", pos="above", size="scriptsize", gap=4)
    c.label((0.1, -1), r"-1", pos="right", size="scriptsize", gap=3)
    c.path(pieces(lambda x: 1 / (pi * x), -3, -0.2), color="muted", width=0.6)
    c.path(pieces(lambda x: 1 / (pi * x), 0.2, 4), color="muted", width=0.6)
    c.path([(-3, 0), (0, 0)], color="ink", width=1.2, dash="dashed")
    c.path([(0, 0), (0, 1), (1, 1), (1, 0)], color="ink", width=1.2, dash="dashed")
    c.path([(1, 0), (4, 0)], color="ink", width=1.2, dash="dashed")
    c.path(pieces(H, -3, -0.0001, 1500), color="accent", width=1.4)
    c.path(pieces(H, 0.0001, 0.9999, 1500), color="accent", width=1.4)
    c.path(pieces(H, 1.0001, 4, 1500), color="accent", width=1.4)
    c.point((2, H(2)), label=r"0.2206", pos="above right", color="accent", size="scriptsize", r=1.5)
    c.label((0.5, 1), r"1_{[0,1]}", pos="above", size="scriptsize")
    c.label((1.15, H(1.15)), r"H 1_{[0,1]}", pos="right", color="accent", size="scriptsize", gap=5)
    c.label((-0.6, -1 / (0.6 * pi)), r"\frac{1}{\pi x}", pos="below left", color="muted", size="scriptsize")
