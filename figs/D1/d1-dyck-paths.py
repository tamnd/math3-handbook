"""D1, Chapter 7, fig:gf-dyck. The five Dyck paths of length 6.

A Dyck path takes steps up (1, 1) and down (1, -1) from (0, 0) to (2n, 0) and never goes below the axis. Under each
path is its word in U and D. The method: the program lists all words of length 6 with three letters U and three
letters D, keeps those whose every prefix has at least as many U as D, checks that there are 5 of them, and checks
the counts 1, 1, 2, 5, 14, 42 for n = 0 to 5 in the same way.
"""

from itertools import combinations

from mhb.figlib import WIDE, figure, style


def dyck(n):
    out = []
    for ups in combinations(range(2 * n), n):
        w = ["U" if i in ups else "D" for i in range(2 * n)]
        h, ok = 0, True
        for s in w:
            h += 1 if s == "U" else -1
            ok = ok and h >= 0
        if ok:
            out.append("".join(w))
    return out


assert [len(dyck(n)) for n in range(6)] == [1, 1, 2, 5, 14, 42]
PATHS = sorted(dyck(3), reverse=True)

S, GAP = 0.22, 1.62
ALT = ("Five zigzag paths side by side. Each starts and ends on a base line, uses six steps up or "
       "down, and never goes below the base line. The words under them are UUUDDD, UUDUDD, UUDDUD, UDUUDD and "
       "UDUDUD.")


@figure("d1-dyck-paths", size=(WIDE, 1.15), alt=ALT)
def dyck_paths(c):
    for k, w in enumerate(PATHS):
        x0 = k * GAP
        c.segment((x0 - 0.05, 0), (x0 + 6 * S + 0.05, 0), color="muted", width=style.CTRL)
        pts, h = [(x0, 0)], 0
        for i, s in enumerate(w):
            h += 1 if s == "U" else -1
            pts.append((x0 + (i + 1) * S, h * S))
        c.polyline(pts, color="accent", width=style.VECTOR)
        for p in pts:
            c.point(p, color="accent", r=1.4)
        c.text((x0 + 3 * S, -0.16), w, pos="center", size="footnotesize")
