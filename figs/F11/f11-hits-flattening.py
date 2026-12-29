"""F11, Chapter 6, fig:hits-flattening. The flattening lemma: the total span over the span, and the fibers of P.

On the left are two rows. The lower row is the span B <- A -> C with the maps f and g. The upper row is the total
span, the three Sigma-types with the maps f~ and g~, and a dashed arrow goes down from each of them to the type of
its first components. On the right is the pushout of the lower row: the types B and C as two short segments and one
path glue(a) from f(a) to g(a). Over B and over C stand the fibers of P as shaded boxes. Over f(a) and g(a) the
fibers are columns of three points, and strands carry each point u over f(a) to the point e_a(u) over g(a). The
program takes e_a to be a cyclic permutation of three points, checks that the strands realize it, and checks that the
picture on the right is to the right of the two rows and that the shaded boxes stand over their segments.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

W, H = 5.3, 2.9
Y_UP, Y_LO = 2.15, 0.75
XT = [0.5, 1.85, 3.15]                     # the columns of the two rows
BSEG, CSEG, YBASE = (3.8, 4.15), (4.65, 5.0), 0.75
FA, GA = np.array([4.05, YBASE]), np.array([4.75, YBASE])
assert BSEG[0] <= FA[0] <= BSEG[1] and CSEG[0] <= GA[0] <= CSEG[1]
assert BSEG[0] - XT[2] > 0.6               # the picture stays clear of the rows
YF = [1.65, 1.95, 2.25]                    # the heights of the three points of a fiber
E = [1, 2, 0]                              # e_a sends the point k over f(a) to the point E[k] over g(a)
assert sorted(E) == [0, 1, 2] and all(E[k] != k for k in range(3))
S = np.linspace(0, 1, 61)
STRANDS = [np.stack([FA[0] + (GA[0] - FA[0]) * S, YF[k] + (YF[E[k]] - YF[k]) * S + 0.06 * np.sin(math.pi * S)],
                    axis=1) for k in range(3)]
for k in range(3):
    assert np.allclose(STRANDS[k][0], (FA[0], YF[k])) and np.allclose(STRANDS[k][-1], (GA[0], YF[E[k]]))
GLUE = np.stack([FA[0] + (GA[0] - FA[0]) * S, YBASE - 0.22 * np.sin(math.pi * S)], axis=1)
BOXB = (BSEG[0], YF[0] - 0.2, BSEG[1], YF[2] + 0.2)
BOXC = (CSEG[0], YF[0] - 0.2, CSEG[1], YF[2] + 0.2)
assert BOXB[2] < GA[0] - 0.3 and BOXC[0] > FA[0] + 0.3   # the strands cross the gap between the boxes
UP = [r"\Sigma(b : B)\, P_B(b)", r"\Sigma(a : A)\, P_B(f(a))", r"\Sigma(c : C)\, P_C(c)"]
LO = ["B", "A", "C"]
ALT = ("On the left, a lower row B, A, C with an arrow f from A to B and an arrow g from A to C, and an upper row of "
       "the three Sigma-types over them with arrows f tilde and g tilde, and dashed arrows down from each to the "
       "type below. On the right, two short segments B and C joined by a path glue of a from f of a to g of a. Over "
       "each segment stands a shaded box of fibers. Over f of a and over g of a stand three points each, and three "
       "strands named e_a go from the points over f of a to the points over g of a in a cyclic order.")


@figure("f11-hits-flattening", size=(W, H), alt=ALT)
def flattening(c):
    c.view(0, W, 0, H)
    for k in range(3):
        c.label((XT[k], Y_UP), UP[k], pos="center", size="footnotesize")
        c.label((XT[k], Y_LO), LO[k], pos="center", size="footnotesize")
        c.arrow((XT[k], Y_UP - 0.17), (XT[k], Y_LO + 0.17), color="muted", width=0.5, dash="dashed")
    for y, (fl, gl) in ((Y_UP, (r"\tilde f", r"\tilde g")), (Y_LO, ("f", "g"))):
        half = 0.4 if y == Y_UP else 0.12           # half the width of an outer label
        halfa = 0.47 if y == Y_UP else 0.12          # half the width of the middle label
        c.arrow((XT[1] - halfa - 0.05, y), (XT[0] + half + 0.05, y), color="ink", width=0.6)
        c.label(((XT[0] + XT[1]) / 2 + 0.06, y + 0.02), fl, pos="above", size="footnotesize")
        c.arrow((XT[1] + halfa + 0.05, y), (XT[2] - half - 0.05, y), color="ink", width=0.6)
        c.label(((XT[1] + XT[2]) / 2 + 0.06, y + 0.02), gl, pos="above", size="footnotesize")
    for box in (BOXB, BOXC):
        c.rounded_rect(*box, 0.06, color="muted", width=0.5, fill=tint("accent", 0.9))
    c.path([(BSEG[0], YBASE), (BSEG[1], YBASE)], color="ink", width=1.2)
    c.path([(CSEG[0], YBASE), (CSEG[1], YBASE)], color="ink", width=1.2)
    c.curve(GLUE, width=0.8)
    for p, top in ((FA, BOXB[1]), (GA, BOXC[1])):
        c.path([(p[0], YBASE + 0.08), (p[0], top - 0.05)], color="muted", width=0.4, dash="dashed")
    for k in range(3):
        c.curve(STRANDS[k], width=0.8)
        c.point((FA[0], YF[k]), color="ink", r=1.4)
        c.point((GA[0], YF[k]), color="ink", r=1.4)
    c.point(FA, color="ink")
    c.point(GA, color="ink")
    c.label(((FA[0] + GA[0]) / 2, YF[2] + 0.1), "e_a", pos="above", size="footnotesize")
    c.label(((FA[0] + GA[0]) / 2, YBASE - 0.22), r"\mathrm{glue}(a)", pos="below", size="footnotesize")
    c.label((BSEG[0] - 0.05, YBASE), "B", pos="left", size="footnotesize")
    c.label((CSEG[1] + 0.05, YBASE), "C", pos="right", size="footnotesize")
    c.label(((BOXB[0] + BOXB[2]) / 2, BOXB[3]), "P_B", pos="above", size="footnotesize")
    c.label(((BOXC[0] + BOXC[2]) / 2, BOXC[3]), "P_C", pos="above", size="footnotesize")
