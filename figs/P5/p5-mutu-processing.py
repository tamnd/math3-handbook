"""P5, Chapter 2, fig:mutu-processing. The information that is left in the k-th noisy copy of a fair bit.

Each copy is wrong with the probability p = 0.1. The copy k differs from the first bit with the probability
p_k = (1 - 0.8^k)/2, and the information is 1 - h(p_k). The bound of the chapter is 0.64^k. The program checks the
values of the chapter, and that every bar is below the bound.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

STEPS = 10


def h(p):
    return 0.0 if p in (0.0, 1.0) else float(-p * np.log2(p) - (1 - p) * np.log2(1 - p))


wrong = [0.0]
for _ in range(STEPS):
    wrong.append(wrong[-1] * 0.9 + (1 - wrong[-1]) * 0.1)
assert np.allclose(wrong, [(1 - 0.8**k) / 2 for k in range(STEPS + 1)])
INFO = [1 - h(p) for p in wrong]
assert np.allclose(INFO, [1, 0.5310, 0.3199, 0.1984, 0.1247, 0.0789, 0.0502, 0.0320, 0.0204, 0.0130, 0.0083], atol=6e-5)
BOUND = [0.64**k for k in range(STEPS + 1)]
assert all(i <= b + 1e-12 for i, b in zip(INFO, BOUND))

ALT = ("Eleven bars for k from 0 to 10. Their heights fall from 1 over 0.531 and 0.320 to less than 0.01. A line of dots "
       "for the bound 0.64 to the power k starts at the same height 1 and stays a little above the bars.")


@figure("p5-mutu-processing", size=(FULL, 2.1), aspect="auto", alt=ALT)
def processing(c):
    for k, v in enumerate(INFO):
        c.polygon([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, v), (k - 0.3, v)], fill=tint("accent", 0.6), color="accent",
                  width=0.7)
    c.axes(-0.6, 10.6, 0, 1.08, xlabel="k", ylabel="", xticks=range(STEPS + 1), yticks=[0, 0.25, 0.5, 0.75, 1],
           origin=(-0.6, 0), over=0.1, zero="")
    c.curve(list(enumerate(BOUND)), color="ink", width=0.8, dash="dashed")
    for k, v in enumerate(BOUND):
        c.point((k, v), color="ink", r=1.3)
    c.label((1.5, 0.66), "\\text{bound } 0.64^k", pos="right", size="footnotesize")
    c.label((5.4, 0.36), "I(X_0; X_k)", pos="right", color="accent", size="footnotesize")
    c.segment((5.5, 0.32), (4.35, 0.12), color="accent", width=0.4)
