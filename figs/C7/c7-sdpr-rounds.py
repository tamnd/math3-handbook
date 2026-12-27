"""C7, Chapter 11, fig:sdpr-rounds. The cuts of 1000 random planes for a graph with 100 vertices of degree 3.

The numbers are the output of TestThousandPlanes in examples/C7/maxcut, with the value 143.694 of the vectors. The program
checks the sum 1000, the mean 132.4 and the promise 126.2."""

import re
from pathlib import Path

from mhb.figlib import WIDE, figure, tint

FIRST = 124
COUNTS = [4, 7, 7, 27, 26, 64, 95, 112, 148, 151, 118, 120, 90, 31]
VALUE, ALPHA = 143.694, 0.878567
assert sum(COUNTS) == 1000 and FIRST + len(COUNTS) - 1 == 137
MEAN = sum((FIRST + k) * c for k, c in enumerate(COUNTS)) / 1000
assert f"{MEAN:.1f}" == "132.4" and f"{VALUE * ALPHA:.1f}" == "126.2"
TEST = Path(__file__).resolve().parents[2] / "examples/C7/maxcut/maxcut_test.go"
if TEST.exists():
    assert " ".join(map(str, COUNTS)) in re.sub(r"[,\s]+", " ", TEST.read_text())

ALT = ("A histogram of cuts from 124 to 137 edges. The counts are 4, 7, 7, 27, 26, 64, 95, 112, 148, 151, 118, 120, 90 and "
       "31. The highest bar is at 133. A dotted vertical line stands at 126.2, a solid one at 132.4 and a dashed one at "
       "143.7, to the right of all bars.")


@figure("c7-sdpr-rounds", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def rounds(c):
    c.view(121.6, 146.5, -22, 192)
    for k, n in enumerate(COUNTS):
        x = FIRST + k
        c.polygon([(x - 0.42, 0), (x + 0.42, 0), (x + 0.42, n), (x - 0.42, n)], fill=tint("series1", 0.55),
                  color="series1", width=0.5)
    c.axes(123, 145, 0, 150, xlabel="c", ylabel="", origin=(123, 0), zero="", xticks=[124, 128, 132, 136, 140, 144],
           yticks=[50, 100, 150], over=0.0)
    for x, words, dash, col in ((VALUE * ALPHA, "promise", "dotted", "series3"), (MEAN, "mean", "solid", "ink"),
                                (VALUE, "bound", "dashed", "series2")):
        c.segment((x, 0), (x, 172), color=col, width=1.2, dash=dash)
        c.text((x, 172), words, pos="above", color=col, gap=2)
