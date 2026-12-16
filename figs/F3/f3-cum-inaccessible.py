"""F3, Chapter 10, fig:cum-inaccessible. The universe cut off at an inaccessible cardinal kappa.

The part V_kappa below the level kappa is shaded; it is a model of ZFC. Three lower levels alpha < kappa are marked,
each with fewer than kappa members.
"""

from mhb.figlib import FULL, figure, tint

TOP = 5.0
K = 3.6
S = 0.6
LOW = [1.0, 1.9, 2.8]
assert all(y < K < TOP for y in LOW)

ALT = ("A letter V. The part below a level labelled kappa is shaded in colour and labelled V_kappa, a model of ZFC. "
       "Three dotted levels below kappa are labelled alpha, with the note that each such stage has fewer than kappa "
       "members. Above the level kappa the V goes on, unshaded, and is labelled V.")


@figure("f3-cum-inaccessible", size=(FULL * 0.6, 2.8), alt=ALT)
def inaccessible(c):
    c.polygon([(0, 0), (S * K, K), (-S * K, K)], fill=tint("accent", 0.8), color=None)
    c.segment((0, 0), (-S * TOP, TOP), color="ink", width=0.8)
    c.segment((0, 0), (S * TOP, TOP), color="ink", width=0.8)
    c.segment((-S * K, K), (S * K, K), color="accent", width=0.8)
    c.label((S * K, K), r"\kappa", pos="right", color="accent")
    for y in LOW:
        c.segment((-S * y, y), (S * y, y), color="ink", width=0.3, dash="dotted")
        c.label((S * y, y), r"\alpha", pos="right", size="scriptsize")
    c.label((0, 2.35), r"V_\kappa \models \mathrm{ZFC}", pos="center", size="footnotesize")
    c.label((-S * LOW[1], LOW[1]), r"|V_\alpha| < \kappa", pos="left", size="scriptsize")
    c.label((S * TOP, TOP), "V", pos="right")
