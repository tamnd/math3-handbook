"""N16, Chapter 11, fig:fmr-density. The set of the blocks [m^3, m^3 + m] up to N = 400, and its two densities.

The program asserts the bound 2 N^(2/3) of the example for the number of elements up to N, and that the block with
the number m has m + 1 elements, so that intervals of each length are full.
"""

from mhb.figlib import FULL, figure

M = 400
BLOCKS = [(m ** 3, m ** 3 + m) for m in range(1, 8)]
assert BLOCKS[-1][1] <= M < 8 ** 3
E = {x for a, b in BLOCKS for x in range(a, b + 1)}
assert len(E) == sum(m + 1 for m in range(1, 8))
SHARE, count = [], 0
for n in range(1, M + 1):
    count += n in E
    SHARE.append((n, count / n))
    assert count <= 2 * n ** (2 / 3) + 1e-9
assert abs(SHARE[-1][1] - 35 / 400) < 1e-12
ALT = ("Top, a line from 1 to 400 with seven short blocks that grow slowly and move far apart. Bottom, a curve that "
       "starts at 1, jumps up a little at each block, and falls to 0.09, and a dashed line at the height 1.")


@figure("n16-fmr-density", size=(FULL * 0.95, 2.4), aspect="auto", alt=ALT)
def density(s):
    s.axes(0, 410, 0, 1.12, xlabel="N", ylabel="", xticks=[100, 200, 300, 400],
           xticklabels=["100", "200", "300", "400"], yticks=[0.5, 1], yticklabels=[r"\tfrac12", "1"], over=0.0)
    s.segment((0, 1), (400, 1), color="ink", width=1.0, dash="dashed")
    s.polyline(SHARE, color="accent", width=1.1)
    s.label((250, 1), r"\text{best interval of length } N", pos="below", size="footnotesize", gap=4)
    s.label((250, 0.13), r"\text{the interval from } 1 \text{ to } N", pos="above", size="footnotesize", gap=4)
    y = 1.4
    s.segment((0, y), (400, y), color="muted", width=0.5)
    for m, (a, b) in enumerate(BLOCKS, 1):
        s.polygon([(a - 0.5, y - 0.06), (b + 0.5, y - 0.06), (b + 0.5, y + 0.06), (a - 0.5, y + 0.06)], fill="accent",
                  color="accent", width=0.3)
        if m >= 3:
            s.label(((a + b) / 2, y + 0.06), str(a), pos="above", size="scriptsize", gap=3)
