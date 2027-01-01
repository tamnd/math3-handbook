"""G27, Chapter 9, fig:anrs-borsuk. The sets in the proof of Borsuk homotopy extension theorem.

X = [0, 4] is drawn across and I = [0, 1] upwards; A = [1.6, 2.2]. The set Z = X x {0} u A x I is dark, an open set U
that holds Z is light grey (U is the trace on X x I of the polygon U below, so the picture clips it to the box), and the tube N x I with N = (1.1, 2.7) is shaded. The dashed curve is the graph of
u(x) = d(x, X \\ N) / (d(x, A) + d(x, X \\ N)), the top height u(x) * 1 of the points (x, u(x) s). The program checks that
the corners of the tube and sample points of Z lie in U, that the dashed curve lies in U, that u = 1 on A, u = 0 off N
and 0 <= u <= 1.
"""

from mhb.figlib import FULL, figure

A0, A1 = 1.6, 2.2
N0, N1 = 1.1, 2.7
U = [(-0.02, -0.02), (4.02, -0.02), (4.02, 0.3), (3.3, 0.3), (3.05, 1.02), (0.85, 1.02), (0.65, 0.28),
     (-0.02, 0.28)]


def at_height(p, q, y):
    return p[0] + (y - p[1]) * (q[0] - p[0]) / (q[1] - p[1])


# The part of U in the box X x I = [0, 4] x [0, 1], the region that is drawn.
U_BOX = [(0, 0), (4, 0), (4, 0.3), (3.3, 0.3), (at_height(U[3], U[4], 1.0), 1.0), (at_height(U[5], U[6], 1.0), 1.0),
         (0.65, 0.28), (0, 0.28)]
assert all(0 <= x <= 4 and 0 <= y <= 1 for x, y in U_BOX)
assert 3.05 < U_BOX[4][0] < 3.3 and 0.65 < U_BOX[5][0] < 0.85


def inside(p, poly=U):
    c = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < x0 + (p[1] - y0) * (x1 - x0) / (y1 - y0):
            c = not c
    return c


def d_a(x):
    return max(A0 - x, 0.0, x - A1)


def d_out(x):
    return max(0.0, min(x - N0, N1 - x))


def u(x):
    return d_out(x) / (d_a(x) + d_out(x))


XS = [k / 100 for k in range(401)]
for x in XS:
    v = u(x)
    assert 0 <= v <= 1
    if A0 <= x <= A1:
        assert v == 1
    if not N0 < x < N1:
        assert v == 0
    assert inside((x, 0.0)) and inside((x, v * 0.999))
for p in [(N0, 0.0), (N1, 0.0), (N0, 1.0), (N1, 1.0)]:
    assert inside(p)
for k in range(101):
    assert inside((A0, k / 100)) and inside((A1, k / 100))

ALT = ("A rectangle X times I, with X across and I upwards. The bottom edge X times 0 and a vertical strip A times I "
       "in the middle are dark: together they form Z. A light grey region U holds Z: a thin band along the bottom and a "
       "wider column round the strip. Inside the column a shaded tube N times I runs from bottom to top. A dashed curve "
       "rises from 0 at the left end of N to height 1 over A and falls to 0 at the right end of N.")


@figure("g27-anrs-borsuk", size=(FULL * 0.85, 1.9), panels=1, alt=ALT)
def plot(c):
    c.region(U_BOX, color="muted", k=0.8)
    c.region([(N0, 0), (N1, 0), (N1, 1), (N0, 1)], color="accent", k=0.65)
    c.polygon([(0, 0), (4, 0), (4, 1), (0, 1)], color="muted", width=0.6)
    c.region([(A0, 0), (A1, 0), (A1, 1), (A0, 1)], color="ink", k=0.35, edge="ink", width=0.8)
    c.segment((0, 0), (4, 0), color="ink", width=2.0)
    c.curve([(x, u(x)) for x in XS], color="ink", width=0.9, dash="dashed")
    c.label((2.0, 0), "A", pos="below", size="footnotesize")
    c.label((1.9, 0.55), "Z", pos="center", size="footnotesize", color="white")
    c.label((3.6, 0.15), "U", pos="center", size="footnotesize")
    c.label((N1, 0.75), r"N \times I", pos="right", size="footnotesize")
    c.label((4.0, 0), "X", pos="below right", size="footnotesize")
    c.label((0, 1), "I", pos="left", size="footnotesize")
    c.view(-0.3, 4.4, -0.3, 1.15)
