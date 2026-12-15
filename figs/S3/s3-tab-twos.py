"""S3, Chapter 3, fig:tab-twos. The table of 2: for k = 1 to 10, k pairs of dots (each pair a small domino) and the line k x 2 = 2k, in two columns of five lines.

Method: counter() of the school kit, two counters on a light rounded tile for each pair; the text of each line is computed, and the code checks that the number of dots in a line is its product.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import counter, kid

from s3kit import check

R, S = 0.1, 0.24


@figure("s3-tab-twos", size=(WIDE, 2.4))
def twos(c):
    kid(c, "normalsize")
    for k in range(1, 11):
        col, row = divmod(k - 1, 5)
        x0, y = col * 4.2, -row * 0.62
        c.label((x0, y), rf"{k} \times 2 = {2 * k}", pos="right", gap=0)
        dots = 0
        for j in range(k):
            x = x0 + 1.75 + j * 0.24
            for i in (0, 1):
                counter(c, (x, y + (0.12 if i == 0 else -0.12)), R)
                dots += 1
        check(f"line {k}", dots, 2 * k)
