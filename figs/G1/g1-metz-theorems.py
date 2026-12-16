"""G1, Chapter 10, fig:metz-theorems. The four metrization theorems of the chapter.

Four boxes on the left hold the hypotheses: regular with a countable basis (Urysohn, thm:metz-urysohn), regular
with a sigma-locally finite basis (Nagata-Smirnov), regular with a sigma-discrete basis (Bing), and paracompact
Hausdorff and locally metrizable (Smirnov). One box on the right says metrizable. Arrows run from each hypothesis box
to it; the last three arrows have two heads, since those conditions are also necessary. The program checks that the
boxes do not overlap and that each arrow ends on the left edge of the target box.
"""

from mhb.figlib import FULL, figure

LEFT = [
    (r"regular, countable basis", "Urysohn", False),
    (r"regular, $\sigma$-locally finite basis", "Nagata-Smirnov", True),
    (r"regular, $\sigma$-discrete basis", "Bing", True),
    (r"paracompact Hausdorff, locally metrizable", "Smirnov", True),
]
W, H, GAP = 6.0, 0.55, 0.22
TOPS = [3.2 - k * (H + GAP) for k in range(4)]
BOXES = [(0.0, t - H, W, t) for t in TOPS]
TARGET = (7.1, 1.2, 8.7, 2.0)
def end(ym):
    """The point on the left edge of the target box where the arrow from height ym ends."""
    return (TARGET[0], (TARGET[1] + TARGET[3]) / 2 + (ym - 1.6) * 0.25)


assert all(TARGET[1] < end((b[1] + b[3]) / 2)[1] < TARGET[3] for b in BOXES)
for a, b in zip(BOXES, BOXES[1:]):
    assert b[3] < a[1]
assert all(b[2] < TARGET[0] for b in BOXES)
ALT = ("Four boxes on the left, one above the other: regular with a countable basis, labelled Urysohn; regular with "
       "a sigma-locally finite basis, labelled Nagata-Smirnov; regular with a sigma-discrete basis, labelled Bing; "
       "paracompact Hausdorff and locally metrizable, labelled Smirnov. Arrows go from each box to one box on the "
       "right labelled metrizable. The first arrow has one head, and the other three have heads at both ends.")


@figure("g1-metz-theorems", size=(FULL * 0.95, 2.2), aspect="auto", alt=ALT)
def theorems(c):
    tx = TARGET
    c.rounded_rect(*tx, r=0.12, color="accent", width=0.9)
    c.text(((tx[0] + tx[2]) / 2, (tx[1] + tx[3]) / 2), "metrizable", pos="center", size="small")
    for (words, name, both), (x0, y0, x1, y1) in zip(LEFT, BOXES):
        c.rounded_rect(x0, y0, x1, y1, r=0.1, color="ink", width=0.6)
        c.text((x0 + 0.12, (y0 + y1) / 2), words, pos="right", size="footnotesize")
        ym = (y0 + y1) / 2
        q = end(ym)
        c.arrow((x1, ym), q, color="accent" if both else "ink", width=0.7, both=both)
        c.text((x1 - 0.12, ym), name, pos="left", size="scriptsize", color="muted")
    c.view(-0.1, 8.8, 0.2, 3.3)
