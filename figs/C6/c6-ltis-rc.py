"""C6, Chapter 1, fig:ltis-rc. The circuit with a resistor and a capacitor, and its answer to a unit step.

With RC = 1 ms the answer is v(t) = 1 - exp(-t/RC). The recursion of prop:ltis-rc-sampled at 8000 samples a second
has a = exp(-1/8) = 0.8825. The program checks that its values agree with v at the sample times to 10^-12."""

import math

from mhb.figlib import FULL, figure

from _ltis import Ax

A = math.exp(-1 / 8)
V = [0.0]
for _ in range(40):
    V.append(A * V[-1] + (1 - A))
assert abs(A - 0.8825) < 5e-5
assert all(abs(v - (1 - math.exp(-n / 8))) < 1e-12 for n, v in enumerate(V))

ALT = ("On the left a circuit: a source with the voltage u on the left, a resistor R in the upper wire, and a "
       "capacitor C on the right with the voltage v between its plates. On the right a curve that rises from 0 toward "
       "1, fast at first and then slowly. After 1 millisecond it is at 0.632. Dots every eighth of a millisecond lie "
       "on the curve.")


@figure("c6-ltis-rc", size=(FULL, 1.9), panels=2, ratios=(2, 3), aspect="auto", share=False, alt=ALT)
def circuit(cs):
    a, b = cs
    a.view(-0.3, 1.75, -0.15, 1.45)
    kw = dict(width=0.9)
    a.polyline([(0, 0.8), (0, 1.2), (0.4, 1.2)], **kw)
    a.polygon([(0.4, 1.13), (0.85, 1.13), (0.85, 1.27), (0.4, 1.27)], **kw)
    a.polyline([(0.85, 1.2), (1.3, 1.2), (1.3, 0.66)], **kw)
    a.segment((1.14, 0.66), (1.46, 0.66), width=1.3)
    a.segment((1.14, 0.56), (1.46, 0.56), width=1.3)
    a.polyline([(1.3, 0.56), (1.3, 0.0), (0, 0.0), (0, 0.42)], **kw)
    a.circle((0, 0.61), 0.19, color="ink", width=0.9)
    a.label((0, 0.61), "u", pos="center")
    a.label((0.625, 1.13), "R", pos="below", gap=3)
    a.label((1.14, 0.61), "C", pos="left", gap=4)
    a.point((1.3, 1.2), "v", pos="right", color="accent", r=1.8)
    a.caption = "the circuit"
    b.view(-0.3, 3.0, -0.2, 1.4)
    ax = Ax(b, (0, 4.2), (0, 1.1), 2.6, 1.2, xticks=[(k, str(k)) for k in range(1, 5)], yticks=[(1, "1")],
            xlabel=r"t \text{ (ms)}", ylabel="v")
    b.segment(ax(0, 1), ax(4.2, 1), color="muted", width=0.5, dash="dotted")
    ax.curve([(t / 50, 1 - math.exp(-t / 50)) for t in range(0, 206)], color="accent", width=1.0)
    for n in range(33):
        b.point(ax(n / 8, V[n]), color="accent", r=1.4)
    b.caption = "the answer to a step"
