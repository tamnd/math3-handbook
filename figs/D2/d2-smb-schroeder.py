"""D2, Chapter 7, fig:smb-schroeder. The 22 large Schröder paths of size 3, sorted by the number of flat steps.

The method: the program lists the words in U, D and F (F = a flat step of length 2) of total length 6 whose height
never goes below 0 and ends at 0. It checks that there are r_3 = 22, that 5, 10, 6 and 1 of them have 0, 1, 2 and 3
flat steps, and that r_n from the recurrence r_n = r_(n-1) + sum r_k r_(n-1-k) agrees with the listing for n <= 5.
The flat steps are in series2, the others in series1.
"""

from mhb.figlib import FULL, figure, style


def paths(n):
    out = []

    def go(w, x, h):
        if x == 2 * n:
            if h == 0:
                out.append(w)
            return
        go(w + "U", x + 1, h + 1)
        if h > 0:
            go(w + "D", x + 1, h - 1)
        if x + 2 <= 2 * n:
            go(w + "F", x + 2, h)

    go("", 0, 0)
    return out


r = [1]
for n in range(1, 6):
    r.append(r[-1] + sum(r[k] * r[n - 1 - k] for k in range(n)))
assert [len(paths(n)) for n in range(6)] == r == [1, 2, 6, 22, 90, 394]
P = paths(3)
GROUPS = [sorted(w for w in P if w.count("F") == f) for f in range(4)]
assert [len(g) for g in GROUPS] == [5, 10, 6, 1]
ROWS = [(0, GROUPS[0]), (1, GROUPS[1][:5]), (None, GROUPS[1][5:]), (2, GROUPS[2] + GROUPS[3])]

ALT = ("Twenty-two small paths in four rows. The first row has the five paths with no flat step, the Dyck paths. The "
       "next two rows have the ten paths with one flat step. The last row has the six paths with two flat steps and, "
       "after them, the path of three flat steps. The flat steps are orange and the others blue.")


@figure("d2-smb-schroeder", size=(FULL, 2.2), alt=ALT)
def schroeder(c):
    W, H = 7.4, 4.2
    for row, (f, ws) in enumerate(ROWS):
        y0 = -row * H
        if f is not None:
            c.label((-1.6, y0 + 0.8), rf"{f}", pos="center", size="footnotesize", color="muted")
        for k, w in enumerate(ws):
            x0 = k * W + (0.8 if f == 2 and w.count("F") == 3 else 0.0)
            if f == 2 and w.count("F") == 3:
                c.label((x0 - 0.75, y0 + 0.8), "3", pos="center", size="footnotesize", color="muted")
            c.segment((x0 - 0.1, y0), (x0 + 6.1, y0), color="light", width=style.GRID)
            x, h = 0, 0
            for s in w:
                dx, dh = (2, 0) if s == "F" else (1, 1 if s == "U" else -1)
                c.segment((x0 + x, y0 + h), (x0 + x + dx, y0 + h + dh), color="series2" if s == "F" else "series1",
                          width=style.CURVE)
                x, h = x + dx, h + dh
