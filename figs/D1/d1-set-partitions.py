"""D1, Chapter 8, fig:ptn-set-partitions. The fifteen partitions of {1, 2, 3, 4}, by their number of blocks.

Each partition is drawn on four points at the corners of a square, 1 top left, 2 top right, 3 bottom right and 4
bottom left; the points of one block are joined. The method: the program lists the set partitions of [n] by placing
each element into an old block or a new one, checks that there are 1, 1, 2, 5, 15, 52 of them for n = 0 to 5, and
that the counts by blocks for n = 4 are S(4, k) = 1, 7, 6, 1.
"""

from mhb.figlib import FULL, figure, style, tint


def set_partitions(n):
    if n == 0:
        return [[]]
    out = []
    for q in set_partitions(n - 1):
        for i in range(len(q)):
            out.append(q[:i] + [q[i] + [n]] + q[i + 1:])
        out.append(q + [[n]])
    return out


assert [len(set_partitions(n)) for n in range(6)] == [1, 1, 2, 5, 15, 52]
ALL = set_partitions(4)
ROWS = [sorted((q for q in ALL if len(q) == k), key=lambda q: sorted(map(sorted, q))) for k in range(1, 5)]
assert [len(r) for r in ROWS] == [1, 7, 6, 1]

D = 0.22                   # the side of the square of points
STEP = 0.66                # the distance between two partitions in a row
ROW = 0.62                 # the distance between two rows
CORNER = {1: (0, D), 2: (D, D), 3: (D, 0), 4: (0, 0)}
ALT = ("Four rows of small squares of four points, 1 top left, 2 top right, 3 bottom right and 4 bottom left. Points "
       "of one block are joined by lines and shaded. Row 1, one block: one picture with all four points joined. Row 2, "
       "two blocks: seven pictures. Row 3, three blocks: six pictures with one pair joined. Row 4, four blocks: one "
       "picture with no lines. Under each picture its blocks are written, as 13|24.")


def name(q):
    return "|".join("".join(map(str, sorted(b))) for b in sorted(map(sorted, q)))


@figure("d1-set-partitions", size=(FULL, 2.6), alt=ALT)
def set_parts(c):
    for r, row in enumerate(ROWS):
        y = -r * ROW
        k = r + 1
        c.label((0.0, y + D / 2), rf"k = {k}", pos="right", size="small")
        for j, q in enumerate(row):
            x = 0.75 + j * STEP
            for b in q:
                pts = [(x + CORNER[e][0], y + CORNER[e][1]) for e in sorted(b)]
                if len(b) >= 3:
                    c.polygon(pts, color="accent", width=style.VECTOR, fill=tint("accent", 0.8))
                elif len(b) == 2:
                    c.segment(pts[0], pts[1], color="accent", width=style.CURVE)
            for e, (dx, dy) in CORNER.items():
                c.point((x + dx, y + dy), r=1.4)
            c.text((x + D / 2, y - 0.13), name(q), pos="center", size="scriptsize")
