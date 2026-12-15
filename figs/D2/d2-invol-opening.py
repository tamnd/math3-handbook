"""D2, Chapter 1, fig:invol-opening. The fourteen Dyck paths of semilength 4, coloured by their first return.

A Dyck path of semilength n is a word in U = (1, 1) and D = (1, -1) with n letters of each kind whose walk from (0, 0)
never goes below the axis. Its first return is the first time 2k + 2 > 0 at which the walk is back on the axis. The
method: the program lists the 70 words with four letters U and four letters D, keeps the 14 Dyck paths, groups them by
the first return 2, 4, 6 or 8, and checks the group sizes 5, 2, 2, 5 against C_k C_(3 - k). The paths are drawn in two
rows of seven, sorted by the first return, and the point of the first return is a larger dot.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

N = 4
CAT = [1, 1, 2, 5, 14]


def dyck(n):
    out = []
    for ups in combinations(range(2 * n), n):
        w = "".join("U" if i in ups else "D" for i in range(2 * n))
        h, ok = 0, True
        for s in w:
            h += 1 if s == "U" else -1
            ok = ok and h >= 0
        if ok:
            out.append(w)
    return out


def first_return(w):
    h = 0
    for i, s in enumerate(w):
        h += 1 if s == "U" else -1
        if h == 0:
            return i + 1


PATHS = sorted(dyck(N), key=lambda w: (first_return(w), [-ord(s) for s in w]))
assert len(PATHS) == CAT[N]
GROUPS = [sum(first_return(w) == 2 * k + 2 for w in PATHS) for k in range(N)]
assert GROUPS == [CAT[k] * CAT[N - 1 - k] for k in range(N)] == [5, 2, 2, 5]

S, GX, GY = 0.1, 1.05, 0.62
ALT = ("Fourteen small zigzag paths in two rows of seven. Each path has eight steps up or down, starts and ends on a "
       "base line, and never goes below it. The paths are coloured in four colours by the place where they first "
       "come back to the base line, after 2, 4, 6 or 8 steps; there are 5, 2, 2 and 5 paths of the four colours.")


@figure("d2-invol-opening", size=(FULL, 1.3), alt=ALT)
def opening(c):
    for idx, w in enumerate(PATHS):
        x0, y0 = (idx % 7) * GX, -(idx // 7) * GY
        col = f"series{first_return(w) // 2}"
        c.segment((x0 - 0.04, y0), (x0 + 2 * N * S + 0.04, y0), color="muted", width=style.CTRL)
        pts, h = [(x0, y0)], 0
        for i, s in enumerate(w):
            h += 1 if s == "U" else -1
            pts.append((x0 + (i + 1) * S, y0 + h * S))
        c.polyline(pts, color=col, width=style.CURVE)
        r = first_return(w)
        c.point(pts[r], color=col, r=2.2)
