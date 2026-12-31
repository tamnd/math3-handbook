"""G26, Chapter 4, fig:fltc-sweep. The prism over a pentagon, swept by l(x) = x1 + 2 x2 + 50 x3.

The pentagon is the one of fig:fltc-line, with the corners (0, 0), (4, 0), (5, 3), (2, 5), (-1, 3); the bottom is at
x3 = 0 and the top at x3 = 1. At each vertex the program counts the edges along which l goes down, and checks that
0, 1, 2, 3 occur 1, 4, 4, 1 times. The picture is a parallel projection of the prism stretched to the height 3 in
the x3 direction. Its up direction is w = (1, 2, 10) in the stretched coordinates, and the program checks that along
each edge the height on the page and l change in the same sense, so l grows upward on every edge. An edge is dashed
when both of its facets face away from the viewer.
"""

from math import atan2, cos, degrees, radians, sin, sqrt

from mhb.figlib import figure

PENT = [(0, 0), (4, 0), (5, 3), (2, 5), (-1, 3)]
VERTS = [(x, y, z) for z in (0, 1) for x, y in PENT]
EDGES = [(k, (k + 1) % 5) for k in range(5)] + [(5 + k, 5 + (k + 1) % 5) for k in range(5)] + \
        [(k, 5 + k) for k in range(5)]
assert len(VERTS) == 10 and len(EDGES) == 15


def ell(v):
    return v[0] + 2 * v[1] + 50 * v[2]


DOWN = [sum(1 for a, b in EDGES if i in (a, b) and ell(VERTS[b if a == i else a]) < ell(VERTS[i]))
        for i in range(10)]
H = [DOWN.count(k) for k in range(4)]
assert H == [1, 4, 4, 1] and H == H[::-1]

HEIGHT = 3.0


def unit(v):
    n = sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


W = unit((1, 2, 10))
U1 = unit((2, -1, 0))
U2 = unit(cross(W, U1))
if U2[2] < 0:
    U2 = tuple(-c for c in U2)
TH = radians(62)
D = unit(tuple(cos(TH) * a + sin(TH) * b for a, b in zip(U1, U2)))  # toward the viewer
R = cross(W, D)
assert abs(dot(D, W)) < 1e-12 and D[2] > 0


def stretch(v):
    return (v[0], v[1], HEIGHT * v[2])


def screen(v):
    s = stretch(v)
    return (dot(R, s), dot(W, s))


for a, b in EDGES:
    dl = ell(VERTS[b]) - ell(VERTS[a])
    dy = screen(VERTS[b])[1] - screen(VERTS[a])[1]
    assert dl != 0 and (dl > 0) == (dy > 0)

# the facets: bottom, top and five sides, with outward normals in the stretched coordinates
FACETS = [((0, 0, -1), set(range(5))), ((0, 0, 1), set(range(5, 10)))]
for k in range(5):
    (x0, y0), (x1, y1) = PENT[k], PENT[(k + 1) % 5]
    FACETS.append(((y1 - y0, x0 - x1, 0), {k, (k + 1) % 5, 5 + k, 5 + (k + 1) % 5}))
FRONT = [dot(n, D) > 0 for n, _ in FACETS]


def hidden(a, b):
    return not any(FRONT[i] for i, (_, s) in enumerate(FACETS) if a in s and b in s)




def label_angle(i):
    """The middle of the widest gap between the edges at vertex i on the page, in degrees."""
    p = screen(VERTS[i])
    ends = [screen(VERTS[b if a == i else a]) for a, b in EDGES if i in (a, b)]
    angs = sorted(degrees(atan2(q[1] - p[1], q[0] - p[0])) % 360 for q in ends)
    gaps = [((angs[(k + 1) % 3] - angs[k]) % 360, angs[k]) for k in range(3)]
    g, a = max(gaps)
    return round((a + g / 2) % 360)


ALT = ("A prism over a pentagon, standing upright, drawn as a wire frame with the hidden edges dashed. A number sits "
       "at each of its ten vertices. On the bottom pentagon the numbers are 0 at the lowest vertex, 2 at the highest "
       "one and 1 at the other three. On the top pentagon each number is one more: 1, 3 at the highest vertex, and 2 "
       "at the other three. An arrow marked l on the left points up.")


@figure("g26-fltc-sweep", size=(3.0, 3.4), alt=ALT)
def sweep(c):
    for a, b in EDGES:
        c.segment(screen(VERTS[a]), screen(VERTS[b]), color="ink", width=0.8,
                  dash="dashed" if hidden(a, b) else "solid")
    for i, v in enumerate(VERTS):
        p = screen(v)
        c.point(p, str(DOWN[i]), pos=label_angle(i), r=1.6)
    xs = [screen(v)[0] for v in VERTS]
    ys = [screen(v)[1] for v in VERTS]
    x0 = min(xs) - 0.9
    c.arrow((x0, min(ys)), (x0, max(ys)), color="accent", width=1.0, label="\\ell", pos="above")
