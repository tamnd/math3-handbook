"""D1, Chapter 3, fig:pascal-identities. Symmetry and the hockey stick in rows 0 to 7 of Pascal's triangle.

(a) The rows with a dashed mirror axis, and the two entries 15 of row 6 joined across it. (b) The entries binom(j, 2)
for j = 2, ..., 6 on a diagonal, and the entry binom(7, 3) = 35 below the end of the diagonal. The method: the program
builds the rows by Pascal's rule, checks them against math.comb, checks that each row is a palindrome, and checks the
hockey stick sum 1 + 3 + 6 + 10 + 15 = 35 and the identity for all k <= n <= 7.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

N = 7
ROWS = [[1]]
for n in range(1, N + 1):
    prev = ROWS[-1]
    ROWS.append([1] + [prev[k - 1] + prev[k] for k in range(1, n)] + [1])
for n, row in enumerate(ROWS):
    assert row == [comb(n, k) for k in range(n + 1)] and row == row[::-1]
STICK = [(j, 2) for j in range(2, 7)]
assert [ROWS[j][k] for j, k in STICK] == [1, 3, 6, 10, 15] and sum(ROWS[j][2] for j in range(2, 7)) == ROWS[7][3] == 35
for n in range(N):
    for k in range(n + 1):
        assert sum(comb(j, k) for j in range(k, n + 1)) == comb(n + 1, k + 1)

ALT = ("Two copies of Pascal's triangle, rows 0 to 7, the numbers set in a triangle. (a) A dashed vertical line "
       "down the middle, and in row 6 the two entries 15 circled and joined by an arrow across the line. (b) The "
       "entries 1, 3, 6, 10, 15 on a diagonal going down to the left from row 2 are circled and joined by a thick "
       "line, which turns at the end to the boxed entry 35 in row 7.")

DX, DY = 0.36, 0.3


def at(n, k):
    return ((k - n / 2) * DX, -n * DY)


def rows(c, color=lambda n, k: "ink"):
    for n, row in enumerate(ROWS):
        for k, x in enumerate(row):
            c.label(at(n, k), str(x), pos="center", size="footnotesize", color=color(n, k))


@figure("d1-pascal-identities", size=(FULL, 2.4), panels=2, alt=ALT)
def identities(a, b):
    ys = [0.25] + [y for n in range(0, N + 1, 2) for y in (-n * DY + 0.09, -n * DY - 0.09)] + [-N * DY - 0.2]
    for y0, y1 in zip(ys[::2], ys[1::2]):          # the axis, with gaps at the middle entries of even rows
        a.segment((0, y0), (0, y1), color="muted", width=0.5, dash="dashed")
    for k in (2, 4):
        a.circle(at(6, k), 0.14, color="accent", width=0.8, fill=tint("accent", 0.85))
    a.path([(at(6, 2)[0] + 0.06, -6 * DY + 0.14), (0, -6 * DY + 0.24), (at(6, 4)[0] - 0.06, -6 * DY + 0.14)], color="accent", width=0.6, arrow="<->", smooth=True)
    rows(a, lambda n, k: "accent" if n == 6 and k in (2, 4) else "ink")
    a.caption = r"symmetry: $\binom{6}{2} = \binom{6}{4}$"
    pts = [at(j, k) for j, k in STICK]
    b.path(pts + [at(7, 3)], color="accent", width=4.0, opacity=0.3)
    for p in pts:
        b.circle(p, 0.14, color="accent", width=0.8, fill=tint("accent", 0.85))
    x, y = at(7, 3)
    b.rounded_rect(x - 0.17, y - 0.12, x + 0.17, y + 0.12, 0.04, color="accent", fill=tint("accent", 0.7))
    rows(b, lambda n, k: "accent" if (n, k) in STICK or (n, k) == (7, 3) else "ink")
    b.caption = r"the hockey stick: $1 + 3 + 6 + 10 + 15 = 35$"
