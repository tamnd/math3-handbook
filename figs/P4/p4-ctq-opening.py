"""P4, Chapter 6, fig:ctq-opening. One simulated day of the help desk.

The number of callers is a birth and death chain with the birth rate 40 and the death rates 20 min(k, 3) per hour. The
program runs it for ten hours from 0 callers, from numpy seed 6. It checks that the path is above 3 for some time and
returns to 0 more than once.
"""

import numpy as np

from _ctq import birth_death, corners
from mhb.figlib import FULL, figure

END, AGENTS = 10.0, 3
T, X = birth_death(np.random.default_rng(6), lambda k: 40.0, lambda k: 20.0 * min(k, AGENTS), 0, END)
CALLS = sum(b > a for a, b in zip(X, X[1:]))
WAIT = sum(b > a >= AGENTS for a, b in zip(X, X[1:]))
TOP = max(X)
assert TOP > AGENTS and sum(x == 0 for x in X) > 2 and 0 < WAIT < CALLS

if __name__ == "__main__":
    print(f"{CALLS} calls, {WAIT} wait, largest number {TOP}")

ALT = (f"A step path over ten hours that starts at 0 and moves up and down by 1 between 0 and {TOP}. A dashed line at "
       "3 marks the number of agents. The path is above this line in several clusters, and between them it falls to 0.")


@figure("p4-ctq-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, END, 0, TOP, xlabel=r"t\ (\mathrm{h})", ylabel="X_t", xticks=[2, 4, 6, 8, 10],
           yticks=[3] + [y for y in range(6, TOP + 1, 3)], over=0.3, origin=(0, 0))
    c.curve(corners(T, X, END), color="series1", width=0.5)
    c.path([(0, 3), (END, 3)], color="ink", width=0.6, dash="dashed")
