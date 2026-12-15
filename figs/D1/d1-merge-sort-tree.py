"""D1, Chapter 16, fig:merge-sort-tree. Merge sort on the list 5, 2, 4, 7, 1, 3, 8, 6.

The top half shows the splits, from the whole list down to single elements; the bottom half shows the merges, from
single elements back to the sorted list. Thin lines join each list to the lists it is split into or merged from. On the
right of each merge level is the number of comparisons that its merges make on this input. The method: the program
runs merge sort with a counter per level, and checks the counts 4, 5 and 7 (16 in total, at most 8 * 3 = 24 by the
bound of the text and at most 7 per level), and the sorted result.
"""

from mhb.figlib import FULL, figure, style, tint

A0 = [5, 2, 4, 7, 1, 3, 8, 6]


def merge(x, y):
    out, i, j, comps = [], 0, 0, 0
    while i < len(x) and j < len(y):
        comps += 1
        if x[i] <= y[j]:
            out.append(x[i])
            i += 1
        else:
            out.append(y[j])
            j += 1
    return out + x[i:] + y[j:], comps


# The splits, level by level: level 0 is the whole list, level 3 the single elements.
SPLITS = [[A0]]
while len(SPLITS[-1]) < len(A0):
    SPLITS.append([part for p in SPLITS[-1] for part in (p[: len(p) // 2], p[len(p) // 2:])])

# The merges, from the single elements up.
MERGES = [SPLITS[-1]]
COMPS = []
while len(MERGES[-1]) > 1:
    prev, nxt, total = MERGES[-1], [], 0
    for k in range(0, len(prev), 2):
        m, cmp = merge(prev[k], prev[k + 1])
        nxt.append(m)
        total += cmp
    MERGES.append(nxt)
    COMPS.append(total)

assert MERGES[-1] == [sorted(A0)]
assert COMPS == [4, 5, 7] and sum(COMPS) == 16 <= 8 * 3 and all(cmp <= 7 for cmp in COMPS)

ALT = ("A diagram of rows of boxes. At the top the list 5 2 4 7 1 3 8 6 splits into 5 2 4 7 and 1 3 8 6, then into "
       "four pairs, then into eight single elements. Below, the pairs are merged into 2 5, 4 7, 1 3, 6 8 with 4 "
       "comparisons, then into 2 4 5 7 and 1 3 6 8 with 5 comparisons, and at the bottom into 1 2 3 4 5 6 7 8 with "
       "7 comparisons.")

S = 0.27       # the side of a cell
GAP = 0.15     # between two lists of one row
DY = 0.42


def row_lists(c, lists, y, shade, xs_out):
    """Draw a row of lists, centred, and return the centres of the lists."""
    width = sum(len(p) for p in lists) * S + GAP * (len(lists) - 1)
    x = -width / 2
    centres = []
    for p in lists:
        for k, v in enumerate(p):
            c.polygon([(x + k * S, y), (x + (k + 1) * S, y), (x + (k + 1) * S, y + S), (x + k * S, y + S)],
                      color="ink", width=style.CTRL, fill=tint("accent", 0.8) if shade else "white")
            c.label((x + k * S + S / 2, y + S / 2), str(v), pos="center", size="footnotesize")
        centres.append((x + len(p) * S / 2, y))
        x += len(p) * S + GAP
    xs_out.append(width / 2)
    return centres


@figure("d1-merge-sort-tree", size=(FULL, 3.0), alt=ALT)
def merge_tree(c):
    rows = SPLITS + MERGES[1:]
    widths = []
    prev = None
    for r, lists in enumerate(rows):
        y = -r * DY
        merged = r >= len(SPLITS)
        cs = row_lists(c, lists, y, merged, widths)
        if prev is not None:
            if not merged:
                for k, (x, yy) in enumerate(cs):
                    px, py = prev[k // 2]
                    c.segment((px, py), (x, yy + S), color="muted", width=style.CONSTR)
            else:
                for k, (px, py) in enumerate(prev):
                    x, yy = cs[k // 2]
                    c.segment((px, py), (x, yy + S), color="muted", width=style.CONSTR)
        if merged:
            cmp = COMPS[r - len(SPLITS)]
            c.text((1.8, y + S / 2), f"{cmp} comparisons", pos="right", size="footnotesize")
        prev = cs
    c.text((-1.8, -1 * DY + S / 2), "split", pos="left", size="footnotesize", color="muted")
    c.text((-1.8, -(len(SPLITS) + 1) * DY + S / 2), "merge", pos="left", size="footnotesize", color="muted")
