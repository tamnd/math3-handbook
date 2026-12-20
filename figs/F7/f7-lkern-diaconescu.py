"""F7, Chapter 12, fig:lkern-diaconescu. The two predicates of Diaconescu's proof in the two cases.

U x := (x = True) ∨ p and V x := (x = False) ∨ p, as in eq:lkern-diaconescu-uv. The program evaluates U and V on
the two marked propositions True and False for each truth value of p, and draws each predicate as the region of
the propositions where it holds: around True alone and False alone when p is false, the whole box when p is true.
It checks that when p is false the elements u and v that choice may pick are forced to True and False, which
differ, and that when p is true the two predicates agree everywhere, so the two choices are one element.
"""

import math

from mhb.figlib import FULL, figure

PROPS = ["True", "False"]


def U(x, p):
    return x == "True" or p


def V(x, p):
    return x == "False" or p


CASES = {}
for p in (False, True):
    us = [x for x in PROPS if U(x, p)]
    vs = [x for x in PROPS if V(x, p)]
    CASES[p] = (us, vs)
assert CASES[False] == (["True"], ["False"])          # u = True, v = False: they differ
assert CASES[True][0] == CASES[True][1] == PROPS       # U and V hold everywhere: U = V, so u = v

H = 1.8
W = 2.5
DOT = {"True": (0.75, 0.85), "False": (1.75, 0.85)}
ALT = ("Two panels, each a box of propositions with the points True and False. On the left, p is false: the region U "
       "is a small disc round True and the region V a small disc round False, so choice gives u = True and v = False, "
       "which differ. On the right, p is true: U and V both cover the whole box, so they are the same predicate and "
       "the two choices give one element, u = v.")


def disc(c, p, r, color):
    pts = [(p[0] + r * math.cos(2 * math.pi * k / 48), p[1] + r * math.sin(2 * math.pi * k / 48)) for k in range(48)]
    c.region(pts, color=color, k=0.82, edge=color, width=0.5)


@figure("f7-lkern-diaconescu", size=(FULL, H), alt=ALT)
def diaconescu(c):
    c.view(0, FULL, 0, H)
    for i, p in enumerate((False, True)):
        x0 = i * (W + 0.3)
        c.text((x0 + W / 2, H - 0.1), r"$p$ is false" if not p else r"$p$ is true", size="scriptsize", color="ink")
        c.rounded_rect(x0 + 0.05, 0.3, x0 + W - 0.05, H - 0.25, 0.08, color="muted", width=0.5)
        c.label((x0 + 0.17, H - 0.38), r"\mathrm{Prop}", pos="right", size="scriptsize", color="muted")
        us, vs = CASES[p]
        if not p:
            disc(c, (x0 + DOT["True"][0], DOT["True"][1]), 0.28, "series1")
            disc(c, (x0 + DOT["False"][0], DOT["False"][1]), 0.28, "series2")
            c.label((x0 + DOT["True"][0] - 0.33, DOT["True"][1] + 0.22), "U", pos="center", size="scriptsize",
                    color="series1")
            c.label((x0 + DOT["False"][0] + 0.33, DOT["False"][1] + 0.22), "V", pos="center", size="scriptsize",
                    color="series2")
            c.text((x0 + W / 2, 0.15), r"$u = \mathrm{True} \neq \mathrm{False} = v$", size="scriptsize",
                   color="ink")
        else:
            c.region([(x0 + 0.12, 0.37), (x0 + W - 0.12, 0.37), (x0 + W - 0.12, H - 0.5), (x0 + 0.12, H - 0.5)],
                     color="series1", k=0.86, edge="series1", width=0.5)
            c.rounded_rect(x0 + 0.17, 0.42, x0 + W - 0.17, H - 0.55, 0.05, color="series2", width=0.5,
                           dash="dashed")
            c.label((x0 + W / 2, 1.1), r"U = V", pos="center", size="scriptsize", color="series1")
            c.text((x0 + W / 2, 0.15), r"$u = v$", size="scriptsize", color="ink")
        for x in PROPS:
            q = (x0 + DOT[x][0], DOT[x][1])
            c.point(q, color="ink")
            c.label(q, r"\mathrm{" + x + "}", pos="below", size="scriptsize", color="ink")
        assert (len(us), len(vs)) == ((1, 1) if not p else (2, 2))
