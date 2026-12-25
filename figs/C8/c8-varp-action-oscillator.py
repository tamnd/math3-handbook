"""C8, Chapter 3, fig:varp-action-oscillator. The action of x + s h for the oscillator on [0, T], T = 1 and T = 4.

x = sin t/sin T, h = sin(pi t/T) and S(x + s h) = cot(T)/2 + (s^2/2) I with I = (T/2)(pi^2/T^2 - 1). The program
computes the action by the midpoint rule and asserts this formula for some s, the values 0.321046 and 0.431846 at
s = 0, I = 4.434802 and -0.766299, and that I changes sign at T = pi.
"""

import math

from mhb.figlib import figure


def second(T):
    return T / 2 * (math.pi ** 2 / T ** 2 - 1)


def exact(T, s):
    return 0.5 / math.tan(T) + s * s / 2 * second(T)


def action(T, s, n=4000):
    k, tot, w = T / n, 0.0, math.pi / T
    for i in range(n):
        t = (i + 0.5) * k
        q = math.sin(t) / math.sin(T) + s * math.sin(w * t)
        v = math.cos(t) / math.sin(T) + s * w * math.cos(w * t)
        tot += (v * v - q * q) / 2
    return tot * k


for T, s0, i0 in ((1, 0.321046, 4.434802), (4, 0.431846, -0.766299)):
    assert abs(exact(T, 0) - s0) < 5e-7 and abs(second(T) - i0) < 5e-7
    for s in (-1.0, -0.3, 0.5):
        assert abs(action(T, s) - exact(T, s)) < 1e-5
assert second(math.pi - 1e-6) > 0 > second(math.pi + 1e-6) and abs(second(math.pi)) < 1e-15

SS = [-1 + k / 100 for k in range(201)]
ALT = ("Two parabolas over the parameter s. The one for T = 1 opens upward steeply from its lowest point at s = 0. The "
       "one for T = 4 opens downward gently from its highest point at s = 0, a little higher on the vertical axis.")


@figure("c8-varp-action-oscillator", size=(4.6, 2.7), aspect="auto", alt=ALT)
def osc(c):
    c.axes(-1.05, 1.05, 0, 1.6, xlabel="s", ylabel="S(x + sh)", xticks=(-1, -0.5, 0.5, 1), yticks=(1,), over=0.08,
           zero="")
    c.curve([(s, exact(1, s)) for s in SS if exact(1, s) <= 1.6], color="series1")
    c.curve([(s, exact(4, s)) for s in SS], color="series2")
    c.point((0, exact(1, 0)), color="series1", r=2.2)
    c.point((0, exact(4, 0)), color="series2", r=2.2)
    c.label((0.6, exact(1, 0.6)), "T = 1", pos="right", color="series1", size="footnotesize", gap=5)
    c.label((0.8, exact(4, 0.8)), "T = 4", pos="above right", color="series2", size="footnotesize", gap=3)
