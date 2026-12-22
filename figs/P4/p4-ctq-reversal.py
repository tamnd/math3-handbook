"""P4, Chapter 6, fig:ctq-reversal. A stationary M/M/1 path and its reversal.

The queue has the arrival rate 2 and the service rate 3. Its state at 0 is drawn from the stationary law
pi(k) = (1/3)(2/3)^k, and the path runs up to the time 10, all from numpy seed 5. The program checks that the departures
at s are upward jumps of the reversed path at 10 - s, and that the path has at least ten of them.
"""

import numpy as np

from _ctq import birth_death, corners
from mhb.figlib import FULL, figure

END = 10.0
rng = np.random.default_rng(5)
X0 = int(rng.geometric(1 / 3)) - 1
T, X = birth_death(rng, lambda k: 2.0, lambda k: 3.0 if k else 0.0, X0, END)
DEP = [t for t, a, b in zip(T[1:], X, X[1:]) if b < a]
RT = [0.0] + [END - t for t in reversed(T[1:])]
RX = X[::-1]
UP = [t for t, a, b in zip(RT[1:], RX, RX[1:]) if b > a]
assert np.allclose(sorted(END - t for t in DEP), UP) and len(UP) >= 10
TOP = max(X)

if __name__ == "__main__":
    print(f"start {X0}, end {X[-1]}, {len(DEP)} departures, largest {TOP}")

ALT = (f"Two step paths on the times 0 to 10, between 0 and {TOP}. The second is the mirror image of the first. Marks "
       f"on the axis show {len(DEP)} departures in (a), below the downward steps, and the same number of arrivals in "
       "(b), below the upward steps.")


@figure("p4-ctq-reversal", size=(FULL, 2.0), panels=2, share=True, aspect="auto", alt=ALT)
def reversal(a, b):
    for p, t, x, marks, name, cap in ((a, T, X, DEP, "X_t", "departures marked"),
                                      (b, RT, RX, UP, r"\hat X_t", "arrivals marked")):
        p.axes(0, END, 0, TOP, xlabel="t", ylabel=name, xticks=[5, 10], yticks=list(range(1, TOP + 1)), over=0.35,
               origin=(0, 0))
        p.curve(corners(t, x, END), color="series1", width=0.8)
        for m in marks:
            p.point((m, 0), color="series2", r=1.4)
        p.caption = cap
