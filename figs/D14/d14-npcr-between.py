"""D14, Chapter 2, fig:npcr-between. The class NP under the assumption that NP and coNP are different.

The program checks the example of the text, 10403 = 101 * 103, and it checks that each dot lies in the regions that
the text gives for it.
"""

import math

from mhb.figlib import FULL, figure

assert 101 * 103 == 10403 and all(10403 % d for d in range(2, 101))

RX, RY = 3.1, 1.75                      # the half axes of NP and coNP
NP, CONP = (-1.45, 0.0), (1.45, 0.0)
P = ((0.0, -0.72), 0.95, 0.5)           # center and half axes
FACTOR, GI = (0.0, 0.72), (-1.82, -1.0)
XC = 2.72                               # the NP-complete problems are the part of NP to the left of x = -XC


def in_ellipse(p, c, rx, ry):
    return ((p[0] - c[0]) / rx) ** 2 + ((p[1] - c[1]) / ry) ** 2 < 1


assert in_ellipse(FACTOR, NP, RX, RY) and in_ellipse(FACTOR, CONP, RX, RY) and not in_ellipse(FACTOR, *P)
assert in_ellipse(GI, NP, RX, RY) and not in_ellipse(GI, CONP, RX, RY) and GI[0] > -XC

ALT = ("Two large ellipses that overlap. The left one is NP and the right one is coNP. A small ellipse P lies in the "
       "lower half of the common part, and a dot for factoring lies above it, in the common part but outside P. The "
       "left end of NP is shaded and has the label NP-complete, and the right end of coNP is shaded and has the label "
       "coNP-complete. A dot for graph isomorphism lies in NP, outside coNP and outside the shaded part.")


def ellipse(c, rx, ry, n=121, keep=lambda x: True):
    pts = [(c[0] + rx * math.cos(2 * math.pi * k / (n - 1)), c[1] + ry * math.sin(2 * math.pi * k / (n - 1)))
           for k in range(n)]
    return [p for p in pts if keep(p[0])]


@figure("d14-npcr-between", size=(FULL, 2.5), alt=ALT)
def between(c):
    c.region(ellipse(NP, RX, RY, keep=lambda x: x < -XC), color="accent")
    c.region(ellipse(CONP, RX, RY, keep=lambda x: x > XC), color="muted")
    c.path(ellipse(NP, RX, RY), color="accent", width=1.1)
    c.path(ellipse(CONP, RX, RY), color="ink", width=1.1, dash="dashed")
    c.path(ellipse(*P), color="ink", width=0.8, fill="white")
    c.label(P[0], r"\mathrm{P}", pos="center")
    c.label((-2.2, 1.9), r"\mathrm{NP}", pos="center", color="accent")
    c.label((2.2, 1.9), r"\mathrm{coNP}", pos="center")
    c.text((-3.6, 0.0), "NP-complete", size="footnotesize")
    c.text((3.6, 0.0), "coNP-complete", size="footnotesize")
    c.point(FACTOR)
    c.text(FACTOR, "factoring", pos="above", size="footnotesize")
    c.point(GI)
    c.text(GI, "graph isomorphism", pos="below", size="footnotesize")
