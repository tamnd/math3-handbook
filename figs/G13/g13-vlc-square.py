"""G13, Chapter 6, fig:vlc-square. The square of a valuative diagram with a lift, and a path with its shadow."""

from mhb.figlib import FULL, figure, tint

GAP = 6.0
path = lambda s: (s, 1.65 + 0.35 * (s - 1.0) * (s - 0.2))
PTS = [path(-0.2 + 2.0 * i / 40) for i in range(41)]
END = PTS[-1]
assert abs(END[0] - 1.8) < 1e-9

ALT = ("Left, a square with the corners Spec K, X, Spec R and S. A dashed arrow c goes from Spec R up to X. Right, a region X above "
       "a line S. A path a in the region ends at a point c, and below it the path b in S ends at a point.")


@figure("g13-vlc-square", size=(FULL, 2.2), alt=ALT)
def square(c):
    w, h = 2.9, 2.1
    c.label((0, h), "\\operatorname{Spec} K", pos="center")
    c.label((w, h), "X", pos="center")
    c.label((0, 0), "\\operatorname{Spec} R", pos="center")
    c.label((w, 0), "S", pos="center")
    c.arrow((0.75, h), (w - 0.3, h), color="ink", width=0.8)
    c.arrow((0.75, 0), (w - 0.3, 0), color="ink", width=0.8)
    c.arrow((0, h - 0.32), (0, 0.32), color="ink", width=0.8)
    c.arrow((w, h - 0.32), (w, 0.32), color="ink", width=0.8)
    c.path([(0.5, 0.36), (w - 0.28, h - 0.28)], color="accent", width=1.1, dash="dashed", arrow="->")
    c.label((w / 2 + 0.2, h), "a", pos="above", gap=4)
    c.label((w / 2 + 0.2, 0), "b", pos="below", gap=4)
    c.label((0, h / 2), "j", pos="left", gap=5)
    c.label((w, h / 2), "f", pos="right", gap=5)
    c.label((w / 2 - 0.1, h / 2 + 0.05), "c", pos="above", gap=6, color="accent")
    x0 = GAP
    c.rounded_rect(x0 - 0.7, 1.05, x0 + 2.5, 2.65, 0.25, fill=tint("accent", 0.93), color="muted", width=0.6)
    c.curve([(x0 + p, q) for p, q in PTS], color="ink", width=1.2)
    c.point((x0 + END[0], END[1]), color="accent", r=2.8)
    c.label((x0 + END[0], END[1]), "c", pos="right", gap=7, color="accent")
    c.label((x0 + 0.3, path(0.3)[1]), "a", pos="above", gap=6)
    c.segment((x0 - 0.7, 0), (x0 + 2.5, 0), color="muted", width=0.7)
    c.segment((x0 - 0.2, 0), (x0 + END[0], 0), color="ink", width=1.4)
    c.point((x0 + END[0], 0), color="ink", r=2.6)
    c.label((x0 + 0.6, 0), "b", pos="below", gap=5)
    c.segment((x0 + END[0], END[1] - 0.18), (x0 + END[0], 0.14), color="muted", width=0.6, dash="dashed")
    c.label((x0 + 2.5, 1.85), "X", pos="right", gap=7)
    c.label((x0 + 2.5, 0), "S", pos="right", gap=7)
