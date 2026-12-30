"""G27, Chapter 2, fig:pcpt-canonical. The canonical map of [0, 3] into the nerve of four intervals.

The cover is U_0 = [0, 1), U_1 = (0, 2), U_2 = (1, 3), U_3 = (2, 3] and the partition of unity is that of
ex:pcpt-interval-canonical: with h(x) = min(1, max(0, 3x - 1)), phi_0 = 1 - h(x), phi_1 = h(x) - h(x - 1),
phi_2 = h(x - 1) - h(x - 2), phi_3 = h(x - 2). The program checks on a fine grid that the functions lie in [0, 1], have
the sum 1 and vanish outside U_i (so supp phi_i lies in U_i), that at most two of them are positive at a point and then
with neighbouring indices, and the intervals on which the canonical map rests at a vertex: [0, 1/3], [2/3, 4/3],
[5/3, 7/3] and [8/3, 3].
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def h(x):
    return min(Fr(1), max(Fr(0), 3 * x - 1))


def phi(i, x):
    if i == 0:
        return 1 - h(x)
    if i == 3:
        return h(x - 2)
    return h(x - i + 1) - h(x - i)


U = [(Fr(0), Fr(1), True, False), (Fr(0), Fr(2), False, False), (Fr(1), Fr(3), False, False),
     (Fr(2), Fr(3), False, True)]


def in_u(x, i):
    a, b, ac, bc = U[i]
    return (a < x or (ac and x == a)) and (x < b or (bc and x == b))


GRID = [Fr(k, 120) for k in range(361)]
REST = {0: [], 1: [], 2: [], 3: []}
for x in GRID:
    vals = [phi(i, x) for i in range(4)]
    assert all(0 <= v <= 1 for v in vals) and sum(vals) == 1
    for i, v in enumerate(vals):
        assert v == 0 or in_u(x, i)
    pos = [i for i, v in enumerate(vals) if v > 0]
    assert len(pos) in (1, 2) and (len(pos) == 1 or pos[1] == pos[0] + 1)
    if len(pos) == 1:
        REST[pos[0]].append(x)
assert [(min(r), max(r)) for r in REST.values()] == [(0, Fr(1, 3)), (Fr(2, 3), Fr(4, 3)), (Fr(5, 3), Fr(7, 3)),
                                                    (Fr(8, 3), 3)]
for i in range(4):
    assert all(phi(i, x) == 0 for x in GRID if not (Fr(i - 1) + Fr(1, 3) < x < Fr(i + 1) - Fr(1, 3)) and
               not (i == 0 and x <= Fr(1, 3)) and not (i == 3 and x >= Fr(8, 3)))

ALT = ("Two panels. (a) Graphs over the interval from 0 to 3 of four functions in four colours. The first is 1 up to "
       "one third and falls to 0 at two thirds. The middle two rise, stay at 1 and fall, each over an interval of "
       "length 4/3. The last rises from 0 at seven thirds to 1 at eight thirds. At each point the values add up to 1. "
       "(b) A path of three edges with four coloured vertices U 0 to U 3 in a zigzag. Next to each vertex an interval "
       "of x values is written: 0 to 1/3, 2/3 to 4/3, 5/3 to 7/3, and 8/3 to 3, the points that the map sends to "
       "that vertex.")

COLOURS = ["series1", "series2", "series3", "series4"]
VERT = [(0.0, 0.0), (1.0, 0.8), (2.0, 0.0), (3.0, 0.8)]
REST_TEXT = [r"[0, \tfrac13]", r"[\tfrac23, \tfrac43]", r"[\tfrac53, \tfrac73]", r"[\tfrac83, 3]"]


@figure("g27-pcpt-canonical", size=(FULL * 0.9, 1.6), panels=2, alt=ALT)
def plot(a, b):
    a.segment((0, 0), (3, 0), color="muted", width=0.5)
    a.segment((0, 0), (0, 1.1), color="muted", width=0.5)
    for i in range(4):
        pts = [(float(x), float(phi(i, x))) for x in GRID]
        a.curve(pts, color=COLOURS[i], width=1.2)
        a.label((float(i) if i in (1, 2) else (0.15 if i == 0 else 2.85), 1.0), rf"\varphi_{i}", pos="above",
                size="footnotesize", color=COLOURS[i])
    for k in range(4):
        a.tick((k, 0), length=2.5)
        a.label((k, 0), str(k), pos="below", size="footnotesize")
    a.label((0, 1), "1", pos="left", size="footnotesize")
    a.view(-0.3, 3.2, -0.55, 1.35)
    for p, q in zip(VERT, VERT[1:]):
        b.segment(p, q, color="ink", width=1.0)
    for i, p in enumerate(VERT):
        b.point(p, rf"U_{i}", pos="above" if p[1] > 0 else "below", color=COLOURS[i], r=2.2,
                size="footnotesize")
        b.label(p, REST_TEXT[i], pos="below" if p[1] > 0 else "above", size="scriptsize", gap=5)
    b.view(-0.5, 3.5, -0.55, 1.35)
