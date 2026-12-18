"""N10, Chapter 9, fig:hors-nested. The nested rectangles of the coding of thm:hors-horseshoe-conjugacy. (a) The four
boxes of the points with f^k(p) in V_{s_k} for k = -1, 0, labelled by s_0 below and s_{-1} on the left. (b) The 16
boxes for k = -2, ..., 1, labelled by s_0 s_1 below and s_{-2} s_{-1} on the left, inside the boxes of (a).

The x-interval of a box is the interval of the tent map T of slope 3 with the itinerary s_0 s_1 ..., and its
y-interval the one with the itinerary s_{-1} s_{-2} .... The program checks, on a grid of 200 x 200 points, that a
point has a code of length 2 (or 4) exactly when it lies in one of the boxes, and that the code is the label.
"""

from n10hors import code, tent_interval, words, wstr

from mhb.figlib import FULL, figure, style

LEVEL = {}
for n in (1, 2):
    LEVEL[n] = []
    for back in words(n):
        for fwd in words(n):
            xs, ys = tent_interval(fwd), tent_interval(list(reversed(back)))
            LEVEL[n].append((xs, ys, back, fwd))
            assert abs(xs[1] - xs[0] - 3.0 ** -n) < 1e-12
for n in (1, 2):
    for i in range(200):
        for j in range(200):
            p = ((i + 0.5) / 200, (j + 0.5) / 200)
            c = code(p, n)
            hits = [(b, f) for xs, ys, b, f in LEVEL[n] if xs[0] <= p[0] <= xs[1] and ys[0] <= p[1] <= ys[1]]
            assert (c is not None) == (len(hits) == 1)
            if c:
                assert c == hits[0][0] + hits[0][1]


def rect(xs, ys):
    return [(xs[0], ys[0]), (xs[1], ys[0]), (xs[1], ys[1]), (xs[0], ys[1])]


ALT = ("Two panels, each a square. Left: four shaded boxes in the corners, with 0 and 1 written below the two "
       "columns and 0 and 1 on the left of the two rows. Right: sixteen smaller shaded boxes, four inside each box "
       "of the left panel, with 00, 01, 11, 10 written below the columns from left to right and 00, 10, 11, 01 on "
       "the left of the rows from bottom to top.")


@figure("n10-hors-nested", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def nested(a, b):
    for cv, n in ((a, 1), (b, 2)):
        cv.view(-0.32, 1.05, -0.22, 1.05)
        cv.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR, closed=True)
        for xs, ys, back, fwd in LEVEL[1]:
            cv.region(rect(xs, ys), k=0.8 if n == 2 else 0.55, edge="ink" if n == 1 else "muted",
                      width=style.CONSTR)
        if n == 2:
            for xs, ys, back, fwd in LEVEL[2]:
                cv.region(rect(xs, ys), k=0.45, edge="ink", width=style.CONSTR)
        cols = {tuple(f): xs for xs, ys, bk, f in LEVEL[n]}
        rows = {tuple(bk): ys for xs, ys, bk, f in LEVEL[n]}
        for f, xs in cols.items():
            cv.label(((xs[0] + xs[1]) / 2, -0.02), wstr(f), pos="below", size="scriptsize")
        for bk, ys in rows.items():
            cv.label((-0.02, (ys[0] + ys[1]) / 2), wstr(bk), pos="left", size="scriptsize")
    a.caption = r"$s_{-1}$ and $s_0$"
    b.caption = r"$s_{-2} s_{-1}$ and $s_0 s_1$"
