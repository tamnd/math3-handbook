"""G13, Chapter 9, fig:lbd-ample. The invertible sheaves O(a, b) on the product of two projective lines."""

from mhb.figlib import figure

LO, HI = -2, 3
sections = lambda d: max(d + 1, 0)
GRID = [(a, b) for a in range(LO, HI + 1) for b in range(LO, HI + 1)]
GENERATED = {(a, b) for a, b in GRID if min(a, b) >= 0}
# (a, b) is ample when for each (e, f) of the grid (e, f) + n (a, b) is generated for large n
AMPLE = {(a, b) for a, b in GRID if all(min(e + n * a, f + n * b) >= 0 for e, f in GRID for n in (50, 51))}
assert AMPLE == {(a, b) for a, b in GRID if a > 0 and b > 0} < GENERATED
assert all(sections(a) * sections(b) > 0 for a, b in GENERATED)

ALT = ("A square lattice of points (a, b) with a and b from -2 to 3. The points with a and b positive are filled and lie in a shaded "
       "quadrant. The points on its two edges and the corner are rings. The others are small dots. The points (1, 1), (1, 0) and (0, 1) "
       "have the names O(1, 1), O(1, 0) and O(0, 1).")


@figure("g13-lbd-ample", size=(4.4, 3.2), alt=ALT)
def ample(c):
    E = HI + 0.5
    sx = 1.35
    c.region([(0, 0), (E * sx, 0), (E * sx, E), (0, E)], color="accent", k=0.85)
    c.segment(((LO - 0.4) * sx, 0), (E * sx, 0), color="muted", width=0.6)
    c.segment((0, LO - 0.4), (0, E), color="muted", width=0.6)
    for a, b in GRID:
        p = (a * sx, b)
        if (a, b) in AMPLE:
            c.point(p, color="accent", r=3.2)
        elif (a, b) in GENERATED:
            c.point(p, color="ink", r=3.2, hollow=True)
        else:
            c.point(p, color="muted", r=1.4)
    for a, b, pos in ((1, 1, "above"), (1, 0, "below"), (0, 1, "left")):
        c.label((a * sx, b), rf"\mathcal{{O}}({a}, {b})", pos=pos, gap=6, size="footnotesize")
    c.label((E * sx, 0), "a", pos="right", gap=5)
    c.label((0, E), "b", pos="above", gap=5)
