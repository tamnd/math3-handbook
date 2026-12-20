"""D2, Chapter 3, fig:pst-major-index. The mountain range of w = 25317846.

The path joins the points (i, w_i). Its falling steps are the descents, at the places 2, 3 and 6, so des(w) = 3 and
maj(w) = 2 + 3 + 6 = 11. The method: the program computes the descent set from the definition, w_i > w_{i+1}, and
checks it, the major index 11 and the number of inversions 9, which differs from the major index.
"""

from mhb.figlib import FULL, figure, style

W = [2, 5, 3, 1, 7, 8, 4, 6]
N = len(W)
DES = [i + 1 for i in range(N - 1) if W[i] > W[i + 1]]
assert DES == [2, 3, 6] and sum(DES) == 11
assert sum(W[i] > W[j] for i in range(N) for j in range(i + 1, N)) == 9

ALT = ("A zigzag path through eight points at heights 2, 5, 3, 1, 7, 8, 4, 6 over the places 1 to 8. The three "
       "falling steps, from place 2 to 3, 3 to 4 and 6 to 7, are drawn thicker in a second colour and dashed, and "
       "the places 2, 3 and 6 are marked on the axis.")


@figure("d2-pst-major-index", size=(FULL, 1.9), alt=ALT)
def mountain(c):
    sx = 0.9
    c.segment((0.5 * sx, 0), ((N + 0.5) * sx, 0), color="muted", width=style.AXIS)
    for i in range(N - 1):
        p, q = ((i + 1) * sx, W[i] * 0.4), ((i + 2) * sx, W[i + 1] * 0.4)
        if i + 1 in DES:
            c.segment(p, q, color="series2", width=style.CURVE * 1.4, dash="dashed")
        else:
            c.segment(p, q, color="series1", width=style.CURVE)
    for i in range(N):
        valley = 0 < i < N - 1 and W[i - 1] > W[i] < W[i + 1]
        c.point(((i + 1) * sx, W[i] * 0.4), str(W[i]), pos="below" if valley else "above", size="footnotesize")
        lab = rf"\mathbf{{{i + 1}}}" if i + 1 in DES else str(i + 1)
        c.label(((i + 1) * sx, 0), lab, pos="below", size="footnotesize",
                color="series2" if i + 1 in DES else "muted")
