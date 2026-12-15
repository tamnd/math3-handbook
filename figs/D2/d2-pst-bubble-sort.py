"""D2, Chapter 3, fig:pst-bubble-sort. Bubble sort on w = 4132, drawn as bars of heights w_i.

Each picture is the list before one exchange, with the two neighbours that change places coloured; the last
picture is the sorted list. The number of inversions drops by 1 at each exchange, from 4 to 0. The method: the
program runs bubble sort, records the list before each exchange, and checks that there are 4 exchanges and that
the inversion counts are 4, 3, 2, 1, 0.
"""

from mhb.figlib import FULL, figure, style, tint

W = [4, 1, 3, 2]


def inv(w):
    return sum(w[i] > w[j] for i in range(len(w)) for j in range(i + 1, len(w)))


STATES = []
a = list(W)
for p in range(len(a) - 1, 0, -1):
    for i in range(p):
        if a[i] > a[i + 1]:
            STATES.append((list(a), i))
            a[i], a[i + 1] = a[i + 1], a[i]
STATES.append((list(a), None))
assert a == [1, 2, 3, 4] and len(STATES) == 5
assert [inv(s) for s, _ in STATES] == [4, 3, 2, 1, 0]

ALT = ("Five small bar charts in a row, joined by arrows: 4132, 1432, 1342, 1324, 1234. In each of the first four "
       "the two bars that change places next are shaded. Under each chart is its number of inversions, 4, 3, 2, 1, 0.")


@figure("d2-pst-bubble-sort", size=(FULL, 1.3), alt=ALT)
def bubble(c):
    bw, gap = 0.5, 2.9
    for s, (w, i) in enumerate(STATES):
        x0 = s * gap
        for j, h in enumerate(w):
            x = x0 + j * bw
            fill = tint("accent", 0.55) if i is not None and j in (i, i + 1) else tint("muted", 0.85)
            c.polygon([(x, 0), (x + bw * 0.8, 0), (x + bw * 0.8, h * 0.4), (x, h * 0.4)], fill=fill,
                      width=style.CTRL)
            c.label((x + bw * 0.4, 0), str(h), pos="below", size="scriptsize")
        c.label((x0 + 1.0, -0.55), rf"\operatorname{{inv}} = {inv(w)}", pos="below", size="footnotesize")
        if s + 1 < len(STATES):
            c.arrow((x0 + 2.1, 0.8), (x0 + 2.7, 0.8), color="muted", width=style.CTRL)
