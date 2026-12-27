"""P5, Chapter 12, fig:mbch-clouds. A superposition code with four clouds of six words, and one cloud at two scales.

The picture is a plane model of words of length n. The program checks that the clouds do not meet, that the large disk
around the sent word holds its whole cloud, and that the small disk holds no other word.
"""

import math

from mhb.figlib import FULL, figure, tint

CENTRES = [(0.0, 0.0), (4.7, 0.5), (0.4, 4.4), (5.0, 4.7)]
RADII = (1.35, 1.0, 1.3, 1.15, 1.4, 1.0)
R = 1.75


def cloud(u, turn):
    return [(u[0] + r * math.cos(math.radians(60 * k + turn)), u[1] + r * math.sin(math.radians(60 * k + turn)))
            for k, r in enumerate(RADII)]


CLOUDS = [cloud(u, 17 + 23 * j) for j, u in enumerate(CENTRES)]
assert all(math.dist(u, w) < R for u, ws in zip(CENTRES, CLOUDS) for w in ws)
assert all(math.dist(p, q) > 2 * R for i, p in enumerate(CENTRES) for q in CENTRES[:i])
BIG = [(1.6 * x, 1.6 * y) for x, y in CLOUDS[0]]
SENT = BIG[1]
WEAK, STRONG = 4.3, 0.85
assert all(math.dist(SENT, w) < WEAK - 0.1 for w in BIG)
assert all(math.dist(SENT, w) > 2 * STRONG for w in BIG if w != SENT)

ALT = ("Two panels. Left: four circles that do not meet, each with a cross in the centre and six dots around it. A "
       "thin line joins one cross to the label u^n(m2), and another one joins a dot to the label x^n(m1, m2). Right: one such cloud, larger. One dot is the "
       "sent word. A small disk around it holds no other dot and has the label Y^n. A large disk around it holds the "
       "cross and all six dots and has the label Z^n.")


def cross(c, p, s, color="ink"):
    for d in (1, -1):
        c.segment((p[0] - s, p[1] - d * s), (p[0] + s, p[1] + d * s), color=color, width=1.1)


@figure("p5-mbch-clouds", size=(FULL, 2.5), panels=2, alt=ALT)
def clouds(a, b):
    for u, ws in zip(CENTRES, CLOUDS):
        a.circle(u, R, color="muted", width=0.6, fill=tint("accent", 0.88))
        cross(a, u, 0.13)
        for w in ws:
            a.point(w, color="accent", r=1.6)
    x, y = CENTRES[1]
    a.segment((x + 0.3, y + 0.05), (x + 2.1, y + 0.32), color="ink", width=0.6)
    a.label((x + 2.1, y + 0.32), "u^n(m_2)", pos="right", size="footnotesize")
    x, y = max(CLOUDS[2], key=lambda w: w[1])
    a.segment((x + 0.03, y + 0.16), (x + 0.15, y + 0.85), color="accent", width=0.6)
    a.label((x + 0.15, y + 0.85), "x^n(m_1, m_2)", pos="above", size="footnotesize", color="accent")
    b.circle(SENT, WEAK, color="muted", width=0.9, fill=tint("muted", 0.85))
    b.circle(SENT, STRONG, color="accent", width=0.9, fill=tint("accent", 0.7))
    cross(b, (0, 0), 0.2)
    for w in BIG:
        b.point(w, color="accent", r=1.9)
    b.label((SENT[0], SENT[1] + STRONG), "Y^n", pos="above", color="accent", size="footnotesize")
    b.label((SENT[0] + WEAK * math.cos(0.6), SENT[1] + WEAK * math.sin(0.6)), "Z^n", pos="above right",
            size="footnotesize")
