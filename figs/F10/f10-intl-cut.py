"""F10, Chapter 6, fig:intl-cut. The located condition of a cut in sheaves on an interval.

f(t) = 1 + 0.8 sin(1.6 t) on [0, 4], the level q = 0.7 and the level r = 1.3. The lower part of the cut at q is the
open set l_q = {f > q}, and the upper part at r is u_r = {f < r}. The program samples f and checks that l_q and u_r
cover the interval (located, as q < r), that l_q misses {f < q}, and that neither set is the whole interval.
"""

import numpy as np

from mhb.figlib import FULL, figure

Q, R = 0.7, 1.3
T = np.linspace(0, 4, 801)
FV = 1 + 0.8 * np.sin(1.6 * T)
LQ, UR = FV > Q, FV < R
assert Q < R and np.all(LQ | UR)
assert not np.any(LQ & (FV < Q))
assert not np.all(LQ) and not np.all(UR)


def runs(mask):
    """The maximal runs of True in mask, as pairs of t values."""
    out, start = [], None
    for i, m in enumerate(mask):
        if m and start is None:
            start = i
        if not m and start is not None:
            out.append((T[start], T[i - 1]))
            start = None
    if start is not None:
        out.append((T[start], T[-1]))
    return out


ALT = ("Axes with the graph of a wave f over an interval and dashed horizontal lines at the levels q and r. Below "
       "the axes there are two copies of the interval. On the upper copy, labeled u r, the parts where f is below r "
       "are thick. On the lower copy, labeled l q, the parts where f is above q are thick. At each point at least "
       "one of the two copies is thick.")


@figure("f10-intl-cut", size=(FULL * 0.9, 2.5), alt=ALT)
def cut(c):
    c.view(-0.7, 4.9, -1.5, 2.3)
    c.axes(0.0, 4.0, 0.0, 1.9, xlabel="t", ylabel="", xticks=(), yticks=(Q, R), yticklabels=("q", "r"))
    c.curve(np.column_stack([T, FV]))
    c.label((4.0, FV[-1]), "f", pos="right", color="accent")
    for y in (Q, R):
        c.segment((0.0, y), (4.0, y), color="muted", dash="dashed", width=0.5)
    for y, mask, name, col in ((-0.55, UR, "u_r", "ink"), (-1.1, LQ, "\\ell_q", "accent")):
        c.segment((0.0, y), (4.0, y), color="muted", width=0.6)
        for t0, t1 in runs(mask):
            c.segment((t0, y), (t1, y), color=col, width=2.2)
        c.label((4.0, y), name, pos="right")
