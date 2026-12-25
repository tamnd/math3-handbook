"""D14, Chapter 1, fig:tihi-diagonal. Five machines and their codes, and the set that differs from each row.

The table is an example. The program computes the last row from the diagonal and checks that it is not equal to any row.
"""

from mhb.figlib import WIDE, figure, tint

TABLE = ["10110",
         "01101",
         "11010",
         "00110",
         "10011"]   # the row i says which of the five words the machine i accepts
K = len(TABLE)
NEW = "".join("0" if TABLE[i][i] == "1" else "1" for i in range(K))
assert all(NEW[i] != TABLE[i][i] for i in range(K)) and NEW not in TABLE
assert {TABLE[i][i] for i in range(K)} == {"0", "1"}

ALT = ("A table of squares with five rows, labeled with the machines of the codes w1 to w5, and five columns, labeled "
       "with the words w1 to w5. Filled squares mean that the machine accepts the word, and empty squares mean that "
       "it does not. The five squares of the diagonal have thick frames. Below the table is one more row, labeled "
       "the opposite. It is empty where the square of the diagonal is filled, and filled where that square is empty.")


@figure("d14-tihi-diagonal", size=(WIDE, 2.7), alt=ALT)
def diagonal(c):
    m = 0.14

    def cell(x, y, bit):
        c.polygon([(x + m, y + m), (x + 1 - m, y + m), (x + 1 - m, y + 1 - m), (x + m, y + 1 - m)], width=0.5,
                  fill=tint("accent", 0.35) if bit == "1" else "white")
    for i, row in enumerate(TABLE):
        y = K - i
        c.label((-0.2, y + 0.5), f"M_{{w_{i + 1}}}", pos="left")
        c.label((i + 0.5, K + 1.05), f"w_{i + 1}", pos="above")
        for j, bit in enumerate(row):
            cell(j, y, bit)
        c.polygon([(i, y), (i + 1, y), (i + 1, y + 1), (i, y + 1)], width=1.3)
    for j, bit in enumerate(NEW):
        cell(j, -0.45, bit)
    c.segment((-0.1, 0.78), (K + 0.1, 0.78), color="muted", width=0.5)
    c.text((-0.2, 0.05), "opposite", pos="left", size="footnotesize")
