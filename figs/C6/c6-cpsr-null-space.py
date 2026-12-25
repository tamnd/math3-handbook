"""C6, Chapter 10, fig:cpsr-null-space. The matrix (1 2) and two vectors with one entry that is not 0.

The null space holds the multiples of (2, -1). The program checks on a fine grid that the solutions of z_1 + 2 z_2 = 2
have a 1-norm larger than 1 except (0, 1), and that (0, 1) has a smaller 1-norm than (2, 0) with the same data.
"""

from mhb.figlib import FULL, figure

LINE = [(2 - 2 * s / 1000, s / 1000) for s in range(-1000, 2001)]
assert all(abs(p[0] + 2 * p[1] - 2) < 1e-12 for p in LINE)
assert all(abs(p[0]) + abs(p[1]) > 1 for p in LINE if p != (0, 1))
assert min(abs(p[0]) + abs(p[1]) for p in LINE) == 1 < 2

ALT = ("Two panels with the same falling line through (2, 0) and (0, 1). Left: the square with the corners (1, 0) and "
       "(0, 1) touches the line only at the corner (0, 1). Right: the square with the corners (2, 0) and (0, 2) "
       "contains the part of the line from (2, 0) to beyond (0, 1).")


@figure("c6-cpsr-null-space", size=(FULL * 0.9, 2.0), panels=2, share=True, aspect="equal", alt=ALT)
def null_space(a, b):
    for p, r, x, side in ((a, 1, (0, 1), "above right"), (b, 2, (2, 0), "above right")):
        p.axes(-2.3, 3.1, -2.15, 2.25, xlabel="z_1", ylabel="z_2", xticks=(), yticks=(), over=0.1)
        p.region([(r, 0), (0, r), (-r, 0), (0, -r)], edge="ink")
        p.segment((-2.2, 2.1), (2.6, -0.3), color="accent", width=1.0)
        p.point(x, color="accent", r=2.4)
        p.label(x, f"x=({x[0]},{x[1]})", pos=side, size="scriptsize")
    b.point((0, 1), color="ink", r=1.8)
    b.label((0, 1), "(0,1)", pos="below left", size="scriptsize")
