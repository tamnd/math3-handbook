"""F13, Chapter 2, fig:focl-lower-bound. The unit intervals that the instances of the first axiom cover, and the steps of the
sentence C_k for k = 3."""

from mhb.figlib import FULL, figure

TOWER = [1]
for _ in range(4):
    TOWER.append(2 ** TOWER[-1])
assert TOWER == [1, 2, 4, 16, 65536]
N = TOWER[3]

ALT = ("A number line from 0 to 16. Under it are 16 marked intervals of length 1, one for each instance of the first axiom, "
       "for y from 0 to 15. Over it are four arcs that start at 0: they end at 1, which is z sub 3, at 2, which is z sub "
       "2, at 4, which is z sub 1, and at 16, which is z sub 0.")


@figure("f13-focl-lower-bound", size=(FULL, 1.75), alt=ALT)
def lower_bound(c):
    W, H = (FULL - 0.12) * 2.54, (1.75 - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, y0 = 0.5, 1.35
    u = (W - 1.0) / N

    def X(t):
        return x0 + u * t

    c.segment((X(0), y0), (X(N), y0), width=0.5)
    for t in range(N + 1):
        c.tick((X(t), y0), (1, 0))
        big = t in (0, 1, 2, 4, 16)
        c.label((X(t), y0 - 0.3), str(t), pos="center", size="footnotesize", color="ink" if big else "muted")
    for t in range(N):
        c.segment((X(t) + 0.07, y0 - 0.62), (X(t + 1) - 0.07, y0 - 0.62), color="accent", width=1.6)
    c.text((W / 2, 0.25), "16 instances of the first axiom, each covers one interval", size="footnotesize",
           color="accent")
    for i, h in zip(range(4), (0.45, 0.85, 1.35, 2.1)):
        z = TOWER[i]
        pts = [(X(z * s / 40), y0 + 0.08 + h * (1 - (2 * s / 40 - 1) ** 2)) for s in range(41)]
        c.path(pts, color="ink", width=0.8)
        if i == 3:
            c.label((X(z / 2), y0 + 0.08 + h + 0.25), r"z_0 = 2^{z_1} = 16", pos="center", size="footnotesize")
    c.label((X(4) + 0.2, y0 + 0.75), r"z_3 = 1, \quad z_2 = 2^{z_3} = 2, \quad z_1 = 2^{z_2} = 4", pos="right",
            size="footnotesize", gap=0)
