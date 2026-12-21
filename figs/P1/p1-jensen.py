"""P1, Chapter 4, fig:exp-jensen. Jensen's inequality for phi(x) = e^x and X uniform on {0, 1, 2}.

The three points (x, e^x) lie on the convex graph; their mean (1, (1 + e + e^2)/3) lies above the graph at x = 1,
since E[e^X] = 3.70 > e^(E X) = e = 2.72. The tangent y = e x at x = 1 is a supporting line: it lies below the graph,
so it lies below the three points and below their mean. The program checks the two numbers and the supporting line.
"""

import math

import numpy as np

from mhb.figlib import figure, style

XS = (0, 1, 2)
EPHI = sum(math.exp(x) for x in XS) / 3
assert abs(EPHI - 3.7024) < 1e-4 and abs(math.e - 2.7183) < 1e-4
G = np.linspace(-0.4, 2.3, 300)
assert np.all(np.exp(G) >= math.e * G - 1e-12)

ALT = ("The graph of e to the x, rising and bending upward, with three dots on it at x = 0, 1, 2. A grey dashed "
       "triangle joins the dots. An open dot at x = 1 and height 3.70 marks the mean of the three dots, above the "
       "graph, which has the height e at x = 1. A tangent line touches the graph at x = 1 and stays below it.")


@figure("p1-jensen", size=(4.2, 2.9), aspect="auto", alt=ALT)
def jensen(c):
    c.axes(-0.4, 2.3, 0, 8, xlabel="x", ylabel="", xticks=[1, 2], yticks=[1, 2, 3, 4, 5, 6, 7], origin=(0, 0), halo=True)
    c.function(math.exp, -0.4, 2.1, color="accent", width=style.CURVE)
    c.segment((-0.1, -0.1 * math.e), (2.3, 2.3 * math.e), color="muted", width=style.VECTOR)
    pts = [(x, math.exp(x)) for x in XS]
    c.polygon(pts, color="muted", width=style.CTRL, dash="dashed")
    for p in pts:
        c.point(p, color="accent")
    c.helper((1, 0), (1, EPHI))
    c.point((1, EPHI), hollow=True, r=2.2)
    c.point((1, math.e), color="ink", r=2.0)
    c.label((0.42, 5.6), r"\mathbb{E}[e^X] \approx 3.70", pos="center", size="footnotesize")
    c.arrow((0.55, 5.2), (0.95, 3.85), color="ink", width=style.CTRL)
    c.label((1, math.e), r"e^{\mathbb{E}[X]} = e", pos="below right", size="footnotesize")
    c.label((2.05, math.exp(2.05)), "e^x", pos="left", size="footnotesize")
    c.label((2.3, 2.3 * math.e), r"y = e x", pos="right", size="footnotesize", color="muted")
