"""A10, Chapter 2, fig:lexh-square. A pullback square of complexes and its long exact sequence.

The program checks the dimension count of the sequence for ex:lexh-circle: 1 - 2 + 2 - 1 = 0.
"""

from mhb.figlib import FULL, figure

# the circle from two arcs: H_1(K), H_0 of the two points, H_0 of the two arcs, H_0(K)
dims = [1, 2, 1 + 1, 1]
rank = dims[0]
for d in dims[1:]:
    rank = d - rank
assert rank == 0

ALT = ("On the left a square with P at the top left, B at the top right, C at the bottom left and D at the bottom "
       "right, and the arrows p, q, f and g. On the right two rows. The upper row goes from H^i(P) to the sum of "
       "H^i(B) and H^i(C) and to H^i(D). A colored arrow named delta goes from H^i(D) back to H^{i+1}(P), where the "
       "lower row begins.")


@figure("a10-lexh-square", size=(FULL, 2.0), alt=ALT)
def square(c):
    s = 1.0
    for p, t in (((0, s), "P"), ((s, s), "B"), ((0, 0), "C"), ((s, 0), "D")):
        c.label(p, t, pos="center")
    c.arrow((0.16, s), (s - 0.16, s), label="p", pos="above", at=0.5)
    c.arrow((0.16, 0), (s - 0.16, 0), label="g", pos="below", at=0.5)
    c.arrow((0, s - 0.16), (0, 0.16), label="q", pos="left", at=0.5)
    c.arrow((s, s - 0.16), (s, 0.16), label="f", pos="right", at=0.5)
    x = [1.95, 3.25, 4.6]
    for y, d in ((s, "i"), (0, "i+1")):
        last = d == "i+1"
        for X, t in zip(x, (f"H^{{{d}}}(P)", rf"H^{{{d}}}(B) \oplus H^{{{d}}}(C)", f"H^{{{d}}}(D)")):
            c.label((X, y), t, pos="center", size="footnotesize")
        a, b = (0.33, 0.68) if last else (0.27, 0.54)
        c.arrow((x[0] + a, y), (x[1] - b, y), width=0.7)
        c.arrow((x[1] + b, y), (x[2] - a, y), width=0.7)
    y = s / 2
    c.path([(x[2], s - 0.16), (x[2], y), (x[0], y), (x[0], 0.17)], color="accent", width=1.1, arrow="->")
    c.label(((x[0] + x[2]) / 2, y), r"\delta", pos="above", color="accent")
