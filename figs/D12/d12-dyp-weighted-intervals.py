"""D12, Chapter 8, fig:dyp-weighted-intervals. Eight weighted intervals, p(j) and the chosen set.

The jobs are numbered 1 to 8 by finish time. The program computes p(j), the number of jobs that finish by the start
of job j, and the table OPT(j) = max(OPT(j - 1), v_j + OPT(p(j))). It checks that OPT(8) = 20, that the walk back
chooses the jobs 1, 4, 8, and that a search of all 256 subsets finds no other set of value 20. It also checks that
the earliest finish time and the largest value first each reach only 16. Each job is a row; the columns on the right
give v_j, p(j) and OPT(j).
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

JOBS = [(0, 2, 7), (0, 4, 9), (0, 5, 5), (3, 7, 6), (6, 10, 1), (7, 12, 3), (8, 13, 5), (9, 14, 7)]
N = len(JOBS)
assert all(JOBS[i][1] < JOBS[i + 1][1] for i in range(N - 1))
P = [0] + [sum(1 for i in range(j - 1) if JOBS[i][1] <= JOBS[j - 1][0]) for j in range(1, N + 1)]
OPT = [0] * (N + 1)
for j in range(1, N + 1):
    OPT[j] = max(OPT[j - 1], JOBS[j - 1][2] + OPT[P[j]])
CHOSEN, j = [], N
while j > 0:
    if JOBS[j - 1][2] + OPT[P[j]] >= OPT[j - 1]:
        CHOSEN.append(j)
        j = P[j]
    else:
        j -= 1
CHOSEN.reverse()


def disjoint(s):
    return all(JOBS[a - 1][1] <= JOBS[b - 1][0] or JOBS[b - 1][1] <= JOBS[a - 1][0] for a, b in combinations(s, 2))


def value(s):
    return sum(JOBS[i - 1][2] for i in s)


assert OPT[N] == 20 and CHOSEN == [1, 4, 8] and P[1:] == [0, 0, 0, 1, 3, 4, 4, 4]
assert [s for k in range(N + 1) for s in combinations(range(1, N + 1), k) if disjoint(s) and value(s) == 20] == [(1, 4, 8)]
greedy, last = [], -1
for i in range(1, N + 1):
    if JOBS[i - 1][0] >= last:
        greedy.append(i)
        last = JOBS[i - 1][1]
heavy = []
for i in sorted(range(1, N + 1), key=lambda i: -JOBS[i - 1][2]):
    if disjoint(heavy + [i]):
        heavy.append(i)
assert value(greedy) == 16 and value(heavy) == 16

ALT = ("Eight horizontal bars on a time line from 0 to 14, one per row, numbered 1 to 8 from the top by finish time. "
       "The bars 1, 4 and 8, from 0 to 2, 3 to 7 and 9 to 14, are in the accent colour. Columns on the right give "
       "for each job the value, p(j) and OPT(j): " +
       "; ".join(f"job {j}: {JOBS[j - 1][2]}, {P[j]}, {OPT[j]}" for j in range(1, N + 1)) + ".")

H = 0.34


@figure("d12-dyp-weighted-intervals", size=(FULL, 2.7), alt=ALT)
def weighted(c):
    sx = 0.62
    for t in range(15):
        c.segment((t * sx, 0.25), (t * sx, -N * H - 0.05), color="muted", width=0.25, dash="dotted")
        if t % 2 == 0:
            c.label((t * sx, -N * H - 0.05), str(t), pos="below", size="scriptsize", color="muted")
    cols = {"$v_j$": 15.6, "$p(j)$": 16.9, "OPT$(j)$": 18.4}
    for name, x in cols.items():
        c.text((x * sx, 0.12), name, pos="above", size="footnotesize")
    for j in range(1, N + 1):
        s, f, v = JOBS[j - 1]
        y = -(j - 0.5) * H
        hot = j in CHOSEN
        c.polygon([(s * sx, y - 0.11), (f * sx, y - 0.11), (f * sx, y + 0.11), (s * sx, y + 0.11)],
                  color="accent" if hot else "ink", width=style.CTRL,
                  fill=tint("accent", 0.55) if hot else tint("ink", 0.88))
        c.text((-0.25, y), str(j), pos="left", size="footnotesize")
        c.label((15.6 * sx, y), str(v), pos="center", size="footnotesize")
        c.label((16.9 * sx, y), str(P[j]), pos="center", size="footnotesize")
        c.label((18.4 * sx, y), str(OPT[j]), pos="center", size="footnotesize",
                color="accent" if hot else "ink")
        if P[j] > 0:   # the job p(j) is the last one that ends by the start of j
            c.segment((JOBS[P[j] - 1][1] * sx, -(P[j] - 0.5) * H), (s * sx, y), color="muted", width=0.4,
                      dash="dashed")
