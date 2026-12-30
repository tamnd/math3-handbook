"""D13, Chapter 9, fig:glt-levels. The Whitney numbers of L(M(K6)), which is the partition lattice of a 6-set: W_k is
the number of partitions with 6 - k blocks, and |w_k| is the size of the coefficient of t^(5-k) in
chi(Pi_6, t) = (t - 1)(t - 2)(t - 3)(t - 4)(t - 5). Computed below: W_k by listing all 203 partitions, and w_k by
multiplying out the product."""

from mhb.figlib import figure

N = 6


def partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


PARTS = list(partitions(list(range(N))))
assert len(PARTS) == 203
W = [sum(1 for p in PARTS if len(p) == N - k) for k in range(N)]

poly = [1]
for a in range(1, N):
    poly = [x - a * y for x, y in zip(poly + [0], [0] + poly)]
w = [abs(x) for x in poly]
assert W == [1, 15, 65, 90, 31, 1] and w == [1, 15, 85, 225, 274, 120]
assert all(w[k] ** 2 >= w[k - 1] * w[k + 1] for k in range(1, N - 1))

ALT = ("Two bar charts for the partition lattice of a 6-set, the lattice of flats of K6. Left: the numbers W_k of "
       "elements of rank k, for k = 0 to 5: 1, 15, 65, 90, 31, 1. Right: the sizes of the coefficients, |w_k|, "
       "for k = 0 to 5: 1, 15, 85, 225, 274, 120. The left bars rise and fall with the peak at k = 3; the right bars "
       "rise to a peak at k = 4.")


@figure("d13-glt-levels", size=(5.3, 1.9), aspect="equal", alt=ALT)
def levels(c):
    for ox, vals, name in [(0.0, W, "W_k"), (3.2, w, r"\lvert w_k \rvert")]:
        top = max(vals)
        c.segment((ox - 0.1, 0), (ox + 2.4, 0), color="ink", width=0.6)
        for k, v in enumerate(vals):
            x = ox + 0.4 * k + 0.1
            h = 1.3 * v / top
            c.region([(x, 0), (x + 0.22, 0), (x + 0.22, h), (x, h)], color="accent", edge="ink", width=0.5)
            c.label((x + 0.11, h), str(v), pos="above", size="scriptsize")
            c.label((x + 0.11, 0), str(k), pos="below", size="scriptsize")
        c.label((ox + 1.15, 1.75), name, pos="center")
