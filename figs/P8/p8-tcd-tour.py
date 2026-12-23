"""P8, Chapter 4, fig:tcd-tour. A short tour of 200 random points, and the lengths of short tours for four sizes.

The search starts with the tour that always goes to the nearest new point. It reverses parts of the tour, and moves
parts of at most three points, as long as this makes the tour shorter. Panel (a) draws the result for 200 points.
Panel (b) has 40 random sets for each N, with the bounds sqrt(N)/2 for the mean and 2 sqrt(N) for each set. The program
checks the lengths against these bounds and the numbers that the text gives.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

SIZES = (25, 50, 100, 200)
SETS = 40


def total(d, t):
    return d[t, np.roll(t, -1)].sum()


def search(pts):
    n = len(pts)
    d = np.linalg.norm(pts[:, None] - pts[None], axis=2)
    left, t = set(range(1, n)), [0]
    while left:
        t.append(min(left, key=lambda j: d[t[-1], j]))
        left.remove(t[-1])
    t = np.array(t)
    while True:
        while True:
            u = np.roll(t, -1)
            step = d[t, u]
            gain = step[:, None] + step[None] - d[np.ix_(t, t)] - d[np.ix_(u, u)]
            np.fill_diagonal(gain, 0)
            i, j = sorted(divmod(int(gain.argmax()), n))
            if gain[i, j] < 1e-10:
                break
            t[i + 1 : j + 1] = t[i + 1 : j + 1][::-1].copy()
        moved = False
        for size in (1, 2, 3):
            for i in range(n):
                t = np.roll(t, -1)
                part, rest = t[:size], t[size:]
                a, b = part[0], part[-1]
                save = d[rest[-1], a] + d[b, rest[0]] - d[rest[-1], rest[0]]
                open_ = d[rest[:-1], rest[1:]]
                same = d[rest[:-1], a] + d[b, rest[1:]] - open_
                turn = d[rest[:-1], b] + d[a, rest[1:]] - open_
                k, l = int(same.argmin()), int(turn.argmin())
                if min(same[k], turn[l]) < save - 1e-10:
                    if turn[l] < same[k]:
                        part, k = part[::-1], l
                    t = np.concatenate([rest[: k + 1], part, rest[k + 1 :]])
                    moved = True
        if not moved:
            return t, total(d, t)


rng = np.random.default_rng(1)
SHOW = rng.random((200, 2))
TOUR, SHOWN = search(SHOW)
assert sorted(TOUR) == list(range(200))
LEN = {n: np.array([search(rng.random((n, 2)))[1] for _ in range(SETS)]) for n in SIZES}
for n in SIZES:
    assert LEN[n].max() <= 2 * math.sqrt(n) and LEN[n].mean() >= math.sqrt(n) / 2
assert math.isclose(SHOWN, 10.77, abs_tol=5e-3)
assert math.isclose(np.median(LEN[25]), 4.28, abs_tol=5e-3) and math.isclose(np.median(LEN[200]), 11.02, abs_tol=5e-3)
assert all(0.24 < v.std() < 0.35 for v in LEN.values())

ALT = ("Two panels. (a) A closed polygon through 200 dots in a square, with no crossing. (b) Columns of dots for N = 25, "
       "50, 100 and 200. The columns have about the same small height, and they rise from about 4 to about 11. They are "
       "between two dashed root curves.")


@figure("p8-tcd-tour", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1.6), alt=ALT)
def tour(a, b):
    a.view(-0.02, 1.02, -0.02, 1.02)
    for p, q in (((0, 0), (1, 0)), ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 1))):
        a.segment(p, q, color="muted", width=0.5)
    a.curve([tuple(SHOW[i]) for i in TOUR] + [tuple(SHOW[TOUR[0]])], color="accent", width=0.8)
    for p in SHOW:
        a.point(tuple(p), color="ink", r=0.7)
    b.axes(0, 215, 0, 30, xlabel="N", ylabel="", xticks=[50, 100, 200], yticks=[10, 20], origin=(0, 0), over=0.04)
    xs = np.linspace(0, 210, 141)
    for c in (0.5, 2):
        b.curve([(x, c * math.sqrt(x)) for x in xs], color="ink", width=0.8, dash="dashed")
    for n in SIZES:
        for v in LEN[n]:
            b.point((n, v), color="accent", r=0.8)
    a.caption = "a tour, $N = 200$"
    b.caption = "the lengths"
