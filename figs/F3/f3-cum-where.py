"""F3, Chapter 10, fig:cum-where. Where some sets of mathematics live.

A set of rank rho first appears in V_(rho + 1). The ranks of Section 10.4: n has rank n, omega has rank omega, Z has
rank omega + 1, Q omega + 4, R omega + 5 and P(R) omega + 6.
"""

from mhb.figlib import FULL, figure, tint

RANKS = [("\\omega", 0), ("\\mathbb{Z}", 1), ("\\mathbb{Q}", 4), ("\\mathbb{R}", 5), ("\\mathcal{P}(\\mathbb{R})", 6)]
H = 0.42          # height of one level omega + k
BASE = 1.2        # height of the level omega
TOPK = 9
assert [k for _, k in RANKS] == sorted(k for _, k in RANKS) and max(k for _, k in RANKS) + 1 < TOPK

ALT = ("A letter V with levels marked up its right side. The natural numbers sit in the bottom part, V_omega, shaded "
       "lightly. Above it, at the levels omega + 1, omega + 2, omega + 5, omega + 6 and omega + 7, the sets omega, Z, "
       "Q, R and P(R) are written where they first appear. A dashed level near the top is labelled omega + omega.")


@figure("f3-cum-where", size=(FULL * 0.7, 3.0), alt=ALT)
def where(c):
    s = 0.55
    top = BASE + H * (TOPK + 1)
    c.polygon([(0, 0), (s * BASE, BASE), (-s * BASE, BASE)], fill=tint("accent", 0.85), color=None)
    c.segment((0, 0), (-s * top, top), color="ink", width=0.7)
    c.segment((0, 0), (s * top, top), color="ink", width=0.7)
    c.label((0, BASE * 0.55), r"0, 1, 2, \dots", pos="center", size="scriptsize")
    c.segment((-s * BASE, BASE), (s * BASE, BASE), color="ink", width=0.4)
    c.label((s * BASE, BASE), r"\omega", pos="right", size="scriptsize")
    for name, k in RANKS:
        y = BASE + H * (k + 1)
        c.segment((-s * y, y), (s * y, y), color="muted", width=0.3, dash="dotted")
        c.label((s * y, y), rf"\omega + {k + 1}", pos="right", size="scriptsize", color="muted")
        c.point((0, y), r=1.6, color="accent")
        c.label((0, y), name, pos="left", size="footnotesize", color="accent")
    y = BASE + H * TOPK
    c.segment((-s * y, y), (s * y, y), color="ink", width=0.5, dash="dashed")
    c.label((s * y, y), r"\omega + \omega", pos="right", size="scriptsize")
