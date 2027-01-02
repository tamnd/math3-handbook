"""G11, Chapter 3, fig:thsm-thom-class. The disc bundle of an oriented line bundle over an interval.

The base B = [0, 4] is the zero section, drawn as the middle line. The disc bundle D(E) is the band B x [-1, 1], and S(E) is its
upper and its lower edge. The orientation says that the upper end of each fibre is the positive end. On each fibre D(E_b) the
restriction of the Thom class is the class of H^1(D(E_b), S(E_b)) that is 1 on a path from the lower end to the upper end; the
arrows are such paths. The program checks that the arrows start on the lower edge and end on the upper edge.
"""

from mhb.figlib import FULL, figure

L = 4.0
FIBRES = [0.6, 1.5, 2.5, 3.4]
B0 = 2.5                                                      # the fibre that gets the labels
for x in FIBRES:
    assert 0 < x < L
assert B0 in FIBRES

ALT = ("A long horizontal band, the disc bundle D(E). Its upper and lower edges are drawn thick: together they are the sphere "
       "bundle S(E). A dashed horizontal line through the middle of the band is the base B, the zero section. Four vertical "
       "fibres cross the band, each drawn as an arrow from the lower edge to the upper edge. One of them, over the point b, "
       "is marked D(E_b).")


@figure("g11-thsm-thom-class", size=(FULL, 1.9), alt=ALT)
def thom_class(a):
    a.region([(0, -1), (L, -1), (L, 1), (0, 1)], color="accent", k=0.88)
    a.segment((0, 1), (L, 1), color="accent", width=1.6)
    a.segment((0, -1), (L, -1), color="accent", width=1.6)
    a.segment((0, 0), (L, 0), color="ink", width=0.8, dash="dashed")
    a.segment((0, -1), (0, 1), color="muted", width=0.5)
    a.segment((L, -1), (L, 1), color="muted", width=0.5)
    for x in FIBRES:
        a.arrow((x, -1), (x, 1), color="ink", width=0.8)
        a.point((x, 0), color="ink", r=1.3)
    a.label((B0, 0), "b", pos="below right", gap=3)
    a.label((B0, 0.5), "D(E_b)", pos="right", gap=3)
    a.label((L, 1), "S(E)", pos="right", color="accent", gap=4)
    a.label((L, -1), "S(E)", pos="right", color="accent", gap=4)
    a.label((L, 0), "B", pos="right", gap=4)
    a.label((0, 0.5), "D(E)", pos="left", color="accent", gap=4)
