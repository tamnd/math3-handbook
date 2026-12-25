"""A10, Chapter 13, fig:tdrf-universal. The universal property of the total derived functor on the right.

The program checks the factorization for F = Hom(Z/2, -) at the group Z: the value of eta is 0, and the resolution of Z
by Q and Q/Z gives the derived functor the group Z/2 in degree 1.
"""

from mhb.figlib import FULL, figure

HALVES = [x for x in range(0, 60, 30) if 2 * x % 60 == 0]             # the x/60 in Q/Z with 2x = 0
assert HALVES == [0, 30]                                              # so Hom(Z/2, Q/Z) has two elements

ALT = ("A triangle with the corner K on the upper left, T on the upper right and D below. The arrow F goes from K to "
       "T, Q from K to D and RF from D to T. A curved arrow G also goes from D to T, further to the right. A double "
       "arrow eta goes down from F into the triangle, and a double arrow with the name theta bar goes from RF to G.")
K, T, D = (0, 2.2), (6.4, 2.2), (3.2, 0)


def between(p, q, s):
    n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    u = (q[0] - p[0]) / n, (q[1] - p[1]) / n
    return (p[0] + s * u[0], p[1] + s * u[1]), (q[0] - s * u[0], q[1] - s * u[1])


def double(c, p, q):
    """The double arrow of a natural transformation."""
    n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    u = (q[0] - p[0]) / n, (q[1] - p[1]) / n
    v = -u[1], u[0]
    for s in (0.05, -0.05):
        c.segment((p[0] + s * v[0], p[1] + s * v[1]),
                  (q[0] + s * v[0] - 0.07 * u[0], q[1] + s * v[1] - 0.07 * u[1]), color="accent", width=0.9)
    c.path([(q[0] - 0.15 * u[0] + 0.14 * s * v[0], q[1] - 0.15 * u[1] + 0.14 * s * v[1]) if s else q
            for s in (1, 0, -1)], color="accent", width=0.9)


@figure("a10-tdrf-universal", size=(0.85 * FULL, 1.8), alt=ALT)
def universal(c):
    for p, name in ((K, r"\mathcal{K}"), (T, r"\mathcal{T}"), (D, r"\mathcal{D}")):
        c.label(p, name, pos="center")
    for p, q, name, side in ((K, T, "F", "above"), (K, D, "Q", "below left"), (D, T, r"\mathbf{R}F", "above left")):
        a, b = between(p, q, 0.32)
        c.arrow(a, b, width=1.0)
        t = 0.36 if name == r"\mathbf{R}F" else 0.5
        c.label((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), name, pos=side, gap=3.5)
    bend = []
    for i in range(31):
        t = i / 30
        w = 2 * t * (1 - t)
        bend.append(((1 - t) ** 2 * 3.6 + w * 6.9 + t * t * 6.5, (1 - t) ** 2 * -0.05 + w * -0.25 + t * t * 1.86))
    c.path(bend, color="muted", width=1.0, arrow="->")
    c.label(bend[17], "G", pos="below right", color="muted", gap=3.5)
    double(c, (3.2, 1.95), (3.2, 1.05))
    c.label((3.2, 1.5), r"\eta", pos="right", color="accent", gap=5)
    double(c, (4.95, 1.05), (5.55, 0.55))
    c.label((5.3, 0.85), r"\bar\theta", pos="above right", color="accent", gap=4)
