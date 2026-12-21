"""A8, Chapter 9, fig:ytab-border-strips. The three border strips of size 3 of (4, 3, 2, 1).

The program lists the partitions nu inside (4, 3, 2, 1) of size 7. For each it tests whether the skew diagram
lambda/nu is connected and contains no 2 x 2 square. It checks that the border strips are lambda/nu for nu = (2, 2, 2,
1), (4, 1, 1, 1) and (4, 3), and that each of them covers two rows, so its height is 1.
"""

from mhb.figlib import FULL, figure, tint

LAM = (4, 3, 2, 1)


def partitions_inside(lam, n):
    def rec(i, left, cap):
        if i == len(lam):
            return [()] if left == 0 else []
        out = []
        for k in range(min(lam[i], cap, left), -1, -1):
            out += [(k,) + r for r in rec(i + 1, left - k, k)]
        return out
    return [tuple(x for x in nu if x) for nu in rec(0, n, lam[0])]


def skew(lam, nu):
    nu = list(nu) + [0] * (len(lam) - len(nu))
    return {(i, j) for i in range(len(lam)) for j in range(nu[i], lam[i])}


def is_strip(cells):
    start = next(iter(cells))
    seen, todo = {start}, [start]
    while todo:
        i, j = todo.pop()
        for q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if q in cells and q not in seen:
                seen.add(q)
                todo.append(q)
    square = any({(i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)} <= cells for i, j in cells)
    return seen == cells and not square


STRIPS = [nu for nu in partitions_inside(LAM, 7) if is_strip(skew(LAM, nu))]
assert sorted(STRIPS) == sorted([(2, 2, 2, 1), (4, 1, 1, 1), (4, 3)])
assert all(len({i for i, _ in skew(LAM, nu)}) - 1 == 1 for nu in STRIPS)
ORDER = [(2, 2, 2, 1), (4, 1, 1, 1), (4, 3)]

ALT = ("Three copies of the diagram of 4 3 2 1. In each, three boxes along the lower right edge are tinted. In the "
       "first, the last two boxes of row 1 and the last box of row 2; in the second, the last two boxes of row 2 "
       "and the last box of row 3; in the third, the two boxes of row 3 and the box of row 4. Below them are the "
       "partitions that remain: 2 2 2 1, 4 1 1 1 and 4 3.")


@figure("a8-ytab-border-strips", size=(FULL, 1.9), alt=ALT)
def border_strips(c):
    b, gap = 0.36, 1.95
    for k, nu in enumerate(ORDER):
        x0 = k * gap
        cells = skew(LAM, nu)
        for i, r in enumerate(LAM):
            for j in range(r):
                x, y = x0 + j * b, -i * b
                fill = tint("accent", 0.6) if (i, j) in cells else None
                c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)], fill=fill, color="ink", width=0.6)
        c.label((x0 + 2 * b, -4 * b - 0.12), r"\nu = (" + ", ".join(str(a) for a in nu) + ")", pos="below",
                size="small")
