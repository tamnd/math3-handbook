"""A20, Chapter 4, fig:rirt-alcoves. The alcoves of type A_2 in the hexagon |(x | beta)| <= 2, beta in {alpha_1,
alpha_2, theta}, in a Euclidean plane with (alpha_i | alpha_i) = 2. The walls are the lines H_{beta, k} =
{x : (x | beta) = k}, and A_0 = {(x | alpha_1) > 0, (x | alpha_2) > 0, (x | theta) < 1}. For each alcove the program
counts the walls between it and A_0, and finds independently the distance from A_0 in the graph of alcoves that share
an edge, by a breadth-first search inside the hexagon. Checked: the hexagon holds 24 alcoves; the two numbers agree for
every alcove (both are l(w) by prop:rirt-alcoves); and the numbers of alcoves of the lengths 0, 1, ..., 5 in the hexagon
are 1, 3, 6, 7, 5, 2. The first three agree with the counts 1, 3, 6 of the test TestA2Lengths; the hexagon holds only
some of the alcoves of length 3 or more."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from collections import deque  # noqa: E402
from math import atan2, degrees, floor, sqrt  # noqa: E402

A1 = (sqrt(2), 0.0)
A2 = (-sqrt(2) / 2, sqrt(6) / 2)
TH = (A1[0] + A2[0], A1[1] + A2[1])
POS = [A1, A2, TH]
B = 2


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def solve(b1, k1, b2, k2):
    """The point x with (x | b1) = k1 and (x | b2) = k2."""
    d = b1[0] * b2[1] - b1[1] * b2[0]
    return ((k1 * b2[1] - k2 * b1[1]) / d, (b1[0] * k2 - b2[0] * k1) / d)


# The alcoves of the hexagon: every triangle cut out by the walls. A point x lies in the alcove with the integer
# parts (floor (x | a1), floor (x | a2), floor (x | theta)); each admissible triple (a, b, c) with c = a + b or
# c = a + b + 1 is one alcove.
ALC = []
for a in range(-B, B):
    for b in range(-B, B):
        for c in (a + b, a + b + 1):
            if -B <= c < B:
                if c == a + b:          # a < (x|a1), b < (x|a2), (x|theta) < a + b + 1: vertices on three walls
                    vs = [solve(A1, a, A2, b), solve(A1, a, TH, c + 1), solve(A2, b, TH, c + 1)]
                else:                   # (x|a1) < a + 1, (x|a2) < b + 1, (x|theta) > a + b + 1
                    vs = [solve(A1, a + 1, A2, b + 1), solve(A1, a + 1, TH, c), solve(A2, b + 1, TH, c)]
                ALC.append(vs)
assert len(ALC) == 24


def centre(vs):
    return (sum(v[0] for v in vs) / 3, sum(v[1] for v in vs) / 3)


C0 = centre([(0.0, 0.0), solve(A1, 1, A2, 0), solve(A1, 0, A2, 1)])
I0 = min(range(len(ALC)), key=lambda i: (centre(ALC[i])[0] - C0[0]) ** 2 + (centre(ALC[i])[1] - C0[1]) ** 2)
A0 = ALC[I0]
assert all(dot(centre(A0), b) > 0 for b in (A1, A2)) and dot(centre(A0), TH) < 1


def walls_between(vs):
    m = centre(vs)
    n = 0
    for b in POS:
        lo, hi = sorted((dot(C0, b), dot(m, b)))
        n += sum(1 for k in range(floor(lo) + 1, floor(hi) + 1))
    return n


def share_edge(u, v):
    return sum(1 for p in u for r in v if abs(p[0] - r[0]) + abs(p[1] - r[1]) < 1e-9) == 2


DIST = {I0: 0}
queue = deque([I0])
while queue:
    i = queue.popleft()
    for j in range(len(ALC)):
        if j not in DIST and share_edge(ALC[i], ALC[j]):
            DIST[j] = DIST[i] + 1
            queue.append(j)
LEN = [walls_between(vs) for vs in ALC]
assert all(LEN[i] == DIST[i] for i in range(len(ALC)))
assert [LEN.count(n) for n in range(7)] == [1, 3, 6, 7, 5, 2, 0]

R = sqrt(2 / 3) * B                     # the circumradius of the hexagon |(x | beta)| <= B: apothem B / sqrt 2


def chord(p, t):
    """The parameters lo < hi where the line p + s t leaves the hexagon |(x | beta)| <= B."""
    lo, hi = -1e9, 1e9
    for b in POS:
        a, d = dot(p, b), dot(t, b)
        if abs(d) > 1e-12:
            s1, s2 = sorted(((-B - a) / d, (B - a) / d))
            lo, hi = max(lo, s1), min(hi, s2)
    return lo, hi


WALLS = [(A1, 0, "r_1"), (A2, 0, "r_2"), (TH, 1, "r_0")]

ALT = ("A regular hexagon cut by three families of parallel lines into 24 small equilateral triangles, the "
       "alcoves. One "
       "triangle with a corner at the centre of the hexagon is shaded: A_0. Each triangle carries a number, 0 in A_0, "
       "1 in its three neighbours, and more further out, up to 5. The three lines through the edges of A_0 are drawn "
       "a little longer and are marked r_1, r_2 and r_0 at their ends.")


@figure("a20-rirt-alcoves", size=(FULL, 3.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-R - 0.6, R + 0.6, -R - 0.3, R + 0.3)
    c.region(A0)
    for vs in ALC:
        c.polygon(vs, color="muted", width=0.5)
    for b, k, name in WALLS:
        n = sqrt(dot(b, b))
        p0 = (k * b[0] / n / n, k * b[1] / n / n)       # the foot of the wall H_{b, k} on the line of b
        t = (-b[1] / n, b[0] / n)
        lo, hi = chord(p0, t)
        e = (p0[0] + (hi + 0.22) * t[0], p0[1] + (hi + 0.22) * t[1])
        f = (p0[0] + lo * t[0], p0[1] + lo * t[1])
        c.segment(f, e, color="ink", width=0.9)
        c.label(e, name, pos=degrees(atan2(t[1], t[0])), size="footnotesize", gap=2.0)
    for vs, n in zip(ALC, LEN):
        c.label(centre(vs), str(n), pos="center", size="scriptsize")
