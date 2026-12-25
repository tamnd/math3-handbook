"""N13, Chapter 8, fig:hhs-chart. The scale of the spaces with 1/p on the axis, and the numbers of moments of the atoms for n = 1.

An atom of H^p on the line needs the moments of the orders 0, ..., floor(1/p - 1). The program counts them for 1/p in [1, 4).
"""

import math

from mhb.figlib import FULL, figure


def moments(s):
    return sum(1 for g in range(20) if g <= s - 1)


for k in (1, 2, 3):
    assert all(moments(k + t) == k for t in (0, 0.25, 0.5, 0.99))

ALT = ("An axis for 1/p from 0 to 4. A dot at 0 has the label BMO, the segment from 0 to 1 the label L^p, a dot at 1 "
       "the label H^1, and the rest the label H^p. Below the segments from 1 to 2, 2 to 3 and 3 to 4 stand brackets "
       "with the words 1 moment, 2 moments and 3 moments.")


@figure("n13-hhs-chart", size=(FULL * 0.95, 1.1), aspect="auto", alt=ALT)
def chart(c):
    c.view(-0.35, 4.45, -1.15, 0.6)
    c.arrow((0, 0), (4.3, 0), color="ink", width=0.7)
    c.label((4.3, 0), r"\tfrac1p", pos="above", size="scriptsize", gap=4)
    c.segment((0, 0), (1, 0), color="accent", width=2.0)
    for k in range(5):
        c.tick((k, 0), color="ink")
        c.label((k, -0.08), str(k), pos="below", size="scriptsize", gap=4)
    c.point((0, 0), color="accent", r=2.6)
    c.point((1, 0), color="accent", r=2.6)
    c.label((0, 0), r"\mathrm{BMO}", pos="above", size="footnotesize", gap=5)
    c.label((0.5, 0), "L^p", pos="above", size="footnotesize", gap=5)
    c.label((1, 0), "H^1", pos="above", size="footnotesize", gap=5)
    c.label((2.5, 0), "H^p", pos="above", size="footnotesize", gap=5)
    for k in (1, 2, 3):
        c.path([(k + 0.03, -0.62), (k + 0.03, -0.72), (k + 0.97, -0.72), (k + 0.97, -0.62)], color="muted", width=0.7)
        c.text((k + 0.5, -1.0), "1 moment" if k == 1 else f"{moments(k + 0.5)} moments", pos="center", size="scriptsize")
