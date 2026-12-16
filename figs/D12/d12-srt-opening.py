"""D12, Chapter 2, fig:srt-opening. Comparisons of four sorting methods on random lists, on logarithmic scales.

For each n in N the program sorts 50 random permutations of n keys (seed 2) and counts the comparisons of insertion
sort (as in D1, alg:insertion-sort), merge sort (D1, alg:merge-sort), heapsort (alg:srt-heapsort) and quicksort with a
random pivot (alg:srt-quicksort), and plots the means. The method: insertion sort is counted from the inversions,
n - 1 + inv(a) minus the number of keys that reach the front, and the program checks this against a direct count for
n <= 200. It checks that the mean of quicksort is within 5 percent of 2(n+1)H_n - 4n for n >= 100, that heapsort stays
below 2n log2 n + 2n, and that the slopes of the four lines between n = 200 and n = 2000 round to 2.0, 1.2, 1.2, 1.2.
"""

import math
import random

from mhb.figlib import FULL, figure, style

N = [10, 20, 50, 100, 200, 500, 1000, 2000]
TRIALS = 50


def insertion_direct(a):
    a, c = list(a), 0
    for i in range(1, len(a)):
        x, j = a[i], i
        while j > 0:
            c += 1
            if a[j - 1] <= x:
                break
            a[j] = a[j - 1]
            j -= 1
        a[j] = x
    return c


def inversions(a):
    if len(a) <= 1:
        return list(a), 0
    m = len(a) // 2
    left, x = inversions(a[:m])
    right, y = inversions(a[m:])
    out, i, j, inv = [], 0, 0, x + y
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
            inv += len(left) - i
    return out + left[i:] + right[j:], inv


def insertion_count(a):
    front = sum(1 for i in range(1, len(a)) if a[i] < min(a[:i])) if len(a) <= 200 else None
    if front is None:
        front, low = 0, a[0]
        for x in a[1:]:
            if x < low:
                front, low = front + 1, x
    return len(a) - 1 + inversions(a)[1] - front


def merge_count(a):
    if len(a) <= 1:
        return list(a), 0
    m = len(a) // 2
    left, x = merge_count(a[:m])
    right, y = merge_count(a[m:])
    out, i, j, c = [], 0, 0, x + y
    while i < len(left) and j < len(right):
        c += 1
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:], c


def sift_down(a, i, n):
    c = 0
    while True:
        l, r, big = 2 * i + 1, 2 * i + 2, i
        if l < n:
            c += 1
            if a[l] > a[big]:
                big = l
        if r < n:
            c += 1
            if a[r] > a[big]:
                big = r
        if big == i:
            return c
        a[i], a[big] = a[big], a[i]
        i = big


def heap_count(a):
    a, c = list(a), 0
    for i in range(len(a) // 2 - 1, -1, -1):
        c += sift_down(a, i, len(a))
    for n in range(len(a) - 1, 0, -1):
        a[0], a[n] = a[n], a[0]
        c += sift_down(a, 0, n)
    assert a == sorted(a)
    return c


def quick_count(a, rnd):
    a, c, stack = list(a), 0, [(0, len(a) - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        k = rnd.randint(lo, hi)
        a[k], a[hi] = a[hi], a[k]
        x, i = a[hi], lo - 1
        for j in range(lo, hi):
            c += 1
            if a[j] <= x:
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i + 1], a[hi] = a[hi], a[i + 1]
        stack += [(lo, i), (i + 2, hi)]
    assert a == sorted(a)
    return c


rnd = random.Random(2)
MEANS = {"insertion": [], "merge": [], "heap": [], "quick": []}
for n in N:
    tot = dict.fromkeys(MEANS, 0)
    for _ in range(TRIALS):
        a = list(range(n))
        rnd.shuffle(a)
        if n <= 200:
            assert insertion_count(a) == insertion_direct(a)
        tot["insertion"] += insertion_count(a)
        tot["merge"] += merge_count(a)[1]
        tot["heap"] += heap_count(a)
        tot["quick"] += quick_count(a, rnd)
    for k in MEANS:
        MEANS[k].append(tot[k] / TRIALS)

for n, q, h in zip(N, MEANS["quick"], MEANS["heap"]):
    H = sum(1 / k for k in range(1, n + 1))
    if n >= 100:
        assert abs(q / (2 * (n + 1) * H - 4 * n) - 1) < 0.05, (n, q)
    assert h < 2 * n * math.log2(n) + 2 * n


def slope(k):
    i, j = N.index(200), N.index(2000)
    return math.log(MEANS[k][j] / MEANS[k][i]) / math.log(N[j] / N[i])


assert [round(slope(k), 1) for k in MEANS] == [2.0, 1.2, 1.2, 1.2], [slope(k) for k in MEANS]
RATIO = {k: MEANS[k][-1] / (2000 * math.log2(2000)) for k in MEANS}

ALT = ("A plot with logarithmic scales on both axes: the length n from 10 to 2000 across, the mean number of "
       "comparisons from 10 to a million upward. The squares of insertion sort rise steeply to about a million. The "
       "points of heapsort, quicksort and merge sort rise along three close lines of slope 1, heapsort highest and "
       "merge sort lowest, about the dashed line n log2 n.")

MARKS = {"insertion": "square", "heap": "triangle", "quick": "circle", "merge": "dot"}
NAMES = {"insertion": "insertion sort", "heap": "heapsort", "quick": "quicksort", "merge": "merge sort"}


def P(n, c):
    return (math.log10(n), math.log10(c))


def mark(c, p, kind):
    x, y = p
    h, v = 0.03, 0.09
    if kind == "square":
        c.polygon([(x - h, y - v), (x + h, y - v), (x + h, y + v), (x - h, y + v)], color="accent",
                  width=style.CTRL, fill="accent")
    elif kind == "triangle":
        c.polygon([(x - h, y - v), (x + h, y - v), (x, y + v)], color="ink", width=style.CTRL, fill="white")
    elif kind == "circle":
        c.point(p, color="ink", hollow=True, r=1.9)
    else:
        c.point(p, color="ink", r=1.7)


@figure("d12-srt-opening", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0.9, 3.4, 0.6, 6.2, xlabel="n", ylabel="", xticks=[1, 2, 3],
           xticklabels=["10", "100", "1000"], yticks=[1, 2, 3, 4, 5, 6],
           yticklabels=["10", "100", "10^3", "10^4", "10^5", "10^6"], origin=(0.9, 0.6), zero="", grid=True)
    ns = [10 ** (0.95 + 0.02 * k) for k in range(124)]
    c.curve([P(n, n * math.log2(n)) for n in ns], color="muted", width=style.CTRL, dash="dashed")
    for k in MEANS:
        pts = [P(n, m) for n, m in zip(N, MEANS[k])]
        c.polyline(pts, color="accent" if k == "insertion" else "ink", width=style.CTRL)
        for p in pts:
            mark(c, p, MARKS[k])
    for r, k in enumerate(["insertion", "heap", "quick", "merge"]):
        p = (1.2, 5.7 - 0.42 * r)
        mark(c, p, MARKS[k])
        c.label((1.27, p[1]), rf"\text{{{NAMES[k]}}}", pos="right", size="footnotesize",
                color="accent" if k == "insertion" else "ink", gap=2)
    y = 5.7 - 0.42 * 4
    c.segment((1.12, y), (1.28, y), color="muted", width=style.CTRL, dash="dashed")
    c.label((1.27, y), r"n \log_2 n", pos="right", size="footnotesize", color="muted", gap=2)
    c.label((0.9, 6.55), r"\text{comparisons}", pos="right", size="footnotesize", gap=3)
