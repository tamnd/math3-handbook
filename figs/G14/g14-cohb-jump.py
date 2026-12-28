"""G14, Chapter 8, fig:cohb-jump. The numbers h^0 and h^1 of the extensions of O by O(-2) with the class c.

The complex of the fibre is k -> k with the entry c, so both numbers are 1 minus the rank of the matrix (c).
"""

from mhb.figlib import FULL, figure

H = {c: 1 - (1 if c else 0) for c in (-2, -1, 0, 1, 2)}
assert [H[c] for c in sorted(H)] == [0, 0, 1, 0, 0]

ALT = ("Two graphs side by side over the line of the parameters c, one for h^0 and one for h^1. Each graph is a "
       "horizontal line at height 0 with a gap at c = 0. At c = 0 there is a dot at height 1.")
GAP = 6.2


@figure("g14-cohb-jump", size=(FULL, 1.8), alt=ALT)
def jump(c):
    for k in (0, 1):
        x0, color = k * GAP, f"series{k + 1}"
        c.segment((x0 - 2.3, 1.2), (x0 + 2.3, 1.2), color="light", width=0.6)
        c.segment((x0 - 2.3, 0), (x0 + 2.3, 0), color=color, width=1.6)
        c.segment((x0, 0), (x0, 1.2), color="muted", width=0.7, dash="dashed")
        c.point((x0, 0), color=color, hollow=True, r=3.0)
        c.point((x0, 1.2), color=color, r=3.0)
        c.label((x0 - 2.45, 0), "0", pos="left", size="footnotesize", color="muted")
        c.label((x0 - 2.45, 1.2), "1", pos="left", size="footnotesize", color="muted")
        c.label((x0, -0.2), "c = 0", pos="below", size="footnotesize")
        c.label((x0 + 0.2, 1.5), rf"h^{k}(\mathcal{{E}}_c)", pos="right", size="small", color=color)
