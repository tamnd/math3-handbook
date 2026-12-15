"""D3, Chapter 4, fig:ham-degree-sequence. Chvátal's degree condition read off a staircase.

The degrees d_1 <= ... <= d_10 = 2, 3, 3, 4, 6, 6, 7, 7, 8, 8 stand as columns. The dashed line is the height i for
i < n/2. Where a column i reaches no higher than the line (i = 3, 4), the condition asks for column n - i to reach the
height n - i, marked by a short bar. The method: the program checks that the sequence is the degree sequence of a
graph (by the Havel-Hakimi test), that it fails the condition of Ore for some pair of degrees, and that it passes
Chvátal's condition, with i = 3 and 4 the only indices where d_i <= i.
"""

from mhb.figlib import WIDE, figure, style

D = [2, 3, 3, 4, 6, 6, 7, 7, 8, 8]
N = len(D)


def graphic(seq):
    seq = sorted(seq, reverse=True)
    while seq and seq[0] > 0:
        k = seq.pop(0)
        if k > len(seq):
            return False
        seq = [x - 1 if j < k else x for j, x in enumerate(seq)]
        if min(seq) < 0:
            return False
        seq.sort(reverse=True)
    return True


assert graphic(D) and D == sorted(D)
assert D[0] + D[1] < N
LOW = [i for i in range(1, (N + 1) // 2) if D[i - 1] <= i]
assert LOW == [3, 4] and all(D[N - i - 1] >= N - i for i in LOW)
PAIR = {3: "series1", 7: "series1", 4: "series2", 6: "series2"}
W = 0.32

ALT = ("Ten columns of heights 2, 3, 3, 4, 6, 6, 7, 7, 8, 8 from left to right. A dashed staircase rises one step per "
       "column over the first four columns. Columns 3 and 7 are in one color and columns 4 and 6 in another. Short "
       "bars mark the heights 7 on column 7 and 6 on column 6, and both columns reach their bars.")


@figure("d3-ham-degree-sequence", size=(WIDE * 0.7, 2.0), aspect="auto", alt=ALT)
def degree_sequence(c):
    c.axes(0, N + 0.7, 0, N - 0.5, xlabel="i", ylabel="d_i", xticks=list(range(1, N + 1)),
           yticks=list(range(2, N, 2)), over=0.0)
    for i, d in enumerate(D, start=1):
        col = PAIR.get(i, "muted")
        c.region([(i - W, 0), (i + W, 0), (i + W, d), (i - W, d)], color=col, edge=col)
    stair = []
    for i in range(1, (N + 1) // 2):
        stair += [(i - 0.5, i), (i + 0.5, i)]
    c.path(stair, color="ink", width=style.CTRL, dash="dashed")
    for i in LOW:
        j = N - i
        c.segment((j - W - 0.12, j), (j + W + 0.12, j), color=PAIR[j], width=style.CURVE * 1.6)
