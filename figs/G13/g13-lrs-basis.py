"""G13, Chapter 1, fig:lrs-basis. An open set W as a union of three basic sets with sections that agree.

The basic sets are discs. The program checks that U_1 meets U_2, that U_2 meets U_3, and that U_1 does not meet U_3. The
shaded lenses are the intersections.
"""

import math

from mhb.figlib import WIDE, figure, tint

R, DX = 1.0, 1.45
C = [(0.0, 0.0), (DX, 0.0), (2 * DX, 0.0)]
dist = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
assert dist(C[0], C[1]) < 2 * R and dist(C[1], C[2]) < 2 * R and dist(C[0], C[2]) > 2 * R
A = math.acos(DX / 2 / R)       # half of the angle of a lens, seen from a centre


def lens(p, q):
    """The boundary of the intersection of the two discs with the centres p (left) and q (right)."""
    one = [(p[0] + R * math.cos(t), p[1] + R * math.sin(t)) for t in (-A + 2 * A * i / 40 for i in range(41))]
    two = [(q[0] - R * math.cos(t), q[1] + R * math.sin(t)) for t in (A - 2 * A * i / 40 for i in range(41))]
    pts = one + two
    assert all(dist(x, p) < R + 1e-9 and dist(x, q) < R + 1e-9 for x in pts)
    return pts


ALT = ("Three discs in a row, U_1, U_2 and U_3, whose union is the open set W. Each disc has a section, s_1, s_2 and s_3. "
       "The first two discs overlap in a shaded lens, on which s_1 equals s_2. The last two overlap in a shaded lens, on which "
       "s_2 equals s_3.")


@figure("g13-lrs-basis", size=(WIDE, 2.3), alt=ALT)
def basis(c):
    for p, q in ((C[0], C[1]), (C[1], C[2])):
        c.path(lens(p, q), color=None, closed=True, fill=tint("accent", 0.72), layer=0)
    for i, p in enumerate(C):
        c.circle(p, R, color="accent", width=1.0)
        c.label((p[0], p[1] + R), f"U_{i + 1}", pos="above")
        x = p[0] + (-0.15 if i == 0 else 0.15 if i == 2 else 0)
        c.label((x, 0), f"s_{i + 1}", pos="center")
    for i in range(2):
        x = (i + 0.5) * DX
        c.segment((x, -0.35), (x, -1.12), color="muted", width=0.5)
        c.label((x, -1.12), f"s_{i + 1} = s_{i + 2}", pos="below", size="footnotesize")
    c.brace((2 * DX + R, -1.62), (-R, -1.62), r"W = U_1 \cup U_2 \cup U_3")
