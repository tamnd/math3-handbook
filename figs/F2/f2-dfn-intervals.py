"""F2, Chapter 9, fig:dfn-intervals. The parameters c1 < c2 < c3 cut Q into three points and four intervals; the set
defined by ((x < c1 or x = c2) or c3 < x) is drawn thick.

The program evaluates the formula at a sample point of each of the seven pieces and checks that the pieces drawn
thick are exactly those where it is true.
"""

from mhb.figlib import FULL, figure

C1, C2, C3 = 2.0, 5.0, 8.0


def phi(x):
    return (x < C1 or x == C2) or C3 < x


SAMPLES = [1.0, C1, 3.5, C2, 6.5, C3, 9.0]
THICK = [True, False, False, True, False, False, True]
assert [phi(x) for x in SAMPLES] == THICK

ALT = ("A horizontal line with three marked points c1, c2, c3. The part of the line left of c1 and the part right of "
       "c3 are drawn thick in accent, c1 and c3 are hollow, and c2 is a filled accent point. The parts between c1 and "
       "c2 and between c2 and c3 are thin. Below: x less than c1, or x equal to c2, or c3 less than x.")

H_IN = 0.8


@figure("f2-dfn-intervals", size=(FULL, H_IN), alt=ALT)
def intervals(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, s, y = 0.6, 1.2, H - 0.75
    X = lambda v: x0 + v * s
    c.segment((X(0), y), (X(10), y), color="light", width=0.5)
    c.segment((X(0), y), (X(C1), y), color="accent", width=1.8)
    c.segment((X(C3), y), (X(10), y), color="accent", width=1.8)
    c.point((X(C1), y), label=r"c_1", pos="above", hollow=True)
    c.point((X(C2), y), label=r"c_2", pos="above", color="accent")
    c.point((X(C3), y), label=r"c_3", pos="above", hollow=True)
    c.label((W / 2, 0.3), r"(x < c_1 \vee x = c_2) \vee c_3 < x", pos="center", size="footnotesize",
            color="accent")
