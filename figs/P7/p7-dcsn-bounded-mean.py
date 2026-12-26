"""P7, Chapter 2, fig:dcsn-bounded-mean. The Bayes rules m tanh(m x) for a normal mean with the prior mass 1/2 at m and
at -m, and their risks for |theta| <= m. The program computes the risks by quadrature and checks the values of the table.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Z = np.linspace(-12, 12, 1537)
W = np.exp(-Z * Z / 2) / math.sqrt(2 * math.pi) * (Z[1] - Z[0])


def risk(m, t):
    return float(np.sum(W * (m * np.tanh(m * (t + Z)) - t) ** 2))


for m, end, mid in ((0.5, 0.1990, 0.0434), (1.0, 0.4496, 0.3943), (1.5, 0.4438, 1.2165)):
    assert abs(risk(m, m) - end) < 6e-5 and abs(risk(m, 0) - mid) < 6e-5
    worst = max(risk(m, t) for t in np.linspace(0, m, 151))
    assert abs(worst - max(end, mid)) < 1e-4

STYLE = {0.5: ("muted", "solid"), 1.0: ("ink", "dashed"), 1.5: ("accent", "solid")}

ALT = ("(a) Three increasing curves through 0 that level off at the heights 0.5, 1 and 1.5 on the right and at the "
       "opposite heights on the left, with a dotted diagonal line. (b) Three curves. The one for m = 0.5 is short and "
       "lowest at 0. The one for m = 1 is a little lower at 0 than at its ends. The one for m = 1.5 has a high top at "
       "0 above the height 1 and is lower at its ends.")


@figure("p7-dcsn-bounded-mean", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def bounded(a, b):
    a.axes(-3, 3, -1.6, 1.6, xlabel="x", ylabel="", xticks=[-2, 2], yticks=[-1, 1], over=0.1, zero="")
    a.segment((-1.6, -1.6), (1.6, 1.6), color="muted", width=0.8, dash="dotted")
    b.axes(-1.6, 1.6, 0, 1.3, xlabel="\\theta", ylabel="", xticks=[-1, 1], yticks=[0.5, 1], over=0.07)
    for m, (col, dash) in STYLE.items():
        a.curve([(float(x), m * math.tanh(m * float(x))) for x in np.linspace(-3, 3, 121)], color=col, dash=dash)
        b.curve([(float(t), risk(m, float(t))) for t in np.linspace(-m, m, 121)], color=col, dash=dash)
        if m < 1.2:
            for s in (-m, m):
                b.point((s, risk(m, s)), color=col)
    a.label((3, 0.46), "m = 0.5", pos="above left", color="muted", size="footnotesize")
    a.label((3, 0.98), "m = 1", pos="above left", size="footnotesize")
    a.label((2.4, 1.5), "m = 1.5", pos="above", color="accent", size="footnotesize")
    b.label((0.62, 1.0), "m = 1.5", pos="above right", color="accent", size="footnotesize")
    b.label((0.5, 0.42), "m = 1", pos="above", size="footnotesize")
    b.label((0.42, 0.13), "m = 0.5", pos="below right", color="muted", size="footnotesize")
    a.caption = "rules"
    b.caption = "risks"
