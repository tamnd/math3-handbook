"""S20, Chapter 7, fig:rcs-stairs (03-rcs-counting.md).

The five ways to climb 4 steps with strides of 1 and 2, one panel each. Each panel shows a staircase of 4 steps (step
width 1, rise 0.6) and the climb as arcs from the floor to the top, one arc for each stride. The compositions of 4
into parts 1 and 2 are listed by a short search and checked to number F_5 = 5.
"""
from mhb.figlib import FULL, figure


def climbs(n):
    if n == 0:
        return [[]]
    out = []
    for s in (1, 2):
        if s <= n:
            out += [[s] + rest for rest in climbs(n - s)]
    return out


WAYS = climbs(4)
assert len(WAYS) == 5 and all(sum(w) == 4 for w in WAYS)
assert [len(climbs(n)) for n in range(1, 8)] == [1, 2, 3, 5, 8, 13, 21]
R = 0.6


def stairs(c, way):
    pts = [(0, 0)]
    for k in range(4):
        pts += [(k + 0.5, k * R), (k + 0.5, (k + 1) * R)]
    pts += [(4.5, 4 * R), (4.5, 0)]
    c.region(pts, color="accent", k=0.88, edge="ink", width=0.5)
    pos = 0
    for s in way:
        p0 = (pos, pos * R)
        q = (pos + s, (pos + s) * R)
        h = 0.45 + 0.25 * s
        arcpts = [(p0[0] + t / 16 * (q[0] - p0[0]), p0[1] + t / 16 * (q[1] - p0[1]) + h * 4 * (t / 16) * (1 - t / 16))
                  for t in range(17)]
        c.path(arcpts, color="accent", arrow="->", width=1.0)
        pos += s


@figure("s20-rcs-stairs", size=(FULL, 1.45), panels=5, alt="Five small staircases of four steps. On each, arcs show a way to climb: four small arcs for 1+1+1+1; two small arcs and one big arc for 1+1+2, 1+2+1 and 2+1+1, in those orders; and two big arcs for 2+2.")
def stairs_fig(*cs):
    for c, way in zip(cs, WAYS):
        stairs(c, way)
        c.caption = "+".join(str(s) for s in way)
