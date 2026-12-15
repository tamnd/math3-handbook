"""D2, Chapter 3, fig:pst-lehmer. Decoding the Lehmer code c = (2, 3, 0, 1, 0) into w = 35142.

Each row is one step of alg:pst-lehmer: the boxes hold the values not used yet, in increasing order, and the
coloured box is the one with c_i smaller free values to its left; it becomes w_i. The method: the program runs the
decoding, checks that the result is 35142, and computes the code of 35142 again from its definition, the number of
later entries smaller than w_i, to check that it is (2, 3, 0, 1, 0).
"""

from mhb.figlib import FULL, figure, style, tint

C = [2, 3, 0, 1, 0]
N = len(C)
FREE, OUT = [], []
free = list(range(1, N + 1))
for ci in C:
    FREE.append(list(free))
    OUT.append(free[ci])
    free.pop(ci)
W = OUT
assert W == [3, 5, 1, 4, 2]
assert [sum(W[j] < W[i] for j in range(i + 1, N)) for i in range(N)] == C

ALT = ("Five rows of boxes. Row i starts with the label c_i and its value, then shows the free values in boxes, "
       "with one box shaded: 3 of 1 2 3 4 5, then 5 of 1 2 4 5, then 1 of 1 2 4, then 4 of 2 4, then 2 of 2. On the "
       "right of each row the word built so far: 3, 35, 351, 3514, 35142.")


@figure("d2-pst-lehmer", size=(FULL, 1.9), alt=ALT)
def lehmer(c):
    for i in range(N):
        y = -i * 0.8
        c.label((-0.6, y), rf"c_{i + 1} = {C[i]}", pos="left", size="footnotesize")
        for j, v in enumerate(FREE[i]):
            fill = tint("accent", 0.6) if j == C[i] else None
            c.polygon([(j, y - 0.3), (j + 0.6, y - 0.3), (j + 0.6, y + 0.3), (j, y + 0.3)], fill=fill,
                      width=style.CTRL)
            c.label((j + 0.3, y), str(v), pos="center", size="footnotesize")
        c.arrow((5.2, y), (6.4, y), color="muted", width=style.CTRL)
        c.text((6.6, y), "".join(map(str, W[:i + 1])), pos="right", size="footnotesize")
    c.text((2.3, 0.75), "free values", pos="center", size="footnotesize", color="muted")
    c.text((7.2, 0.75), "w so far", pos="center", size="footnotesize", color="muted")
