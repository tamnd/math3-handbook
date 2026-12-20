"""T4, Chapter 6, fig:ecff-hasse-interval.

For p = 101: the number of pairs (a, b) in F_101^2 with 4a^3 + 27b^2 != 0 for which y^2 = x^3 + ax + b has N points,
for each of the 41 integers N in the Hasse interval [82, 122]. The program counts all 10 100 curves with the
Legendre symbol, checks that every count lies in the interval and every bar is positive, and that N = 102 (the
supersingular curves, a_p = 0) occurs 700 times.
"""

from mhb.figlib import FULL, figure

PR = 101
SQ = [0] * PR
for y in range(PR):
    SQ[y * y % PR] += 1
CUBE = [x ** 3 % PR for x in range(PR)]
FREQ = {}
for a in range(PR):
    for b in range(PR):
        if (4 * a ** 3 + 27 * b * b) % PR == 0:
            continue
        n = 1 + sum(SQ[(CUBE[x] + a * x + b) % PR] for x in range(PR))
        FREQ[n] = FREQ.get(n, 0) + 1
assert sum(FREQ.values()) == 10100
assert set(FREQ) == set(range(82, 123)) and all(v > 0 for v in FREQ.values())
assert FREQ[102] == 700 and max(FREQ.values()) == 700
assert all(FREQ[n] == FREQ[204 - n] for n in FREQ) and min(FREQ.values()) == 25
assert sorted(FREQ.values())[-2] == 600
TOP = max(FREQ.values())

ALT = ("A bar chart over N = 82 to 122 with 41 bars. The heights jump up and down between 25 and 600, "
       "lowest at the two ends and symmetric about the middle. The bar at N = 102, the middle of the interval, "
       "is in a second colour and is the tallest, at 700.")


@figure("t4-ecff-hasse-interval", size=(FULL * 0.9, 2.3), aspect="auto", alt=ALT)
def hasse_interval(c):
    c.view(76, 127, -95, 830)
    c.axes(80, 124, 0, 760, xlabel="N", ylabel="", xticks=[82, 92, 102, 112, 122], yticks=[200, 400, 600],
           origin=(80, 0), over=0.5, zero="")
    for n, v in sorted(FREQ.items()):
        col = "series2" if n == 102 else "series1"
        c.region([(n - 0.4, 0), (n + 0.4, 0), (n + 0.4, v), (n - 0.4, v)], color=col, k=0.55, edge=col, width=0.4)
    c.label((102, TOP), "700", pos="above", color="series2", size="small")
