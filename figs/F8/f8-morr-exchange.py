"""F8, Chapter 10, fig:morr-exchange. Exchange in a plane over a field and in a set without structure.

Left: c = a + b/2. The program checks that c is not on the line of a, and that b = 2c - 2a. Right: the closure of a set
is the set, so an element of A with b and not of A is b.
"""

from mhb.figlib import FULL, figure, tint

a, b = (1.5, 0.3), (0.5, 1.7)
c_ = (a[0] + b[0] / 2, a[1] + b[1] / 2)
assert abs(a[0] * c_[1] - a[1] * c_[0]) > 0.5
assert all(abs(2 * c_[i] - 2 * a[i] - b[i]) < 1e-12 for i in (0, 1))

A = [(0.55, 1.35), (0.95, 0.75), (1.25, 1.45)]
OTHER = [(2.45, 0.35), (2.75, 1.0), (0.35, 0.2), (2.6, 1.7)]
NEW = (2.05, 1.05)
closure = set(A) | {NEW}
assert closure - set(A) == {NEW}

ALT = ("Two panels. Left: vectors a, b and c from one origin, where c ends at a plus half of b. A dashed segment goes "
       "from the end of a to the end of c, parallel to b, and a thin line runs along a. Right: a box A with three "
       "dots, a marked dot outside it with the label b = c, and four hollow dots.")


@figure("f8-morr-exchange", size=(FULL * 0.95, 1.95), panels=2, alt=ALT)
def exchange(p, q):
    for c in (p, q):
        for corner in ((-0.4, -0.25), (3.1, 2.0)):       # both panels keep the same size
            c.point(corner, r=0.1, color="white")
    p.segment((-0.35, -0.07), (3.0, 0.6), color="light", width=0.8)
    p.segment(a, c_, color="muted", width=0.8, dash="dashed")
    p.arrow((0, 0), a, color="ink", width=1.0)
    p.arrow((0, 0), b, color="accent", width=1.3)
    p.arrow((0, 0), c_, color="ink", width=1.0)
    p.label(a, "a", pos="below", gap=4)
    p.label(b, "b", pos="right", color="accent", gap=4)
    p.label(c_, r"c = a + \frac{1}{2} b", pos="right", gap=4, size="small")
    p.point((0, 0), r=1.6)
    p.caption = "vectors in a plane"

    q.rounded_rect(0.2, 0.45, 1.6, 1.8, 0.25, fill=tint("accent", 0.88), color="ink", width=0.7)
    q.label((0.45, 1.8), "A", pos="above", gap=2)
    for d in A:
        q.point(d, r=2.2, color="ink")
    for d in OTHER:
        q.point(d, r=2.0, color="muted", hollow=True)
    q.point(NEW, r=2.6, color="accent")
    q.label(NEW, "b = c", pos="below", color="accent", gap=5)
    q.caption = "a set without structure"
