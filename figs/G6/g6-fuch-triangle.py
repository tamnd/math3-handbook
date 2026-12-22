"""G6, Chapter 10, fig:fuch-triangle. A vertex cycle of length 2, and the tiling by triangles with the angles pi/2, pi/3, pi/7.

(a) P is the quadrilateral v0 A v1 B with the angles pi/3 at v0 and v1, pi/2 at A and 2 pi/5 at B, in the disc with v0 = 0. The
pairings are rotations round A and B. The program computes h_1, ..., h_6 from the definition in the text and checks that h_k moves v_k
to v0 and that h_6 is the identity. (b) The images of one triangle under reflections, shaded for an even number of reflections.
"""

import cmath
import math

from mhb.figlib import FULL, figure

from fuchkit import ONE, act, angle, edges, geo, inv, moving, mul, outline, reflect, tiling, xy


def corner(al, be, ga):
    """The triangle with the angle al at 0, be on the ray of the angle 0 and ga on the ray of the angle al."""
    d = lambda x, y: math.tanh(0.5 * math.acosh((math.cos(y) + math.cos(al) * math.cos(x)) / (math.sin(al) * math.sin(x))))
    return [0j, d(be, ga) + 0j, d(ga, be) * cmath.exp(1j * al)]


_, A, B = corner(math.pi / 3, math.pi / 4, math.pi / 5)
turn = cmath.exp(1j * math.pi / 3)
A, B = A * turn, B * turn
V1 = reflect(A, B, 0j)
QUAD = [0j, A, V1, B]
for k, t in enumerate((math.pi / 3, math.pi / 2, math.pi / 3, 2 * math.pi / 5)):
    assert abs(angle(QUAD, k) - t) < 1e-9
PAIR = [moving(0j, A, V1, A), moving(V1, B, 0j, B)]
H = [ONE]
for k in range(6):
    H.append(mul(H[-1], inv(PAIR[k % 2])))
    assert abs(act(H[-1], (V1, 0j)[k % 2])) < 1e-9
assert all(abs(act(H[6], z) - z) < 1e-9 for z in (0.2, 0.3j, -0.1 + 0.4j))

TRI = corner(math.pi / 7, math.pi / 2, math.pi / 3)
assert all(abs(angle(TRI, k) - math.pi / n) < 1e-9 for k, n in enumerate((7, 2, 3)))
TILES = tiling(TRI, 0.035)
HEPTAGON = [TRI[2] * cmath.exp(2j * math.pi * k / 7) for k in range(7)]

ALT = ("(a) Six quadrilaterals round the point v 0, marked P, h 1 P to h 5 P clockwise. P is darker, with the opposite corner v 1 "
       "and the sides s 0 and s 1. (b) The unit disc filled with triangles, shaded and white in turn, and a heptagon of fourteen "
       "of them in the middle with a thicker outline.")


@figure("g6-fuch-triangle", size=(FULL, 3.0), panels=2, alt=ALT)
def plot(a, b):
    quads = [[act(h, z) for z in QUAD] for h in H[:6]]
    for k, q in enumerate(quads):
        a.region(xy(outline(q)), color="accent", k=0.88 if k else 0.6)
    for p, q in edges(quads):
        a.path(xy(geo(p, q)), color="ink", width=0.9)
    a.circle((0, 0), 0.2, color="muted", width=0.6, dash="dashed")
    a.point((0, 0), r=2.0)
    a.label((0, 0.125), "v_0", pos="center", size="footnotesize")
    a.point((V1.real, V1.imag), "v_1", pos="above")
    for k, h in enumerate(H[:6]):
        m = (0.5 if k in (0, 3) else 0.42) * cmath.exp(1j * (math.pi / 2 - k * math.pi / 3))
        a.label((m.real, m.imag), f"h_{k} P" if k else "P", pos="center", size="footnotesize")
    for z, s, pos in ((A * 0.75, "s_0", 165), (B * 0.75, "s_1'", 15)):
        a.label((z.real, z.imag), s, pos=pos, size="scriptsize", gap=3)
    m = geo(V1, B)
    z = m[len(m) // 2]
    a.label((z.real, z.imag), "s_1", pos=135, size="scriptsize", gap=3)
    m = geo(A, V1)
    z = m[len(m) // 2]
    a.label((z.real, z.imag), "s_0'", pos=45, size="scriptsize", gap=3)

    for v, k in TILES:
        if k % 2 == 0:
            b.region(xy(outline(v, 1e-3)), color="accent", k=0.55)
    for p, q in edges([v for v, _ in TILES]):
        b.path(xy(geo(p, q, 1e-3)), color="ink", width=0.35)
    b.path(xy(outline(HEPTAGON)), color="ink", width=1.4, closed=True)
    b.circle((0, 0), 1, color="ink", width=1.0)
