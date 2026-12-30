"""A14, Chapter 5, fig:ogh-opening. Left: the points (a, b) of Z x Z with -1 <= a <= 2 and -2 <= b <= 3, with the
points (0, n), n >= 1, in color and the point (1, 0) marked. Right: the same points on a line in the lexicographic
order, (0, 1) < (0, 2) < (0, 3) < ... < (1, 0) < (1, 1). Checked by the asserts: the order of the listed points is
the lexicographic order, and each (0, n) with n <= 3 lies below (1, 0)."""

from mhb.figlib import figure

PTS = [(a, b) for a in range(-1, 3) for b in range(-2, 4)]
CHAIN = [(0, 0), (0, 1), (0, 2), (0, 3), None, (1, 0), (1, 1)]
LISTED = [p for p in CHAIN if p is not None]
assert LISTED == sorted(LISTED)
assert all((0, n) < (1, 0) for n in range(1, 4))

ALT = ("Left: a grid of integer points; the points on the vertical axis above the origin are in color, and the point "
       "(1, 0) is labelled. Right: a horizontal line with the points (0, 0), (0, 1), (0, 2), (0, 3), dots, then "
       "(1, 0) and (1, 1), in increasing order.")


@figure("a14-ogh-opening", size=(4.6, 1.9), panels=2, cols=2, alt=ALT)
def opening(c1, c2):
    c1.segment((-1.1, 0), (1.9, 0), color="muted", width=0.4)
    c1.segment((0, -1.25), (0, 1.75), color="muted", width=0.4)
    for p in PTS:
        hot = p[0] == 0 and p[1] >= 1
        c1.point((p[0] * 0.8, p[1] * 0.5), r=1.5 if hot else 1.0, color="accent" if hot else "ink")
    c1.point((0.8, 0), "(1, 0)", pos="below right", r=1.9, size="scriptsize", halo=True)
    c1.label((0, 1.5), r"(0, n)", pos="right", color="accent", size="scriptsize", halo=True)
    c2.segment((0, 0), (6.2, 0), color="ink", width=0.5)
    for k, p in enumerate(CHAIN):
        x = k * 1.0
        if p is None:
            c2.label((x, 0), r"\cdots", pos="above", size="scriptsize")
            continue
        hot = p[0] == 0 and p[1] >= 1
        c2.point((x, 0), r=1.6, color="accent" if hot else "ink")
        c2.label((x, 0), f"({p[0]}, {p[1]})", pos="below" if k % 2 == 0 else "above", size="scriptsize")
