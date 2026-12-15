"""D1, Chapter 6, fig:rec-dominoes. All the tilings of a strip of 2 by n cells with dominoes, for n = 1 to 4.

Row n shows the tilings of the strip with n columns: 1, 2, 3 and 5 of them. An upright domino is drawn in a darker
tint than a flat one. The method: the program lists the tilings by a search that always covers the first empty cell
(top row first), which does not use the recurrence, and checks that the counts are the Fibonacci numbers F_{n+1}.
It then checks that the tilings that start with an upright domino number F_n, and the others F_{n-1}.
"""

from mhb.figlib import WIDE, figure, style, tint


def tilings(n):
    """All tilings of the 2 by n strip, as lists of dominoes ((r, c), (r2, c2))."""
    out = []

    def go(full, dom):
        free = [(r, c) for c in range(n) for r in range(2) if (r, c) not in full]
        if not free:
            out.append(sorted(dom))
            return
        r, c = free[0]
        for q in ((r + 1, c), (r, c + 1)):
            if q[0] < 2 and q[1] < n and q not in full:
                go(full | {(r, c), q}, dom + [((r, c), q)])

    go(frozenset(), [])
    return out


F = [0, 1, 1, 2, 3, 5, 8]
T = {n: tilings(n) for n in range(1, 5)}
for n in range(1, 5):
    assert len(T[n]) == F[n + 1]
    up = [t for t in T[n] if ((0, 0), (1, 0)) in t]
    assert len(up) == F[n] and len(T[n]) - len(up) == F[n - 1]

CELL, GAP, ROW = 0.2, 0.25, 0.62

ALT = ("Four rows of strips two cells high. Row 1 has one strip of width 1 with one upright domino. Row 2 has two "
       "strips of width 2, row 3 three strips of width 3, and row 4 five strips of width 4, each cut into dominoes "
       "in a different way.")


@figure("d1-domino-tilings", size=(WIDE, 2.2), alt=ALT)
def dominoes(c):
    for n in range(1, 5):
        y0 = -(n - 1) * ROW
        c.label((-0.12, y0 + CELL), rf"n = {n}", pos="left", size="footnotesize")
        for k, t in enumerate(T[n]):
            x0 = k * (4 * CELL + GAP)
            for (r, cc), (r2, c2) in t:
                xa, xb = x0 + cc * CELL, x0 + (c2 + 1) * CELL
                ya, yb = y0 + (1 - max(r, r2)) * CELL, y0 + (2 - r) * CELL
                upright = cc == c2
                c.rounded_rect(xa + 0.012, ya + 0.012, xb - 0.012, yb - 0.012, 0.025, color="ink", width=style.CTRL,
                               fill=tint("accent", 0.55 if upright else 0.85))
        c.label((5 * (4 * CELL + GAP) - 0.05, y0 + CELL), rf"{len(T[n])}", pos="right", size="footnotesize")
