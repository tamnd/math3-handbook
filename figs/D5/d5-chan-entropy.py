"""D5, Chapter 1, fig:chan-entropy. The entropy functions h_2, h_3 and h_4 on [0, 1].

h_q(x) = x log_q(q - 1) - x log_q x - (1 - x) log_q(1 - x), as in def:chan-entropy, sampled at 401 points. The
program checks prop:chan-entropy-increasing on the samples (h_q rises up to 1 - 1/q), the peak value 1 at
x = 1 - 1/q, and the end values h_q(1) = log_q(q - 1), which are 0, 0.63 and 0.79.
"""

from math import log

from mhb.figlib import FULL, figure

QS = (2, 3, 4)


def h(q, x):
    def t(u):
        return 0.0 if u == 0 else -u * log(u) / log(q)
    return x * log(q - 1) / log(q) + t(x) + t(1 - x)


XS = [k / 400 for k in range(401)]
for q in QS:
    peak = 1 - 1 / q
    up = [h(q, x) for x in XS if x <= peak]
    assert all(a < b for a, b in zip(up, up[1:]))
    assert abs(h(q, peak) - 1) < 1e-12
assert [round(h(q, 1), 2) for q in QS] == [0, 0.63, 0.79]

ALT = ("Three curves on 0 <= x <= 1 with the vertical axis from 0 to 1. Each starts at 0, rises to the value 1 and "
       "falls again. The curve h_2 peaks at x = 1/2 and returns to 0 at x = 1. The curve h_3 peaks at x = 2/3 and "
       "ends at 0.63, and h_4 peaks at x = 3/4 and ends at 0.79. Dots mark the three peaks.")


@figure("d5-chan-entropy", size=(FULL, 2.3), aspect="auto", alt=ALT)
def entropy(c):
    c.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[0, 0.25, 0.5, 2 / 3, 0.75, 1],
           xticklabels=["0", "", "1/2", "2/3", "3/4", "1"], yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"],
           over=0.06, grid=True)
    for k, q in enumerate(QS):
        col = f"series{k + 1}"
        c.curve([(x, h(q, x)) for x in XS], color=col)
        c.point((1 - 1 / q, 1), color=col)
        c.label((1, h(q, 1)), f"h_{q}", pos="above right" if q == 2 else "right", size="footnotesize", color=col)
