"""D11, Chapter 11, fig:cons-japanese. The Japanese triangle of IMO 2023, Problem 5, for n = 7.

Left: row 2^t + s, for 0 <= s < 2^t, has its red circle (a filled dot) in place 2s + 1. The rows 1, 2 to 3, and 4
to 7 form three groups, and a ninja path meets at most one red circle in each group. A best path (heavy) meets 3; dashed lines mark the groups.
Right: the same triangle with f in each circle, the largest number of red circles on a ninja path from the top to
that circle. Each f is the larger f of the two circles above, plus 1 when the circle is red. The method: the program
builds the triangle, computes f row by row, checks that the largest f in the last row is 3 = floor(log2 7) + 1 for
this triangle and for the triangles of all sizes up to 64, and traces a best path back from the bottom.
"""

from mhb.figlib import FULL, figure

N = 7


def reds(n):
    out = []
    for r in range(1, n + 1):
        t = r.bit_length() - 1
        out.append(2 * (r - 2 ** t) + 1)
    return out


def table(n, red):
    f = [[1 if red[0] == 1 else 0]]
    for r in range(2, n + 1):
        prev = f[-1]
        row = []
        for j in range(1, r + 1):
            up = max(prev[j - 2] if j >= 2 else -1, prev[j - 1] if j <= r - 1 else -1)
            row.append(up + (red[r - 1] == j))
        f.append(row)
    return f


for n in range(1, 65):
    rd = reds(n)
    assert all(1 <= rd[r - 1] <= r for r in range(1, n + 1))
    assert max(table(n, rd)[-1]) == n.bit_length()

RED = reds(N)
assert RED == [1, 1, 3, 1, 3, 5, 7]
F = table(N, RED)
assert max(F[-1]) == 3

# trace a best path back from the bottom
j = N
PATH = [(N, j)]
for r in range(N, 1, -1):
    need = F[r - 1][j - 1] - (RED[r - 1] == j)
    j = j - 1 if j >= 2 and F[r - 2][j - 2] == need else j
    assert 1 <= j <= r - 1 and F[r - 2][j - 1] == need
    PATH.append((r - 1, j))
PATH.reverse()
assert sum(RED[r - 1] == j for r, j in PATH) == 3


def pos(r, j):
    return (j - (r + 1) / 2, -r * 0.8)


ALT = ("Two triangles of circles with seven rows, one to seven circles per row. Left: in each row one circle is a "
       "filled dot: places 1; 1; 3; 1; 3; 5; 7 from the left. A heavy path goes down from the top and passes through "
       "three filled dots. Dashed lines cut the rows into groups 1, 2 to 3, and 4 to 7. Right: the same triangle "
       "with a number in each circle, from 0 to 3; the bottom row is all 3.")


@figure("d11-cons-japanese", size=(FULL, 2.6), panels=2, alt=ALT)
def japanese(left, right):
    for a, b in zip(PATH, PATH[1:]):
        left.segment(pos(*a), pos(*b), color="ink", width=1.6)
    for r in range(1, N + 1):
        for j in range(1, r + 1):
            p = pos(r, j)
            if RED[r - 1] == j:
                left.point(p, r=4.2, color="ink")
            else:
                left.circle(p, 0.2, color="ink", width=0.6, fill="white")
            right.circle(p, 0.26, color="ink", width=0.6)
            right.label(p, str(F[r - 1][j - 1]), pos="center", size="scriptsize")
    for r in (1, 3):
        y = (pos(r, 1)[1] + pos(r + 1, 1)[1]) / 2
        left.segment((-(N + 1) / 2 + 0.3, y), ((N + 1) / 2 - 0.3, y), color="muted", width=0.5, dash="dashed")
