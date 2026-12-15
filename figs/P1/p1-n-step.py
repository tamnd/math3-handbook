"""P1, Chapter 12, fig:n-step. The law of the weather chain after n steps from a sunny day, for n = 1, 2, 5, 20.

The bars are the row of sunny in P^n, computed by the sums of thm:chapman-kolmogorov one step at a time: the law
after n + 1 steps is the law after n steps times P. The dashes are the stationary law (21, 13, 12)/46. The program
checks the rows the text quotes: (0.7, 0.2, 0.1), (0.57, 0.25, 0.18) and (0.46848, 0.2794, 0.25212) after 1, 2 and 5
steps, and that after 20 steps the largest gap to the stationary law is below 1e-6.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

P = np.array([[0.7, 0.2, 0.1], [0.3, 0.4, 0.3], [0.2, 0.3, 0.5]])
PI = np.array([21, 13, 12]) / 46
STEPS = [1, 2, 5, 20]
LAW = {}
mu = np.array([1.0, 0.0, 0.0])
for n in range(1, 21):
    mu = mu @ P
    LAW[n] = mu.copy()
assert np.allclose(LAW[1], [0.7, 0.2, 0.1]) and np.allclose(LAW[2], [0.57, 0.25, 0.18])
assert np.allclose(LAW[5], [0.46848, 0.2794, 0.25212])
assert np.abs(LAW[20] - PI).max() < 1e-6
ALT = ("Four small bar charts, for 1, 2, 5 and 20 steps. Each has three bars, for sunny, cloudy and rainy. At 1 step "
       "the sunny bar is high and the others low; the bars move toward three dashes and at 20 steps they meet them.")


@figure("p1-n-step", size=(FULL, 1.9), panels=4, share=True, aspect="auto", alt=ALT)
def n_step(*cs):
    for c, n in zip(cs, STEPS, strict=True):
        c.axes(-0.6, 2.6, 0, 0.8, xlabel="", ylabel="", xticks=[], yticks=[0.25, 0.5, 0.75] if n == 1 else [],
               origin=(-0.6, 0), zero="", over=0.0)
        for j, p in enumerate(LAW[n]):
            c.region([(j - 0.32, 0), (j - 0.32, p), (j + 0.32, p), (j + 0.32, 0)], color="accent", k=0.45)
            c.segment((j - 0.42, PI[j]), (j + 0.42, PI[j]), color="ink", width=style.VECTOR, dash="dashed")
            c.text((j, -0.02), "SCR"[j], pos="below", size="footnotesize")
        c.caption = rf"$n = {n}$"
