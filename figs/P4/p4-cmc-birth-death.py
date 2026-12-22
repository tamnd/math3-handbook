"""P4, Chapter 2, fig:cmc-birth-death. A birth and death chain on N with its probabilities.

The program draws the states 0 to 4 as nodes, then dots for the rest of N. Each arrow to the right from k carries
p_k, each arrow to the left into k - 1 carries q_k, up to q_5 from the dots into 4, and each loop carries r_k = 1 - p_k - q_k, with r_0 = 1 - p_0.
It checks that the nodes are evenly spaced and that the five states get one loop each.
"""

from _cmc import bend, loop, node
from mhb.figlib import FULL, figure

STATES = 5
XS = [1.25 * k for k in range(STATES)]
assert all(abs((b - a) - 1.25) < 1e-12 for a, b in zip(XS, XS[1:]))

ALT = ("Five circles in a row labelled 0 to 4, then three dots. Between neighbours, an upper arrow to the right "
       "is labelled p_k and a lower arrow to the left is labelled q_k. The arrows p_4 and q_5 join 4 to the dots. "
       "Each circle has a loop above it labelled r_k, the probability to stay.")


@figure("p4-cmc-birth-death", size=(FULL, 1.25), aspect="equal", alt=ALT)
def birth_death(c):
    c.view(-0.6, XS[-1] + 1.6, -0.5, 0.72)
    loops = 0
    for k, x in enumerate(XS):
        node(c, (x, 0), rf"{k}", r=0.22)
        loop(c, (x, 0), 90, r=0.22, label=rf"r_{k}", lr=0.5)
        loops += 1
        if k + 1 < STATES:
            bend(c, (x, 0), (XS[k + 1], 0), r=0.22, k=0.22, label=rf"p_{k}", side=1, lgap=0.15)
            bend(c, (XS[k + 1], 0), (x, 0), r=0.22, k=0.22, label=rf"q_{k + 1}", side=1, lgap=0.15)
    assert loops == STATES
    end = XS[-1]
    bend(c, (end, 0), (end + 1.25, 0), r=0.22, k=0.22, label=rf"p_{STATES - 1}", side=1, lgap=0.15)
    bend(c, (end + 1.25, 0), (end, 0), r=0.22, k=0.22, label=rf"q_{STATES}", side=1, lgap=0.15)
    c.label((end + 1.4, 0), r"\cdots", pos="center")
