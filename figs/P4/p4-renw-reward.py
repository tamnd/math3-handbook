"""P4, Chapter 7, fig:renw-reward. A server that works and rests, and its fraction of time at work.

The work times are exponential with mean 2 and the rest times are exponential with mean 1, from numpy seed 12. Panel
(b) uses the same path up to the time 300, and the program checks that the fraction there is within 0.05 of 2/3.
"""

import numpy as np

from mhb.figlib import FULL, figure

T, SHOW = 300, 15
rng = np.random.default_rng(12)
START, WORK = [0.0], []
while START[-1] <= T:
    w, r = rng.exponential(2.0), rng.exponential(1.0)
    WORK.append(w)
    START.append(START[-1] + w + r)


def fraction(t):
    return sum(min(w, max(0.0, t - s)) for s, w in zip(START, WORK)) / t


assert abs(fraction(T) - 2 / 3) < 0.05
CYCLES = [(s, w) for s, w in zip(START, WORK) if s < SHOW]

ALT = ("Panel a shows a path that jumps between the heights 1 and 0, with the areas under the height 1 shaded and a "
       "dot at the start of each work period. Panel b shows the fraction of time at work, which starts at 1, moves up "
       "and down, and settles near the dashed level two thirds.")


@figure("p4-renw-reward", size=(FULL, 1.8), panels=2, share=False, aspect="auto", alt=ALT)
def reward(a, b):
    a.axes(0, SHOW, 0, 1.4, xlabel="t", ylabel="", xticks=[5, 10, 15], yticks=[1], over=0.1)
    for n, (s, w) in enumerate(CYCLES):
        e, f = min(s + w, SHOW), min(START[n + 1], SHOW)
        a.region([(s, 0), (e, 0), (e, 1), (s, 1)], color="series1", k=0.8)
        a.path([(s, 1), (e, 1)], color="series1", width=1.1)
        if e < SHOW:
            a.path([(e, 0), (f, 0)], color="series1", width=1.1)
            a.path([(e, 0), (e, 1)], color="muted", width=0.4, dash="dotted")
        a.path([(s, 0), (s, 1)], color="muted", width=0.4, dash="dotted")
        a.point((s, 0), color="ink", r=1.4)
        if n < 4 and w > 0.9:
            a.label(((s + e) / 2, 0.5), f"Y_{n + 1}", pos="center", size="footnotesize")
    a.caption = "work and rest"
    b.axes(0, T, 0, 1, xlabel="t", ylabel="", xticks=[100, 200, 300], yticks=[2 / 3, 1],
           yticklabels=[r"\frac23", "1"], over=0.05)
    b.path([(0, 2 / 3), (T, 2 / 3)], color="muted", width=0.7, dash="dashed")
    b.curve([(t, fraction(t)) for t in np.linspace(0.5, T, 400).tolist()], color="series1", width=0.9)
    b.caption = "the fraction of time at work"
