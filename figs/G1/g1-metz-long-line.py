"""G1, Chapter 10, fig:metz-long-line. The long line L = [0, omega_1) x [0, 1) in the lexicographic order.

The line is drawn as unit segments laid end to end, one for each ordinal 0, 1, 2, 3, then a gap for the finite
ordinals, then omega and omega + 1, then a gap and an arrow for the rest. A dot marks the point (alpha, 0) at the
left end of each segment; these dots form the closed copy of [0, omega_1). A bracket above the line covers the
points below (omega + 1, 0), which form a copy of [0, 1). The program checks that the segments are in order and
do not overlap.
"""

from mhb.figlib import FULL, figure

# (label, left end) of each drawn segment; each segment has length 1.
SEGS = [("0", 0.0), ("1", 1.0), ("2", 2.0), ("3", 3.0), (r"\omega", 4.9), (r"\omega + 1", 5.9)]
GAPS = [(4.0, 4.9), (6.9, 7.8)]
assert all(a[1] + 1 <= b[1] for a, b in zip(SEGS, SEGS[1:]))
assert all(any(abs(g[0] - (x + 1)) < 1e-9 for _, x in SEGS) for g in GAPS)
TOP = SEGS[-1][1]  # the point (omega + 1, 0)
ALT = ("A horizontal line made of unit segments laid end to end. Dots at the left ends of the segments are "
       "labelled 0, 1, 2, 3, then after a dotted gap omega and omega plus 1, then another dotted gap and an arrow "
       "to the right. A bracket above the line runs from the start to the dot at omega plus 1 and is labelled as a "
       "copy of the interval from 0 to 1.")


@figure("g1-metz-long-line", size=(FULL, 1.25), aspect="auto", alt=ALT)
def long_line(c):
    for name, x in SEGS:
        c.segment((x, 0), (x + 1, 0), color="accent", width=1.2)
        c.point((x, 0), r=1.8, color="ink")
        c.label((x, 0), r"(" + name + r", 0)", pos="below", size="scriptsize")
    for g0, g1 in GAPS:
        c.segment((g0, 0), (g1, 0), color="accent", width=1.2, dash="dotted")
    c.arrow((GAPS[-1][1], 0), (GAPS[-1][1] + 0.5, 0), color="accent", width=1.2)
    c.label((GAPS[-1][1] + 0.55, 0), r"L", pos="right", size="small")
    h = 0.45
    c.path([(0, h - 0.12), (0, h), (TOP, h), (TOP, h - 0.12)], color="ink", width=0.7)
    c.label((TOP / 2, h), r"\text{points below } (\omega + 1, 0) \cong [0, 1)", pos="above", size="scriptsize")
    c.label((SEGS[4][1] + 0.5, 0), r"\{\omega\} \times [0, 1)", pos="above", size="tiny", color="muted")
    c.view(-0.5, 8.9, -0.5, 1.0)
