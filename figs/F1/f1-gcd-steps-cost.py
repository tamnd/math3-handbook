"""F1, Chapter 8, fig:gcd-steps-cost. How many divisions Euclid's algorithm makes.

(a) For each pair 1 <= b < a <= 40, the cell (a, b) is shaded by the number of divisions that the algorithm makes on
(a, b): the darker, the more. The darkest cells are pairs of consecutive Fibonacci numbers, marked by dots.
(b) For each n up to 100, the largest number of divisions over the pairs a > b >= 1 with a <= n. It rises by one at
each Fibonacci number 3, 5, 8, 13, 21, 34, 55, 89, as Lame's theorem says. The method: the program runs the
algorithm on all the pairs, finds where the staircase of (b) jumps, and checks that these are the Fibonacci numbers.
"""

from mhb.figlib import FULL, figure


def steps(a, b):
    s = 0
    while b:
        a, b = b, a % b
        s += 1
    return s


N1, N2 = 40, 100
Y = 9.0                            # the vertical scale of (b): one step is Y units
GRID = {(a, b): steps(a, b) for a in range(2, N1 + 1) for b in range(1, a)}
TOP = max(GRID.values())
best, MAX = 0, []
for n in range(1, N2 + 1):
    best = max([best] + [steps(n, b) for b in range(1, n)])
    MAX.append((n, best))
JUMPS = [n for (n, m), (_, m0) in zip(MAX[1:], MAX) if m > m0]
FIB = [1, 2]
while FIB[-1] < N2:
    FIB.append(FIB[-1] + FIB[-2])
assert JUMPS == [2] + [f for f in FIB if 3 <= f <= N2] == [2, 3, 5, 8, 13, 21, 34, 55, 89]
FIBPAIRS = [(FIB[i + 1], FIB[i]) for i in range(len(FIB) - 1) if FIB[i + 1] <= N1]
assert all(GRID[p] == max(GRID[(p[0], b)] for b in range(1, p[0])) for p in FIBPAIRS)
assert TOP == GRID[(34, 21)] == 7

ALT = ("Two panels. The first is a triangle of small squares, one for each pair b < a <= 40, shaded by the number of "
       "steps; dots mark the Fibonacci pairs such as (34, 21), which are the darkest. The second is a staircase for "
       "n up to 100 that rises by one step at 2, 3, 5, 8, 13, 21, 34, 55 and 89, up to 9 divisions.")


@figure("f1-gcd-steps-cost", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def cost(a, b):
    for (x, y), s in GRID.items():
        k = int(8 + 82 * (s - 1) / (TOP - 1))
        a.polygon([(x - 1, y - 1), (x, y - 1), (x, y), (x - 1, y)], fill=f"accent!{k}", color=None)
    for x, y in FIBPAIRS:
        a.point((x - 0.5, y - 0.5), r=1.4)
    a.path([(0, 0), (N1, 0)], color="ink", width=0.5)
    a.path([(0, 0), (0, N1)], color="ink", width=0.5)
    for t in (10, 20, 30, 40):
        a.label((t - 0.5, 0), str(t), pos="below", size="scriptsize", gap=2)
        a.label((0, t - 0.5), str(t), pos="left", size="scriptsize", gap=2)
    a.label((N1 / 2, -3.5), "a", pos="below", size="footnotesize")
    a.label((-4.5, N1 / 2), "b", pos="left", size="footnotesize")
    a.caption = "steps for each pair"
    b.axes(0, N2 + 4, 0, 10.5 * Y, xlabel="n", ylabel="", xticks=[20, 40, 60, 80, 100],
           yticks=[3 * Y, 6 * Y, 9 * Y], yticklabels=["3", "6", "9"])
    pts = []
    for (n, m) in MAX:
        pts += [(n, m * Y), (n + 1, m * Y)]
    b.path(pts, color="accent", width=1.1)
    for n in JUMPS[1:]:
        m = dict(MAX)[n]
        b.point((n, m * Y), r=1.6)
    for n, m in ((89, 9), (55, 8), (34, 7), (21, 6), (13, 5)):
        b.label((n, m * Y), str(n), pos="above left", size="scriptsize", gap=2)
    b.caption = r"most steps with $a \leq n$"
