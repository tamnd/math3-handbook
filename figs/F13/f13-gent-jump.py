"""F13, Chapter 4, fig:gent-jump. The jump from eta to eta + omega^xi and the way to a target by smaller jumps.
"""

from mhb.figlib import FULL, figure, tint

N, D = 4, 1.62
TARGET = 3.45
assert N - 1 < TARGET < N

HI = 1.62
ALT = ("A line of codes. It is shaded from 0 to eta, where A holds. One long bow leads from eta to eta + omega to the xi. "
       "Below it four short bows of equal length begin at eta, and each has the length omega to the xi prime. The target "
       "zeta lies between the end of the third and the end of the fourth short bow. The end of the fourth is still before "
       "eta + omega to the xi.")


def bow(c, a, b, y, h, color, width, p=2):
    """An arrow from a to b that rises to the height h. A larger even p gives a flatter top."""
    r = (b - a) / 2 - 0.05
    pts = [((a + b) / 2 - r + 2 * r * k / 40, y + h * (1 - (k / 20 - 1) ** p)) for k in range(41)]
    c.path(pts[:-1], color=color, width=width)
    c.arrow(pts[-2], pts[-1], color=color, width=width)


@figure("f13-gent-jump", size=(FULL, HI), alt=ALT)
def jump(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    y, a, b = 1.0, 3.3, 11.8
    c.polygon([(0.5, y - 0.14), (a, y - 0.14), (a, y + 0.14), (0.5, y + 0.14)], fill=tint("accent", 0.65), color="light",
              width=0.3)
    c.segment((0.5, y), (W - 0.8, y), width=0.8)
    c.segment((W - 0.8, y), (W - 0.2, y), width=0.8, dash="dotted")
    for x, s in ((0.5, "0"), (a, r"\eta"), (b, r"\eta + \omega^\xi")):
        c.tick((x, y), (0, 1), length=11)
        c.label((x, y - 0.52), s, pos="center", size="small")
    c.text(((0.5 + a) / 2, y + 0.45), "$A$ holds here", size="footnotesize", color="muted")
    bow(c, a, b, y + 0.15, 1.75, "accent", 1.2, 4)
    c.label(((a + b) / 2, y + 2.25), r"A'(\xi)", pos="center", size="small", color="accent")
    for k in range(N):
        bow(c, a + k * D, a + (k + 1) * D, y + 0.15, 0.68, "ink", 0.7)
        c.tick((a + (k + 1) * D, y), (0, 1), length=6)
        c.label((a + (k + 0.5) * D, y + 0.4), r"\omega^{\xi'}", pos="center", size="footnotesize")
    c.point((a + TARGET * D, y), r=2.2, color="accent")
    c.label((a + TARGET * D, y - 0.52), r"\zeta", pos="center", size="small", color="accent")
    assert a + N * D < b
