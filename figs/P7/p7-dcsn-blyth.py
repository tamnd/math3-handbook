"""P7, Chapter 2, fig:dcsn-blyth. Blyth's method for a normal mean. Panel (a): the risk 1 of X and the risks of the
Bayes rules j X/(1 + j) for the priors N(0, j). Panel (b): the difference of the Bayes risks for the measure of mass
j^(d/2), which is j^(d/2) d/(1 + j), for d = 1 and d = 2. The program checks the Bayes risk j/(1 + j) by quadrature.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def risk(j, t):
    return (j * j + t * t) / (1 + j) ** 2


for j in (1, 4, 16):
    t = np.linspace(-14 * math.sqrt(j), 14 * math.sqrt(j), 20001)
    w = np.exp(-t * t / (2 * j)) / math.sqrt(2 * math.pi * j) * (t[1] - t[0])
    assert abs(np.sum(w * risk(j, t)) - j / (1 + j)) < 1e-9
    assert abs(risk(j, math.sqrt(1 + 2 * j)) - 1) < 1e-12

JS = np.linspace(0, 8, 161) ** 2

ALT = ("(a) A thick horizontal line at the height 1 and three parabolas with the lowest points at 0, at the heights "
       "0.25, 0.64 and 0.89. The parabolas cross the line, and the flattest one crosses it farthest from 0. (b) Two "
       "curves over j from 0 to 64: the dashed one rises toward the dotted height 2, and the solid one has a top of "
       "1/2 at j = 1 and falls slowly.")


@figure("p7-dcsn-blyth", size=(FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def blyth(a, b):
    a.axes(-7, 7, 0, 2.1, xlabel="\\theta", ylabel="", xticks=[-5, 0, 5], yticks=[1, 2], over=0.1, origin=(-7, 0))
    a.segment((-7, 1), (7, 1), color="ink", width=1.8)
    for j, col, dash in ((1, "muted", "solid"), (4, "ink", "dashed"), (16, "accent", "solid")):
        top = min(7.0, math.sqrt(2.1 * (1 + j) ** 2 - j * j))
        a.curve([(float(t), risk(j, float(t))) for t in np.linspace(-top, top, 121)], color=col, dash=dash)
    a.label((0, 0.27), "j = 1", pos="below", color="muted", size="footnotesize")
    a.label((5.0, 1.72), "j = 4", pos="above left", size="footnotesize")
    a.label((-4.6, 0.86), "j = 16", pos="below", color="accent", size="footnotesize")
    a.caption = "risks"
    b.axes(0, 64, 0, 2.1, xlabel="j", ylabel="", xticks=[20, 40, 60], yticks=[1, 2], over=0.1)
    b.segment((0, 2), (64, 2), color="muted", width=0.5, dash="dotted")
    b.curve([(float(j), 2 * float(j) / (1 + float(j))) for j in JS], color="ink", dash="dashed", width=1.0)
    b.curve([(float(j), math.sqrt(j) / (1 + float(j))) for j in JS])
    b.label((30, 1.9), "d = 2", pos="below", size="footnotesize")
    b.label((30, 0.2), "d = 1", pos="above", color="accent", size="footnotesize")
    b.caption = "difference of the Bayes risks"
