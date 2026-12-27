"""F13, Chapter 6, fig:indp-hydra-step. A cut at stage 2: one head of a branch with two heads goes, and two copies grow.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

STAGE = 2
BEFORE = ((T.nat(2),), T.ONE)
AFTER = ((T.ONE,) * (STAGE + 1), T.ONE)
assert T.tex(BEFORE) == r"\omega^{\omega^{2}} + \omega" and T.tex(AFTER) == r"\omega^{\omega \cdot 3} + \omega"
assert AFTER < BEFORE

HI = 1.9
ALT = ("Two trees with the root at the bottom, and an arrow with the words cut at stage 2 from the left one to the right one. In the left tree the "
       "root has two branches. The first one goes through the node q to the node p, and p has two heads. The right one of them "
       "has a cross. The second branch is a neck with one head. In the right tree q has three children, and each of them has one "
       "head. The first of them is p, and the two others are marked as new. The second branch is the same neck with one head.")


@figure("f13-indp-hydra-step", size=(FULL, HI), alt=ALT)
def hydra_step(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    dx, dy, y0 = 0.95, 1.0, 0.75
    P = T.draw(c, BEFORE, 1.5, y0, dx, dy)
    Q = T.draw(c, AFTER, 8.0, y0, dx, dy)
    x, y = P[(0, 0, 1)]
    for s in (-1, 1):
        c.segment((x - 0.17, y - 0.17 * s), (x + 0.17, y + 0.17 * s), color="accent", width=1.4)
    c.text((x + 0.2, y + 0.05), "cut", pos="right", size="footnotesize", color="accent", gap=1)
    for R in (P, Q):
        c.label((R[(0,)][0] - 0.12, R[(0,)][1]), "q", pos="left", size="small", gap=1)
        c.label((R[(0, 0)][0] - 0.12, R[(0, 0)][1]), "p", pos="left", size="small", gap=1)
        c.text((R[()][0], y0 - 0.45), "root", size="footnotesize", color="muted")
    for i in (1, 2):
        a, b = Q[(0, i)], Q[(0, i, 0)]
        c.segment(Q[(0,)], a, color="accent", width=1.3)
        c.segment(a, b, color="accent", width=1.3)
        c.point(a, color="accent")
        c.point(b, color="accent")
    c.text(((Q[(0, 1, 0)][0] + Q[(0, 2, 0)][0]) / 2, Q[(0, 1, 0)][1] + 0.35), "two new copies", size="footnotesize", color="accent")
    c.arrow((5.2, 2.2), (7.2, 2.2), width=0.9)
    c.text((6.2, 2.5), "cut at stage 2", size="footnotesize")
