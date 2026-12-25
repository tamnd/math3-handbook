"""A9, Chapter 9, fig:dynk-cartan-g2. The Cartan matrix, the diagram and the root system of G_2.

The program builds the twelve roots from alpha_1 = (1, 0) and alpha_2 of length sqrt(3) at 150 degrees, computes the
matrix with the entries 2 (a_i, a_j) / (a_j, a_j), and checks that the reflection of alpha_1 sends alpha_2 to
alpha_2 + 3 alpha_1.
"""

import math

from mhb.figlib import FULL, figure


def link(c, p, q, lines=1, color="ink", arrow=True, gap=0.13, head=0.13, width=0.8):
    """The edge from p to q. Two or three lines get an arrow head in the middle that points from p to q."""
    gap *= 0.6 if lines == 3 else 1
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    for k in range(lines):
        t = (k - (lines - 1) / 2) * gap
        c.segment((p[0] - t * u[1], p[1] + t * u[0]), (q[0] - t * u[1], q[1] + t * u[0]), color=color, width=width)
    if lines > 1 and arrow:
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        for s in (1, -1):
            back = (m[0] - 0.7 * head * u[0] - s * 1.6 * head * u[1], m[1] - 0.7 * head * u[1] + s * 1.6 * head * u[0])
            c.segment((m[0] + 0.9 * head * u[0], m[1] + 0.9 * head * u[1]), back, color=color, width=width)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def pairing(u, v):
    return 2 * dot(u, v) / dot(v, v)


def reflect(v, a):
    return (v[0] - pairing(v, a) * a[0], v[1] - pairing(v, a) * a[1])


A1 = (1.0, 0.0)
A2 = (math.sqrt(3) * math.cos(math.radians(150)), math.sqrt(3) * math.sin(math.radians(150)))
ROOTS = [A1, A2]
for b in ROOTS:
    for a in (A1, A2):
        if all(math.dist(reflect(b, a), s) > 1e-9 for s in ROOTS):
            ROOTS.append(reflect(b, a))
assert len(ROOTS) == 12
C = [[round(pairing(u, v)) for v in (A1, A2)] for u in (A1, A2)]
assert C == [[2, -1], [-3, 2]] and abs(pairing(A2, A1) + 3) < 1e-9
END = reflect(A2, A1)
assert math.dist(END, (A2[0] + 3, A2[1])) < 1e-9 and any(math.dist(END, r) < 1e-9 for r in ROOTS)

ALT = ("Three parts. (a) The matrix with the rows 2, -1 and -3, 2. The rows and the columns carry the names alpha_1 and "
       "alpha_2. (b) Two vertices 1 and 2 joined by three lines with an arrow from 2 to 1. (c) Twelve arrows from the "
       "origin, six short and six long. alpha_1 is a short one to the right, and alpha_2 is a long one at 150 degrees, "
       "both in color. A dashed line goes from the tip of alpha_2 to the tip of alpha_2 + 3 alpha_1.")


@figure("a9-dynk-cartan-g2", size=(FULL, 2.45), alt=ALT)
def g2(c):
    c.view(-7.3, 2.75, -2.35, 2.3)
    x, y, h, w = -6.0, 0.0, 0.42, 0.5
    for i in range(2):
        for j in range(2):
            c.label((x + (2 * j - 1) * w, y + (1 - 2 * i) * h), str(C[i][j]), pos="center",
                    color="accent" if C[i][j] == -3 else "ink")
        c.label((x - 1.02, y + (1 - 2 * i) * h), rf"\alpha_{i + 1}", pos="left", size="footnotesize", color="muted", gap=1)
        c.label((x + (2 * i - 1) * w, y + 0.85), rf"\alpha_{i + 1}", pos="above", size="footnotesize", color="muted", gap=1)
    for s in (-1, 1):
        c.polyline([(x + s * 0.82, y + 0.8), (x + s * 0.95, y + 0.8), (x + s * 0.95, y - 0.8), (x + s * 0.82, y - 0.8)],
                   width=0.7)
    one, two = (-4.0, 0.0), (-2.7, 0.0)
    link(c, two, one, 3, gap=0.08, head=0.11)
    for p, name in ((one, "1"), (two, "2")):
        c.point(p, hollow=True, r=2.6)
        c.label(p, name, pos=90, size="footnotesize", gap=5)
    for r in ROOTS:
        if r not in (A1, A2):
            c.arrow((0, 0), r, width=0.8)
    c.segment(A2, END, color="accent", width=0.7, dash="dashed")
    for r in (A1, A2):
        c.arrow((0, 0), r, color="accent", width=1.3)
    c.label(A1, r"\alpha_1", pos=0, color="accent")
    c.label(A2, r"\alpha_2", pos=150, color="accent")
    c.label(END, r"\alpha_2 + 3\alpha_1", pos=70)
    for px, t in ((-6.0, "(a)"), (-3.35, "(b)"), (0.0, "(c)")):
        c.text((px, -2.1), t, size="footnotesize")
