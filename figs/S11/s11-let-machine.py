"""S11, Chapter 1, fig:let-machine. The expression 3n + 2 as a machine with two steps.

The rule rides above the belts (n, 3n, 3n + 2) and the case n = 5 under them in the accent (5, 15, 17), so each
column reads as one substitution. The numbers are computed here and checked: 5 * 3 = 15, 15 + 2 = 17.
"""

from mhb.figlib import figure
from mhb.figlib.school import kid, machine

N = 5


@figure("s11-let-machine", size=(3.2, 1.25))
def let_machine(c):
    kid(c, "normalsize")
    mid, end = 3 * N, 3 * N + 2
    assert (mid, end) == (15, 17)
    machine(c, [r"\times 3", r"+\,2"], ["n", "3n", "3n + 2"], under=[str(N), str(mid), str(end)])
