"""C7, Chapter 9, fig:subm-separation. A submodular function, a smaller supermodular one, and a modular function between them.

The program finds all integer vectors x with g(S) <= x(S) <= f(S)."""

from mhb.figlib import FULL, figure, tint

F, G = [0, 3, 2, 4], [0, 1, 0, 3]
assert F[1] + F[2] >= F[3] + F[0] and G[1] + G[2] <= G[3] + G[0] and all(g <= f for f, g in zip(F, G))


def line(x):
    return [0, x[0], x[1], x[0] + x[1]]


FIT = [(a, b) for a in range(-5, 6) for b in range(-5, 6) if all(g <= h <= f for g, h, f in zip(G, line((a, b)), F))]
assert FIT == [(1, 2), (2, 1), (2, 2), (3, 0), (3, 1)]
X = (2, 1)
CORNERS = [(3, 0), (3, 1), (2, 2), (1, 2)]
NAMES = [r"\emptyset", r"\{1\}", r"\{2\}", r"\{1,2\}"]
ALT = ("Left: over the sets empty, {1}, {2} and {1, 2} stand the values 0, 3, 2, 4 of f as squares, the values 0, 1, 0, 3 of g as "
       "triangles, and the values 0, 2, 1, 3 of x as points between them, joined by a line. Right: in the plane of x_1 and x_2 the vectors "
       "that fit form the quadrilateral with the corners (3, 0), (3, 1), (2, 2) and (1, 2). It has five integer points, and the point (2, 1) "
       "is marked.")


@figure("c7-subm-separation", size=(FULL, 2.25), panels=2, alt=ALT)
def separation(left, right):
    c = left
    c.view(-0.75, 3.7, -0.95, 4.7)
    for y in range(5):
        c.segment((-0.3, y), (3.4, y), color="light", width=0.5)
        c.label((-0.3, y), str(y), pos="left", size="scriptsize")
    h = line(X)
    for k in range(4):
        c.label((k, -0.35), NAMES[k], pos="below", size="footnotesize")
        c.segment((k, G[k]), (k, F[k]), color="muted", width=1.0)
    c.path([(k, h[k]) for k in range(4)], color="accent", width=1.5)
    for k in range(4):
        y = F[k]
        c.polygon([(k - 0.09, y - 0.13), (k + 0.09, y - 0.13), (k + 0.09, y + 0.13), (k - 0.09, y + 0.13)], fill="ink", color="ink")
        y = G[k]
        c.polygon([(k - 0.12, y - 0.14), (k + 0.12, y - 0.14), (k, y + 0.18)], fill="white", color="ink", width=1.0)
        c.point((k, h[k]), color="accent")
    c.label((1.1, 3.05), "f", pos="above right", size="footnotesize")
    c.label((1.1, 1.0), "g", pos="right", size="footnotesize")
    c.label((1.55, 1.6), "x", pos="above", color="accent", size="footnotesize")
    c = right
    c.view(-0.6, 4.2, -0.75, 2.9)
    c.axes(0, 3.8, 0, 2.6, xlabel="x_1", ylabel="x_2", xticks=[1, 2, 3], yticks=[1, 2])
    c.polygon(CORNERS, fill=tint("accent", 0.85), color="ink", width=1.2)
    for p in FIT:
        c.point(p, color="accent" if p == X else "ink", hollow=p != X)
    c.label(X, "(2,1)", pos="above right", color="accent", size="scriptsize")
