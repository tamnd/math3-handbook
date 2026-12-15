"""S9, Chapter 1, fig:rat-class. A group of 28 learners as 4 rows of 7 counters: 12 dark counters for girls and 16
rings for boys. The text reads three ratios from it: 12 : 16, 12 : 28 and 16 : 28."""

from mhb.figlib import FULL, figure
from mhb.figlib import school as s

GIRLS, BOYS, COLS = 12, 16, 7


@figure("s9-rat-class", size=(FULL, 1.6), alt="28 counters in 4 rows of 7: 12 dark counters for the girls and 16 rings for the boys.")
def klass(c):
    n = GIRLS + BOYS
    assert n % COLS == 0
    step = 0.6
    for k in range(n):
        row, col = divmod(k, COLS)
        s.counter(c, (col * step, -row * step), r=0.22, kind="full" if k < GIRLS else "ring")
    x = COLS * step + 0.5
    s.counter(c, (x, 0), r=0.22, kind="full")
    c.text((x + 0.4, 0), f"girls: {GIRLS}", pos="right", size="small")
    s.counter(c, (x, -2 * step), r=0.22, kind="ring")
    c.text((x + 0.4, -2 * step), f"boys: {BOYS}", pos="right", size="small")
    c.brace((-0.35, -(n // COLS - 1) * step - 0.3), (-0.35, 0.3), f"{n}", size="small")
