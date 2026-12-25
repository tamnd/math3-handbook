"""D14, Chapter 5, fig:bppr-gabber-galil. The eight neighbours of the vertex (4, 2) in the graph on pairs modulo 13."""

from mhb.figlib import figure

N, X, Y = 13, 4, 2
ROW = [2 * Y, 2 * Y + 1, -2 * Y, -2 * Y - 1]
COLUMN = [2 * X, 2 * X + 1, -2 * X, -2 * X - 1]
assert sorted((X + k) % N for k in ROW) == [0, 8, 9, 12]
assert sorted((Y + k) % N for k in COLUMN) == [6, 7, 10, 11]

ALT = ("A square of thirteen by thirteen small points. From the point with x = 4 and y = 2 arcs go in its row to"
       " x = 8 and x = 9 at the right and to x = 0 at the left. In its column arcs go up to y = 10 and y = 11. "
       "Three dashed lines leave the square, one at the left and two at the bottom, and come back on the "
       "opposite side to x = 12, y = 7 and y = 6.")


def bow(p, q, bend, n=30):
    (x0, y0), (x1, y1) = p, q
    size = abs(x1 - x0) + abs(y1 - y0)
    ux, uy = -(y1 - y0) / size, (x1 - x0) / size
    return [(x0 + (x1 - x0) * s / n + ux * bend * 4 * s / n * (1 - s / n),
             y0 + (y1 - y0) * s / n + uy * bend * 4 * s / n * (1 - s / n)) for s in range(n + 1)]


@figure("d14-bppr-gabber-galil", size=(3.2, 2.9), alt=ALT)
def gabber_galil(c):
    lo, hi = -0.7, N - 0.3
    c.polygon([(lo, lo), (hi, lo), (hi, hi), (lo, hi)], width=0.5)
    c.scatter([(x, y) for x in range(N) for y in range(N)], color="muted", r=0.6)
    for ks, place in ((ROW, lambda t, o: (t, Y + o)), (COLUMN, lambda t, o: (X + o, t))):
        start = X if ks is ROW else Y
        for k in ks:
            end = start + k
            bend = 0.45 + 0.11 * abs(k)
            if 0 <= end < N:
                side = bend if k > 0 else -bend
                if ks is COLUMN:
                    side = -side if k == ks[0] else side
                elif k == ks[1]:
                    side = -side
                c.path(bow(place(start, 0), place(end, 0), side), color="accent", width=1.0, arrow="->")
            else:                                          # over the border: out below or left, in from the other side
                o = 0.32 if k == ks[2] else -0.32
                c.path([place(start, 0), place(start - 0.5, o), place(lo, o)], color="accent", width=0.9, dash="dashed")
                c.path([place(hi, o), place(end + N + 0.5, o), place(end + N, 0)], color="accent", width=0.9,
                       dash="dashed", arrow="->")
    for k in ROW:
        c.point(((X + k) % N, Y), r=2.0)
    for k in COLUMN:
        c.point((X, (Y + k) % N), r=2.0)
    c.point((X, Y), color="accent", r=2.8)
    for k in (0, 4, 8, 9, 12):
        c.label((k, lo), str(k), pos="below", size="footnotesize", gap=3)
    for k in (2, 6, 7, 10, 11):
        c.label((lo, k), str(k), pos="left", size="footnotesize", gap=3)
