"""C7, Chapter 4, fig:fcut-threshold. A fractional cut as heights, and the cut at the height 0.55.

The program checks the value 5.1 of the fractional cut and that the arcs that cross the height 0.55 upward have the
capacities 2, 2 and 1."""

from fractions import Fraction as Fr

from mhb.figlib import figure

U = {"sa": 4, "sb": 2, "ab": 2, "at": 1, "bt": 3}
H = {"s": Fr(0), "a": Fr(4, 10), "b": Fr(7, 10), "t": Fr(1)}
VALUE = sum(u * max(Fr(0), H[e[1]] - H[e[0]]) for e, u in U.items())
assert VALUE == Fr(51, 10)
THETA = Fr(55, 100)
OVER = [e for e in U if H[e[0]] < THETA <= H[e[1]]]
assert OVER == ["sb", "ab", "at"] and sum(U[e] for e in OVER) == 5
assert not [e for e in U if H[e[1]] < THETA <= H[e[0]]]

ALT = ("The four vertices s, a, b and t at the heights 0, 0.4, 0.7 and 1, with a scale at the left. The arcs all go up, with "
       "the capacities sa 4, sb 2, ab 2, at 1 and bt 3. A dashed horizontal line at the height 0.55 has s and a below it and "
       "b and t above it. The arcs sb, ab and at cross the line and are thick. The arcs sa and bt are thin.")
S = 4.0
X = {"s": 2.2, "a": 0.9, "b": 3.7, "t": 2.2}
P = {v: (X[v], S * float(H[v])) for v in X}
R = 0.24
SIDE = {"sa": "below left", "sb": "below right", "ab": "below right", "at": "above left", "bt": "above right"}


def ends(p, q):
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    ux, uy = (q[0] - p[0]) / d * (R + 0.03), (q[1] - p[1]) / d * (R + 0.03)
    return (p[0] + ux, p[1] + uy), (q[0] - ux, q[1] - uy)


@figure("c7-fcut-threshold", size=(3.6, 2.6), alt=ALT)
def threshold(c):
    c.arrow((-0.4, -0.3), (-0.4, S + 0.5), color="muted", width=0.6)
    for v in "sabt":
        c.segment((-0.48, P[v][1]), (-0.32, P[v][1]), color="muted", width=0.6)
        c.segment((-0.32, P[v][1]), (P[v][0] - R, P[v][1]), color="light", width=0.5)
        c.label((-0.48, P[v][1]), f"{float(H[v]):g}", pos="left", size="footnotesize")
    y = S * float(THETA)
    c.segment((-0.4, y), (4.6, y), color="accent", width=0.9, dash="dashed")
    c.label((4.6, y), "0.55", pos="right", size="footnotesize", color="accent")
    for e, u in U.items():
        p, q = ends(P[e[0]], P[e[1]])
        thick = e in OVER
        c.arrow(p, q, color="accent" if thick else "ink", width=1.8 if thick else 0.7)
        t = 0.3 if e in ("ab", "sb") else 0.5
        c.label((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), str(u), pos=SIDE[e], size="footnotesize", gap=2.6)
    for v, p in P.items():
        c.circle(p, R, color="ink", fill="white", width=0.7)
        c.label(p, v, pos="center", size="footnotesize")
