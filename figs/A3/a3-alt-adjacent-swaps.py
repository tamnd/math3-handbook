"""A3, Chapter 6, fig:alt-adjacent-swaps. A permutation as a product of adjacent transpositions, drawn as a wiring diagram.

Four wires carry the numbers 1 to 4 from left to right. At each step two neighbouring wires cross, which exchanges the
entries in two neighbouring places. The program finds the exchanges that turn the list 1 2 3 4 into the list
3 1 4 2 (the bottom row of sigma in two-line notation) by bubble sort run backwards, checks that their number is the
number of inversions of 3 1 4 2, which is 3, and draws them. So sigma is a product of 3 adjacent transpositions and
is odd.
"""

from mhb.figlib import FULL, figure

TARGET = [3, 1, 4, 2]


def inversions(lst):
    return sum(1 for i in range(len(lst)) for j in range(i + 1, len(lst)) if lst[i] > lst[j])


def swaps_to_sort(lst):
    a, out = list(lst), []
    changed = True
    while changed:
        changed = False
        for i in range(len(a) - 1):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                out.append(i)
                changed = True
    return out


SWAPS = list(reversed(swaps_to_sort(TARGET)))   # applied to 1 2 3 4 they give TARGET
state = [1, 2, 3, 4]
for i in SWAPS:
    state[i], state[i + 1] = state[i + 1], state[i]
assert state == TARGET and len(SWAPS) == inversions(TARGET) == 3
COLS = {1: "series1", 2: "series2", 3: "series3", 4: "series4"}

ALT = ("Four horizontal wires, coloured and labelled 1 to 4 on the left. Going right, three crossings occur, each "
       "between two neighbouring wires. On the right the wires end in the order 3, 1, 4, 2 from top to bottom. "
       "Below each crossing the exchanged places are named.")


@figure("a3-alt-adjacent-swaps", size=(FULL * 0.7, 1.5), alt=ALT)
def wires(c):
    order = [1, 2, 3, 4]
    dx = 1.0
    y = {k: -0.4 * k for k in range(4)}            # place k is at height y[k]
    for k, v in enumerate(order):
        c.label((-0.05, y[k]), str(v), pos="left", size="footnotesize", color=COLS[v])
    x = 0.0
    for step, i in enumerate(SWAPS):
        nxt = list(order)
        nxt[i], nxt[i + 1] = nxt[i + 1], nxt[i]
        for k, v in enumerate(order):
            k2 = nxt.index(v)
            c.segment((x, y[k]), (x + 0.3, y[k]), color=COLS[v], width=1.0)
            c.segment((x + 0.3, y[k]), (x + dx - 0.3, y[k2]), color=COLS[v], width=1.0)
            c.segment((x + dx - 0.3, y[k2]), (x + dx, y[k2]), color=COLS[v], width=1.0)
        c.text((x + dx / 2, y[3] - 0.3), f"places {i + 1}, {i + 2}", pos="center", size="scriptsize")
        order = nxt
        x += dx
    for k, v in enumerate(order):
        c.label((x + 0.05, y[k]), str(v), pos="right", size="footnotesize", color=COLS[v])
