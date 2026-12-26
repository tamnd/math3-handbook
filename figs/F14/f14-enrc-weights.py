"""F14, Chapter 7, fig:enrc-weights. A conical limit and a weighted limit on the one-way line, d(x, y) = (y - x)^+.

The program checks on a grid that the maximum of the costs is the distance to the limit.
"""

from mhb.figlib import FULL, figure, style

G = (2, 5, 3)
PHI = (1, 4, 0)
d = lambda x, y: max(y - x, 0)


def cost(x, phi):
    return [max(d(x, g) - p, 0) for g, p in zip(G, phi)]


LIMIT = {(0, 0, 0): 5, PHI: 3}
for phi, lim in LIMIT.items():
    assert lim == max(g - p for g, p in zip(G, phi))
    assert all(max(cost(k / 8, phi)) == d(k / 8, lim) for k in range(-40, 80))
assert [g - p for g, p in zip(G, PHI)] == [1, 1, 3]

ALT = ("Two plots with x from 0 to 6 and the cost from 0 to 5. Left: three thin lines fall with slope minus 1 from the "
       "heights 2, 5 and 3 at x = 0 and reach 0 at x = 2, x = 5 and x = 3. The thick line covers the highest of them and "
       "reaches 0 at the limit 5. Right: one thin line falls from the height 3 to 0 at x = 3, and two thin lines are the "
       "same and fall from the height 1 to 0 at x = 1. The thick line covers the highest and reaches 0 at the limit 3.")


def draw(c, phi, name):
    lim = LIMIT[phi]
    c.view(-0.5, 7.0, -0.9, 5.9)
    c.axes(0, 6.2, 0, 5.4, xlabel="x", ylabel="", xticks=sorted({g - p for g, p in zip(G, phi)}), yticks=(1, 3, 5),
           over=0.1)
    c.path([(0, d(0, lim)), (lim, 0), (6, 0)], color="accent", width=3.2)
    for i, (g, p) in enumerate(zip(G, phi)):
        t = g - p
        c.path([(0, t), (t, 0), (6, 0)], color="ink", width=style.VECTOR, dash=("solid", "solid", "dashed")[i])
    c.point((lim, 0), color="accent", r=2.6)
    c.label((lim, 0), name, pos="above right", color="accent", size="footnotesize", math=False, gap=5)


@figure("f14-enrc-weights", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def weights(a, b):
    draw(a, (0, 0, 0), "limit 5")
    a.caption = "no allowances"
    draw(b, PHI, "limit 3")
    b.caption = "allowances 1, 4, 0"
