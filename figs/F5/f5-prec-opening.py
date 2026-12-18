"""F5, Chapter 3, fig:prec-opening. The table of the Ackermann-Péter function A(m, n) for m <= 4 and n <= 4.

The rows m <= 3 are n + 1, n + 2, 2n + 3 and 2^(n+3) - 3. Row 4 starts with 13 and 65 533; A(4, 2) = 2^65536 - 3 is a
tower of five 2s minus 3, and A(4, n) is a tower of n + 3 twos minus 3. The program computes the table by the three
equations (f5kit.ack, after examples/F5/prec) and checks the closed forms and the towers.
"""

from f5kit import ack, table

from mhb.figlib import FULL, figure, tint


def tower(h):
    v = 1
    for _ in range(h):
        v = 2 ** v
    return v


VAL = {(m, n): ack(m, n) for m in range(4) for n in range(5)}
assert all(VAL[3, n] == 2 ** (n + 3) - 3 for n in range(5))
assert ack(4, 0) == 13 == tower(3) - 3 and ack(4, 1) == 65533 == tower(4) - 3
assert 2 ** 65536 - 3 == tower(5) - 3       # A(4, 2) = A(3, A(4, 1)) = 2^(65533 + 3) - 3

ALT = ("A table with rows m = 0 to 4 and columns n = 0 to 4. Row 0: 1, 2, 3, 4, 5. Row 1: 2, 3, 4, 5, 6. Row 2: 3, "
       "5, 7, 9, 11. Row 3: 5, 13, 29, 61, 125. Row 4: 13, 65533, then a tower of five 2s minus 3, a tower of six 2s "
       "minus 3, and a tower of seven 2s minus 3. Each row has its formula on the right.")


@figure("f5-prec-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    head = [r"A(m, n)", "n = 0", "n = 1", "n = 2", "n = 3", "n = 4", r"\text{row}"]
    form = ["n + 1", "n + 2", "2n + 3", "2^{n + 3} - 3", r"2^{2^{\cdot^{\cdot^{2}}}} - 3"]
    rows = [head]
    for m in range(4):
        rows.append([f"m = {m}"] + [str(VAL[m, n]) for n in range(5)] + [form[m]])
    rows.append(["m = 4", "13", "65\\,533", r"2^{2^{2^{2^{2}}}} - 3", r"2^{2^{2^{2^{2^{2}}}}} - 3",
                 r"2^{2^{2^{2^{2^{2^{2}}}}}} - 3", form[4]])
    c.view(-0.05, 6.65, -2.25, 0.05)
    table(c, 0.0, 0.0, [0.85, 0.75, 0.85, 1.05, 1.15, 1.2, 0.8], 0.36, rows,
          shade=lambda i, j: tint("accent", 0.88) if i == 5 and j >= 3 and j <= 5 else None)
