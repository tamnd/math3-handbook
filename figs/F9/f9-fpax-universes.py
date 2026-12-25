"""F9, Chapter 12, fig:fpax-universes. The sets of two universes as two cones with one corner."""

from mhb.figlib import FULL, figure, tint

LOW, TOP = 1.7, 3.2                 # the heights of the two universes
OMEGA = 0.6
SLOPE = 0.62
assert 0 < OMEGA < LOW < TOP

ALT = ("A large triangle that stands on a corner, and inside it a smaller triangle with the same corner. The smaller "
       "one is shaded and has the words ZFSet.{0} at the right end of its top edge, trees with index types in Type 0. "
       "The larger one has the words ZFSet.{1} at the right end of its top edge, trees with index types in Type 1. A "
       "dashed line in the small triangle marks the height omega. On the left the height of the small triangle is "
       "marked with univ.{0,1}, an inaccessible cardinal of the large one.")


@figure("f9-fpax-universes", size=(FULL * 0.9, 2.3), alt=ALT)
def universes(c):
    def cone(h):
        return [(0, 0), (SLOPE * h, h), (-SLOPE * h, h)]

    c.polygon(cone(TOP), color="ink", width=1.0, fill="white")
    c.polygon(cone(LOW), color="accent", width=1.2, fill=tint("accent", 0.86))
    c.segment((-SLOPE * OMEGA, OMEGA), (SLOPE * OMEGA, OMEGA), color="ink", width=0.7, dash="dashed")
    c.label((SLOPE * OMEGA, OMEGA), r"\omega", pos="right", size="footnotesize", gap=5)
    for h, u in ((LOW, 0), (TOP, 1)):
        c.text((SLOPE * h, h - 0.02), r"ZFSet.\{" + str(u) + r"\}", pos="right", size="footnotesize", gap=8,
               color="accent" if u == 0 else "ink")
        c.text((SLOPE * h, h - 0.4), f"index types in Type {u}", pos="right", size="scriptsize", gap=8)
    c.segment((-3.0, LOW), (-SLOPE * LOW, LOW), color="light", width=0.7, dash="dashed")
    c.text((-3.0, LOW + 0.02), r"univ.\{0,1\}", pos="left", size="footnotesize", gap=4)
    c.text((-3.0, LOW - 0.36), "inaccessible", pos="left", size="scriptsize", gap=4)
