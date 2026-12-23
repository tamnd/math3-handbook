"""G17, Chapter 1, fig:wmet-heisenberg.

The ball of radius 4 about 1 in the integer Heisenberg group with the generators x and y, drawn at the points (p, q, r)
of the matrices with the entries p, q above the diagonal and r in the corner. The unit of r is shorter
in the picture. The step x adds 1 to p; the step y adds 1 to q and p to r. The heavy path reads xyx^-1y^-1 and ends at
z = (0, 0, 1).
"""

from mhb.figlib import FULL, Camera, figure

R = 4


def at(g):
    return g[0], g[1], 0.5 * g[2]


def mul(g, h):
    return g[0] + h[0], g[1] + h[1], g[2] + h[2] + g[0] * h[1]


X, Y = (1, 0, 0), (0, 1, 0)
GENS = {"x": X, "y": Y, "X": (-1, 0, 0), "Y": (0, -1, 0)}
assert all(mul(GENS[s], GENS[s.swapcase()]) == (0, 0, 0) for s in GENS)


def ball(n):
    dist, sphere = {(0, 0, 0): 0}, [(0, 0, 0)]
    for k in range(1, n + 1):
        new = []
        for g in sphere:
            for s in GENS.values():
                h = mul(g, s)
                if h not in dist:
                    dist[h] = k
                    new.append(h)
        sphere = new
    return dist


BALL = ball(R)
assert [sum(d <= k for d in BALL.values()) for k in range(R + 1)] == [1, 5, 17, 53, 135]
WAY = [(0, 0, 0)]
for name in "xyXY":
    WAY.append(mul(WAY[-1], GENS[name]))
assert WAY[-1] == (0, 0, 1) and BALL[(0, 0, 1)] == 4

ALT = ("A cloud of 135 dots in space, joined by thin lines. The dots lie in layers, a wide layer in the middle and "
       "smaller ones above and below. A heavy path starts at the middle dot 1, takes four steps round and "
       "ends at the dot z right above 1.")


@figure("g17-wmet-heisenberg", size=(FULL, 3.2), alt=ALT)
def heisenberg(c):
    c.camera = Camera(-62, 20)
    for g in BALL:
        for s in (X, Y):
            h = mul(g, s)
            if h in BALL:
                c.path([at(g), at(h)], color="muted" if s == X else "light", width=0.45 if s == X else 0.6)
    order = sorted(BALL, key=lambda g: float(c.camera.depth(at(g))))
    for g in order:
        if g not in WAY:
            c.point(at(g), r=1.25, color="muted")
    for p, q in zip(WAY, WAY[1:]):
        c.path([at(p), at(q)], color="accent", width=1.8, arrow="->")
    for g in WAY:
        c.point(at(g), r=2.2, color="accent")
    c.label(at(WAY[0]), "1", pos="left", gap=3.0, halo=True)
    c.label(at(WAY[-1]), "z", pos="left", gap=3.0, halo=True)
