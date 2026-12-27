"""N15, Chapter 10, fig:stei-boxes. Two boxes with a common slab and the rectangle R of Cauchy's integral."""

from mhb.figlib import FULL, figure

A0, B1, B0, C0, TOP = 0.0, 2.2, 3.2, 5.4, 1.7
S, ETA = 0.8, 0.4
RHO = S - ETA          # the enlarged boxes
R = S - ETA / 2        # the rectangle of the integral
assert abs((B1 - RHO) - (B1 - R) - ETA / 2) < 1e-12 and B1 - R > A0 and B0 + R < C0


def rect(x0, x1, r):
    return [(x0 - r, -r), (x1 + r, -r), (x1 + r, TOP + r), (x0 - r, TOP + r)]


ALT = ("Two shaded rectangles of the same height that overlap in a strip in the middle, with the names K' and K''. Around "
       "each of them there is a thin rectangle that is larger by the same width on all sides. Around the strip there is "
       "a dashed rectangle R, a little larger again. Its left side is thick and has the name a''. Its other three sides "
       "have the name a'.")


@figure("n15-stei-boxes", size=(0.9 * FULL, 2.25), alt=ALT)
def draw(a):
    a.view(-0.7, 6.1, -0.95, 2.9)
    a.polygon(rect(A0, B0, 0), fill="accent", opacity=0.2, color="accent", width=0.9)
    a.polygon(rect(B1, C0, 0), fill="ink", opacity=0.12, color="ink", width=0.9)
    a.polygon(rect(A0, B0, RHO), color="accent", width=0.5)
    a.polygon(rect(B1, C0, RHO), color="ink", width=0.5)
    x0, x1, y0, y1 = B1 - R, B0 + R, -R, TOP + R
    a.path([(x0, y1), (x1, y1), (x1, y0), (x0, y0)], color="ink", width=1.2, dash="dashed")
    a.path([(x0, y0), (x0, y1)], color="accent", width=2.2, dash="dashed")
    a.label((0.7, TOP / 2), "K'", pos="center")
    a.label((4.65, TOP / 2), "K''", pos="center")
    a.label((x0, 0.6), "a''", pos="left", color="accent", gap=4)
    a.label((x1, 0.6), "a'", pos="right", gap=4)
    a.label(((x0 + x1) / 2, y1), "a'", pos="above", gap=4)
    a.label((x1, y1), "R", pos="above right", gap=3)
