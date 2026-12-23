"""T3, Chapter 5, fig:anpr-counts. The difference pi(x; 8, a) - pi(x)/4 for x up to 100 000 and a = 1, 3, 5, 7.

The program checks at every prime that the differences stay below 40 in absolute value, and that each class has between
2 370 and 2 420 primes at the right end."""

from _anpt import primes
from mhb.figlib import FULL, figure

N, STEP = 100000, 250
LINES = ((1, "series1", "solid"), (3, "series2", "dashed"), (5, "series3", "dotted"), (7, "series4", "dash dot"))
count, total, nxt = {a: 0 for a, _, _ in LINES}, 0, STEP
CURVE = {a: [(0, 0)] for a in count}
for p in primes(N) + [N + 1]:
    while nxt < p and nxt <= N:
        for a in count:
            CURVE[a].append((nxt / 1000, count[a] - total / 4))
        nxt += STEP
    if p > N:
        break
    total += 1
    if p > 2:
        count[p % 8] += 1
    assert max(abs(count[a] - total / 4) for a in count) < 40
assert all(2370 < v < 2420 for v in count.values())
END = {a: CURVE[a][-1][1] for a in count}
ALT = ("Four ragged curves over x from 0 to 100 000, for the classes 1, 3, 5 and 7 modulo 8. The curve of the class 1 is "
       "below the axis almost everywhere. The curves of the other three classes are above it most of the time. "
       "All heights are between -40 and 30.")


@figure("t3-anpr-counts", size=(FULL * 0.95, 2.5), aspect="auto", alt=ALT)
def counts(c):
    c.axes(0, 100, -40, 30, xlabel=r"x", ylabel="", xticks=[20, 40, 60, 80, 100],
           xticklabels=[rf"{k}\,000" for k in (20, 40, 60, 80, 100)], yticks=[-40, -20, 0, 20], origin=(0, -40),
           over=3, zero="")
    c.construction((0, 0), (100, 0))
    for a, color, dash in LINES:
        c.curve(CURVE[a], color=color, dash=dash, width=1.0)
        c.label((100.5, END[a] + {5: -3, 7: 3}.get(a, 0)), str(a), pos="right", size="footnotesize", color=color)


print(count, END)
