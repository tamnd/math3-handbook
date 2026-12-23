"""G13, Chapter 9, fig:lbd-sections. Three sections of O(2) on the line and the conic that they give."""

from math import cos, pi, radians, sin, tan

from mhb.figlib import FULL, figure

PAIRS = [(-100, 30), (-30, 100), (-130, 130)]      # the two angles on the circle where the line y_i = 0 meets it
point = lambda a: (cos(radians(a)), sin(radians(a)))
time = lambda a: tan(radians(a) / 2)
LINES = []
for a, b in PAIRS:
    (x0, y0), (x1, y1) = point(a), point(b)
    LINES.append((y1 - y0, x0 - x1, x1 * y0 - x0 * y1))


def section(i, t):
    """s_i(t) = the linear form y_i at (1 - t^2, 2t, 1 + t^2), a form of degree 2 in the homogeneous coordinates."""
    p, q, r = LINES[i]
    return p * (1 - t * t) + q * 2 * t + r * (1 + t * t)


for i, pair in enumerate(PAIRS):
    assert all(abs(section(i, time(a))) < 1e-9 for a in pair)
    assert all(abs(section(j, time(a))) > 0.1 for a in pair for j in range(3) if j != i)
det = lambda m: (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                 + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
assert abs(det(LINES)) > 0.1                       # the three lines have no common point

ALT = ("Left, a line with six points. Two of them are marked s_0, two s_1 and two s_2. An arrow leads to the right, where a circle meets "
       "three lines in the six image points, each line y_i = 0 in the two points of s_i. The three lines have no common point.")


@figure("g13-lbd-sections", size=(FULL, 2.6), alt=ALT)
def sections(c):
    X, R, S, E = 4.6, 1.45, 1.05, 2.75
    marks = [dict(color="accent"), dict(color="ink"), dict(color="ink", hollow=True)]
    c.segment((-E * S, 0), (E * S, 0), color="muted", width=1.0)
    for i, pair in enumerate(PAIRS):
        for a in pair:
            c.point((S * time(a), 0), r=3.0, **marks[i])
            c.label((S * time(a), 0), f"s_{i}", pos="above", gap=7, size="small")
    c.label((0, 0), r"\mathbb{P}^1", pos="below", gap=14)
    c.arrow((E * S + 0.2, 0.0), (X + 0.45, 0.0))
    c.label((E * S + 0.2 + (X + 0.25 - E * S) / 2, 0), r"\varphi", pos="above", gap=5)
    O = (X + 0.5 + 2.2, 0)
    put = lambda p: (O[0] + R * p[0], O[1] + R * p[1])
    c.curve([put((cos(2 * pi * i / 144), sin(2 * pi * i / 144))) for i in range(145)], color="accent", width=1.3)
    for i, pair in enumerate(PAIRS):
        p, q = point(pair[0]), point(pair[1])
        lo, hi = [(0.28, 0.40), (0.40, 0.28), (0.30, 0.30)][i]
        u, v = [(p[0] - lo * (q[0] - p[0]), p[1] - lo * (q[1] - p[1])), (q[0] + hi * (q[0] - p[0]), q[1] + hi * (q[1] - p[1]))]
        c.segment(put(u), put(v), color="ink", width=0.9)
        for a in pair:
            c.point(put(point(a)), r=3.0, **marks[i])
        end = [v, u, v][i]
        c.label(put(end), f"y_{i} = 0", pos=["right", "right", "left"][i], gap=5, size="small")
