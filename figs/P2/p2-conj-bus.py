"""P2, Chapter 7, fig:conj-bus (06-conj-predictive.md). Predictive and plug-in chances of a long wait.

Lan's posterior for the bus rate is Gamma(12, 105) (ex:conj-bus). The predictive chance of a gap longer than t is
(105 / (105 + t))^12; the plug-in law Exp(10/85) gives exp(-10 t / 85). The program checks the predictive formula against
a numerical integral over the posterior, asserts the values 0.201 and 0.171 at t = 15 and 0.0044 and 0.0009 at t = 60,
and draws both on a log10 scale.
"""

import math

from conjkit import gamma_pdf, graph

from mhb.figlib import FULL, figure, style

A, B, RATE = 12, 105, 10 / 85


def pred(t):
    return (B / (B + t)) ** A


def plug(t):
    return math.exp(-RATE * t)


H = 1e-4
_num = sum(math.exp(-(i + 0.5) * H * 15) * gamma_pdf((i + 0.5) * H, A, B) * H for i in range(int(1 / H)))
assert abs(_num - pred(15)) < 1e-6
assert round(pred(15), 3) == 0.201 and round(plug(15), 3) == 0.171
assert round(pred(60), 4) == 0.0044 and round(plug(60), 4) == 0.0009

ALT = ("The wait t from 0 to 60 minutes across, the chance of a longer wait up on a logarithmic scale from 0.001 to 1. "
       "A dashed straight line falls from 1 to below 0.001. A solid curve starts at 1 with it and bends upward away "
       "from it, ending near 0.004.")


@figure("p2-conj-bus", size=(FULL, 2.0), aspect="auto", alt=ALT)
def bus(a):
    a.axes(0, 62, -3.2, 0, xlabel="t", ylabel="", xticks=[0, 15, 30, 45, 60], yticks=[-3, -2, -1, 0],
           yticklabels=["0.001", "0.01", "0.1", "1"], origin=(0, -3.2), zero="", over=0.05)
    a.curve(graph(lambda t: math.log10(plug(t)), 0, 60), color="ink", width=style.VECTOR, dash="dashed")
    a.curve(graph(lambda t: math.log10(pred(t)), 0, 60), color="accent", width=style.CURVE)
    a.label((52, math.log10(pred(52))), r"\big(\tfrac{105}{105 + t}\big)^{12}", pos="above", color="accent")
    a.label((40, math.log10(plug(40))), r"e^{-10t/85}", pos="below left")
