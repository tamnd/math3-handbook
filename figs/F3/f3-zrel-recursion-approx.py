"""F3, Chapter 2, fig:zrel-recursion-approx. The approximations f_0, f_1, f_2, f_3 to the function f with f(0) = 1
and f(n + 1) = 2 f(n): f_k is the set of the pairs (i, 2^i) with i <= k, so f_0 is a subset of f_1, and so on, and
the union of all f_k is f.

The program computes each f_k from the recursion, checks that each is a subset of the next and that each is a
function on {0, ..., k}.
"""

from mhb.figlib import FULL, figure, tint

K = 4


def approx(k):
    f, x = set(), 1
    for i in range(k + 1):
        f.add((i, x))
        x = 2 * x
    return f


FK = [approx(k) for k in range(K)]
assert all(FK[k] < FK[k + 1] for k in range(K - 1))
assert all(sorted(u for u, _ in FK[k]) == list(range(k + 1)) for k in range(K))

W, H = 1.1, 0.42
ALT = ("A staircase of rows. Row f_0 has one box with the pair (0, 1). Row f_1 has the boxes (0, 1) and (1, 2). Row f_2 "
       "adds (2, 4), and row f_3 adds (3, 8). The last row, f, has the boxes (0, 1), (1, 2), (2, 4), (3, 8), (4, 16) "
       "and dots for the rest, shaded in the accent colour. Each row holds the row above it, and the last row is the "
       "union of all rows.")


@figure("f3-zrel-recursion-approx", size=(FULL * 0.85, 1.75), alt=ALT)
def recursion_approx(c):
    rows = [(f"f_{k}", sorted(FK[k])) for k in range(K)] + [("f", sorted(approx(K)))]
    for r, (name, pairs) in enumerate(rows):
        y = -r * (H + 0.12)
        last = r == len(rows) - 1
        c.label((-0.15, y + H / 2), name, pos="left", color="accent" if last else "ink")
        for (i, v) in pairs:
            x = i * (W + 0.08)
            c.rounded_rect(x, y, x + W, y + H, 0.05, color="accent" if last else "ink", width=0.5,
                           fill=tint("accent", 0.8) if last else None)
            c.label((x + W / 2, y + H / 2), f"({i}, {v})", pos="center", size="small")
        if last:
            c.text((K * (W + 0.08) + W + 0.4, y + H / 2), r"$\cdots$")
