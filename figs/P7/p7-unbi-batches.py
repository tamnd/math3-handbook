"""P7, Chapter 3, fig:unbi-batches. The thirty dyestuff values by batch, with the batch means and the mean of all values.
The five dots of a batch stand side by side in the order of the table. The program checks the mean squares of the text.
"""

from mhb.figlib import FULL, figure

DATA = [
    [1545, 1440, 1440, 1520, 1580], [1540, 1555, 1490, 1560, 1495], [1595, 1550, 1605, 1510, 1560],
    [1445, 1440, 1595, 1465, 1545], [1595, 1630, 1515, 1635, 1625], [1520, 1455, 1450, 1480, 1445],
]
MEANS = [sum(row) / 5 for row in DATA]
GRAND = sum(MEANS) / 6
BETWEEN = sum(5 * (m - GRAND) ** 2 for m in MEANS) / 5
WITHIN = sum((x - m) ** 2 for row, m in zip(DATA, MEANS) for x in row) / 24
assert abs(GRAND - 1527.5) < 1e-9 and abs(BETWEEN - 11271.5) < 1e-6 and abs(WITHIN - 2451.25) < 1e-6
assert MEANS.index(max(MEANS)) == 4 and MEANS.index(min(MEANS)) == 5

ALT = ("Six groups of five dots between 1440 and 1635 grams. A short thick bar marks the mean of each batch: 1505, 1528, "
       "1564, 1498, 1600 and 1470. The dots of a batch spread over about 100 grams or more. A dashed horizontal line is "
       "at 1527.5.")
assert [round(m) for m in MEANS] == [1505, 1528, 1564, 1498, 1600, 1470]


@figure("p7-unbi-batches", size=(0.8 * FULL, 2.0), aspect="auto", alt=ALT)
def batches(c):
    c.axes(0.4, 6.7, 1420, 1650, xlabel="", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[1450, 1500, 1550, 1600],
           over=0.3, origin=(0.4, 1420))
    c.segment((0.4, GRAND), (6.6, GRAND), color="ink", width=0.8, dash="dashed")
    for i, (row, m) in enumerate(zip(DATA, MEANS), start=1):
        c.segment((i - 0.33, m), (i + 0.33, m), color="accent", width=2.2)
        for j, x in enumerate(row):
            c.point((i + 0.12 * (j - 2), x), color="ink", r=1.5)
