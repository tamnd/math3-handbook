"""S9, Chapter 5, fig:dnl-build. How to draw a double number line, for 6 m of cloth that cost 9. Step 1: two lines,
0 under 0. Step 2: the known pair, 6 m over 9. Step 3: cut the step from 0 to 6 into 3 equal steps on both lines,
so 2 m go with 3 and 4 m with 6. Each step is one line pair on one canvas, with its words on the right."""

from mhb.figlib import FULL, figure
from _s9 import double_line

L = 8.0
STEPS = [
    ([0], [0], (), "1. two lines, 0 under 0"),
    ([0, 6], [0, 9], (1,), "2. the pair you know"),
    ([0, 2, 4, 6], [0, 3, 6, 9], (), "3. equal steps on both lines"),
]


@figure("s9-dnl-build", size=(FULL, 3.2), alt="Three stages of drawing a double number line of metres and price: two lines with 0 under 0, then 6 m over 9, then the ticks 2, 4 and 6 m over 3, 6 and 9.")
def build(c):
    for k, (top, bottom, marked, words) in enumerate(STEPS):
        y = -2.9 * k
        double_line(c, top, bottom, length=L, y=y, top_end=6, names=("m", "price"), marked=marked, gap=1.1,
                    check=len(top) > 1)
        c.text((L + 0.8, y), words, pos="right", size="normalsize")
