"""S13, Chapter 3, fig:mid-table. The goals in 20 matches: a dot plot and a frequency table with a third column,
goals times matches. The sum of the third column is the sum of all the data."""

from mhb.figlib import figure
from _s13 import axis, dotplot, mean, table
from mid_data import GOALS


@figure("s13-mid-table", size=(4.9, 1.9), alt="Left: a dot plot of the goals in 20 matches, with columns of 3, 6, 5, 4 and 2 dots above 0 to 4. Right: a table with the columns goals, matches, and goals times matches. Its rows are 0, 3, 0; 1, 6, 6; 2, 5, 10; 3, 4, 12; 4, 2, 8; and the total row is 20 matches and 36 goals.")
def tab(c):
    data = [v for v, k in GOALS.items() for _ in range(k)]
    assert len(data) == 20 and sum(data) == 36 and mean(data) * 5 == 9
    X = axis(c, 0, 4, ux=0.45, name="goals in a match")
    dotplot(c, data, X, gap=0.19, r=2.0)
    rows = [[r"\text{goals}", r"\text{matches}", r"\text{goals} \times \text{matches}"]]
    rows += [[str(v), str(k), str(v * k)] for v, k in GOALS.items()]
    rows += [[r"\text{total}", str(sum(GOALS.values())), str(sum(v * k for v, k in GOALS.items()))]]
    table(c, rows, at=(2.3, 1.6), cw=0.95, rh=0.22, first=0.6, size="scriptsize", top=True,
          shade={(6, 1), (6, 2)})
