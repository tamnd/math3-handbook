"""N13, Chapter 11, fig:hrs-plane. A point m = w + w' of the disc of radius 2, and the sums of the pairs of 40 points."""

import math

from mhb.figlib import FULL, figure

M = (0.9, 0.7)
R = math.hypot(*M)
H = math.sqrt(1 - R * R / 4)
P = (M[0] / 2 - H * M[1] / R, M[1] / 2 + H * M[0] / R)
Q = (M[0] - P[0], M[1] - P[1])
assert abs(math.hypot(*P) - 1) < 1e-12 and abs(math.hypot(*Q) - 1) < 1e-12
# the difference |k| = |m - k| = 1 has only these two solutions on the circle
vals = [math.hypot(M[0] - math.cos(t / 1e4), M[1] - math.sin(t / 1e4)) - 1 for t in range(int(2e4 * math.pi) + 1)]
assert sum(1 for a, b in zip(vals, vals[1:]) if a * b < 0) == 2

N = 40
W = [(math.cos(2 * math.pi * k / N), math.sin(2 * math.pi * k / N)) for k in range(N)]
S = [(W[i][0] + W[j][0], W[i][1] + W[j][1]) for i in range(N) for j in range(i, N)]
assert len(S) == N * (N + 1) // 2
assert max(math.hypot(*s) for s in S) <= 2 + 1e-12


def density(a, b):
    """The number of sums with a <= |m| < b, divided by the area of the ring."""
    return sum(1 for s in S if a <= math.hypot(*s) < b) / (math.pi * (b * b - a * a))


assert density(0, 0.5) > 2 * density(1, 1.5) and density(1.8, 2.001) > 1.2 * density(1, 1.5)

ALT = ("Left: a unit circle with the two unit vectors omega and omega'. With their sum m they form a rhombus. Right: "
       "many points in a disc of radius 2. They lie on circles around 0 and are closest to each other near the "
       "center and near the edge.")


@figure("n13-hrs-plane", size=(FULL * 0.95, 2.2), panels=2, share=False, alt=ALT)
def plane(a, b):
    a.view(-1.25, 1.55, -1.25, 1.35)
    a.circle((0, 0), 1, color="accent", width=1.0)
    a.arrow((0, 0), P, color="ink")
    a.arrow((0, 0), Q, color="ink")
    a.segment(P, M, color="muted", width=0.6, dash="dashed")
    a.segment(Q, M, color="muted", width=0.6, dash="dashed")
    a.point(M, r=2.0)
    a.label(M, "m", pos="right", size="footnotesize", gap=4)
    a.label(P, r"\omega", pos="above left", size="footnotesize", gap=3)
    a.label(Q, r"\omega'", pos="below right", size="footnotesize", gap=3)
    a.point((0, 0))
    a.label((0, 0), "0", pos="left", size="footnotesize", gap=4)
    a.caption = "one sum"
    b.view(-2.1, 2.1, -2.1, 2.1)
    b.circle((0, 0), 2, color="muted", width=0.5)
    b.points(S, color="accent", r=0.55)
    b.caption = r"the sums of $40$ points"
