"""F6, Chapter 12, fig:shv-etale. The étalé space of the constant sheaf with the value {0, 1} on ℝ.

(a) The étalé space is two copies of ℝ, the sheets at the heights 0 and 1, with the projection to ℝ. A section over
U = (0, 1) ∪ (2, 3) picks one sheet over each of the two intervals, so there are 2^2 = 4 sections, and the figure draws
one of them. (b) Over the connected set U = (0, 3), a section cannot jump from one sheet to the other, since the jump
is not continuous. So there are 2 sections, the two sheets.
"""

from mhb.figlib import FULL, figure

STEP = 0.01


def sections(intervals):
    """The number of sections over a union of open intervals, from samples: a section is a map to {0, 1} that takes
    one value at two samples closer than STEP, so it is one value for each class of samples joined by such steps."""
    pts = sorted(round(a + STEP * k, 6) for a, b in intervals for k in range(1, round((b - a) / STEP)))
    classes = 1 + sum(1 for i in range(len(pts) - 1) if pts[i + 1] - pts[i] > STEP + 1e-9)
    return 2 ** classes


assert sections([(0, 1), (2, 3)]) == 4
assert sections([(0, 3)]) == 2
assert sections([(0, 1), (2, 3), (4, 5)]) == 8


ALT = ("Left: two horizontal lines, the sheets at heights 0 and 1, above an axis that is the real line. Over the "
       "interval from 0 to 1 the section follows the lower sheet, and over the interval from 2 to 3 the upper sheet. "
       "Right: the same two sheets over the interval from 0 to 3, with one section drawn on the lower sheet, and a "
       "dashed path that jumps from the lower sheet to the upper one and is not a section.")


def sheets(c, ticks):
    c.segment((-0.3, 0.0), (3.5, 0.0), color="muted")
    c.segment((-0.3, 0.6), (3.5, 0.6), color="muted")
    c.segment((-0.3, -0.7), (3.5, -0.7), color="ink")
    for t in ticks:
        c.tick((t, -0.7))
        c.label((t, -0.7), str(t), pos="below", size="scriptsize")
    c.label((3.5, 0.0), "0", pos="right", size="scriptsize", color="muted")
    c.label((3.5, 0.6), "1", pos="right", size="scriptsize", color="muted")
    c.label((3.5, -0.7), r"\mathbb{R}", pos="right", size="scriptsize")


@figure("f6-shv-etale", size=(FULL, 1.7), panels=2, alt=ALT)
def etale(a, b):
    sheets(a, [0, 1, 2, 3])
    a.segment((0.0, 0.0), (1.0, 0.0), color="series1", width=2.4)
    a.segment((2.0, 0.6), (3.0, 0.6), color="series1", width=2.4)
    a.segment((0.0, -0.7), (1.0, -0.7), color="series2", width=2.4)
    a.segment((2.0, -0.7), (3.0, -0.7), color="series2", width=2.4)
    a.caption = r"a section over two intervals"
    sheets(b, [0, 3])
    b.segment((0.0, 0.0), (3.0, 0.0), color="series1", width=2.4)
    b.path([(0.0, 0.08), (1.5, 0.08), (1.5, 0.6), (3.0, 0.6)], color="series5", dash="dashed")
    b.segment((0.0, -0.7), (3.0, -0.7), color="series2", width=2.4)
    b.caption = r"no jump over a connected set"
