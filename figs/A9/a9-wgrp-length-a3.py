"""A9, Chapter 8, fig:wgrp-length-a3. The 24 elements of W(A_3) = S_4 in rows by length.

An element w has the label w(1)w(2)w(3)w(4). Its length is the number of pairs i < j with w(i) > w(j). The program
checks the counts 1, 3, 5, 6, 5, 3, 1 and draws the 36 edges from w to w s_i. Such an edge exchanges two neighbors in
the label.
"""

from itertools import permutations

from mhb.figlib import FULL, figure


def length(w):
    return sum(w[i] > w[j] for i in range(4) for j in range(i + 1, 4))


ROWS = [[] for _ in range(7)]
for w in permutations((1, 2, 3, 4)):
    ROWS[length(w)].append(w)
assert [len(r) for r in ROWS] == [1, 3, 5, 6, 5, 3, 1]


def swap(w, i):
    w = list(w)
    w[i], w[i + 1] = w[i + 1], w[i]
    return tuple(w)


# order each row by the mean place of the neighbors in the row below
AT = {ROWS[0][0]: (0.0, 0.0)}
for n in range(1, 7):
    def mean(w):
        xs = [AT[swap(w, i)][0] for i in range(3) if swap(w, i) in AT]
        return sum(xs) / len(xs), w
    row = sorted(ROWS[n], key=mean)
    for k, w in enumerate(row):
        AT[w] = (1.55 * (k - (len(row) - 1) / 2), 1.0 * n)
EDGES = [(w, swap(w, i)) for w in AT for i in range(3) if length(swap(w, i)) == length(w) + 1]
assert len(EDGES) == 36 and all(abs(length(p) - length(q)) == 1 for p, q in EDGES)

ALT = ("Seven rows with 1, 3, 5, 6, 5, 3 and 1 elements of S_4, from length 0 at the bottom to length 6 at the top. The "
       "lowest element is 1234 and the highest is 4321. In the row of length 1 are 2134, 1324 and 1243. Lines join "
       "elements of neighboring rows that differ by an exchange of two neighboring places. The length is on the left "
       "and the number of elements of the row on the right.")


@figure("a9-wgrp-length-a3", size=(FULL, 3.6), alt=ALT)
def length_a3(c):
    c.view(-5.6, 5.6, -0.4, 6.95)
    for p, q in EDGES:
        c.segment(AT[p], AT[q], color="muted", width=0.5)
    for w, p in AT.items():
        c.label(p, "".join(map(str, w)), pos="center", size="small", halo=True)
    for n in range(7):
        c.label((-5.0, n), str(n), pos="center", color="muted")
        c.label((5.0, n), str(len(ROWS[n])), pos="center", color="accent")
    c.text((-5.0, 6.65), "length", color="muted", size="small")
    c.text((5.0, 6.65), "count", color="accent", size="small")
