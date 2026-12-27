"""P5, Chapter 11, fig:ratd-separation. A fair coin over the binary symmetric channel, without and with separation.

Without a code the share of errors is the noise q, and 1 - h(D) <= 1 - h(q) shows that no code does better. A separated
plan with a source code for D = 0.11 has its rate below the capacity exactly for q < 0.11. The program checks both.
"""

import numpy as np

from mhb.figlib import FULL, figure

FIX, END = 0.11, 0.25


def h(a):
    a = np.clip(np.asarray(a, float), 1e-300, 1)
    return -a * np.log2(a) - (1 - a) * np.log2(1 - a)


q = np.linspace(0, END, 251)
assert (np.diff(h(q)) > 0).all()                       # so the least D with 1 - h(D) <= 1 - h(q) is q
assert (((1 - h(FIX)) < (1 - h(q))) == (q < FIX - 1e-12)).all()

ALT = ("A graph with the noise q from 0 to 0.25 on the horizontal axis and the share of errors D on the vertical one. A "
       "straight line rises from the origin with D = q. A thick horizontal piece at the height 0.11 goes from q = 0 to "
       "the line at q = 0.11 and ends there. A dashed line goes down from this end to the horizontal axis.")


@figure("p5-ratd-separation", size=(0.9 * FULL, 2.4), aspect="auto", alt=ALT)
def separation(c):
    c.axes(0, END, 0, END, xlabel="q", ylabel="D", xticks=[0.05, 0.11, 0.2], yticks=[0.05, 0.11, 0.2], origin=(0, 0),
           over=0.03, zero="0")
    c.segment((FIX, 0), (FIX, FIX), color="muted", width=0.6, dash="dashed")
    c.segment((0, 0), (END, END), color="accent", width=1.2)
    c.segment((0, FIX), (FIX, FIX), color="ink", width=2.0)
    c.label((0.19, 0.19), "D = q", pos="below right", color="accent", gap=4)
