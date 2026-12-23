"""G13, Chapter 6, fig:vlc-domination. A point x on the closed set Z, and the rings A, R and the fields kappa(eta), K."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure, tint

INCLUSIONS = {("A", "k"), ("k", "K"), ("A", "R"), ("R", "K")}
PLACE = {"A": (6.4, 0), "k": (5.1, 1.35), "R": (7.7, 1.35), "K": (6.4, 2.7)}
TEX = {"A": "A", "k": "\\kappa(\\eta)", "R": "R", "K": "K"}
assert all(PLACE[a][1] < PLACE[b][1] for a, b in INCLUSIONS)

ALT = ("Left, a coloured region Z with the label eta, and a marked point x in it. Right, a diamond of lines: A at the bottom, the field "
       "kappa(eta) on the left, the ring R on the right and the field K at the top.")


@figure("g13-vlc-domination", size=(FULL, 2.2), alt=ALT)
def domination(c):
    blob = [(1.3 + (1.55 + 0.18 * cos(3 * a)) * cos(a), 1.3 + (1.05 + 0.12 * sin(2 * a)) * sin(a))
            for a in (2 * pi * i / 120 for i in range(120))]
    c.polygon(blob, fill=tint("accent", 0.8), color="accent", width=0.8)
    c.label((0.7, 1.75), "\\eta", pos="center")
    c.point((1.9, 0.95), color="ink", r=2.6)
    c.label((1.9, 0.95), "x", pos="right", gap=6)
    c.label((1.3, 0.1), "Z", pos="below", gap=8)
    for a, b in sorted(INCLUSIONS):
        (x0, y0), (x1, y1) = PLACE[a], PLACE[b]
        dx, dy = x1 - x0, y1 - y0
        s = 0.27
        c.segment((x0 + s * dx, y0 + s * dy), (x1 - s * dx, y1 - s * dy), color="accent" if "R" in (a, b) else "muted", width=1.0)
    for n, p in PLACE.items():
        c.label(p, TEX[n], pos="center", color="accent" if n == "R" else "ink")
    c.label((7.35, 0.55), "\\mathfrak{m}_R \\cap A = \\mathfrak{m}_A", pos="right", gap=4, size="footnotesize", color="accent")
