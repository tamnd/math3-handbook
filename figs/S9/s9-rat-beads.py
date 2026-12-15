"""S9, Chapter 1, fig:rat-beads. A string of beads in the pattern 3 dark, 2 light, four times over. Braces under the
groups show the pattern "3 for every 2"; the totals 12 and 8 are computed from the pattern."""

from mhb.figlib import FULL, figure
from mhb.figlib import school as s

DARK, LIGHT, GROUPS = 3, 2, 4
STEP = 0.5


@figure("s9-rat-beads", size=(FULL, 1.1), alt="A string of 20 beads: 3 dark and 2 light, repeated four times, with a brace under each group of five.")
def beads(c):
    n = GROUPS * (DARK + LIGHT)
    c.path([(-0.4, 0), ((n - 1) * STEP + 0.4, 0)], color="muted", width=0.8)
    for k in range(n):
        kind = "full" if k % (DARK + LIGHT) < DARK else "ring"
        s.counter(c, (k * STEP, 0), r=0.2, kind=kind)
    for g in range(GROUPS):
        x0 = g * (DARK + LIGHT) * STEP - 0.2
        x1 = x0 + (DARK + LIGHT - 1) * STEP + 0.4
        c.brace((x1, -0.3), (x0, -0.3), "3 : 2", size="small")
    dark = sum(1 for k in range(n) if k % (DARK + LIGHT) < DARK)
    assert (dark, n - dark) == (12, 8)
