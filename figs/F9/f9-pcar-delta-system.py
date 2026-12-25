"""F9, Chapter 7, fig:pcar-delta-system. The sets A_delta on the line theta: a common root and separate upper parts."""

from mhb.figlib import FULL, figure, tint

GAMMA = 2.0
ROOT = [0.4, 0.9, 1.5]
DELTA = [2.7, 4.6, 6.5]
UPPER = [[2.7, 3.2, 4.0], [5.0, 5.5], [6.8, 7.3, 7.7]]
END = 8.6
NAMES = [r"\delta", r"\delta'", r"\delta''"]
assert max(ROOT) < GAMMA < DELTA[0]
for k in range(3):
    assert min(UPPER[k]) >= DELTA[k] and (k == 2 or max(UPPER[k]) < DELTA[k + 1])

ALT = ("Three rows of points on horizontal lines that end at theta. A shaded column on the left, below gamma, has "
       "the same three points in each row, and it has the name R. To the right of gamma each row has a tick at its "
       "own place: delta, delta' and delta''. The other points of a row are on its tick or to the right of it, and "
       "left of the tick of the next row if there is one. So no two rows share a point there.")


@figure("f9-pcar-delta-system", size=(FULL * 0.95, 1.9), alt=ALT)
def delta_system(c):
    dy = 0.85
    low = -2 * dy - 0.35
    c.rounded_rect(0.15, low, 1.78, 0.35, 0.12, color="muted", width=0.6, fill=tint("accent", 0.85))
    c.label((0.95, 0.35), "R", pos="above", size="footnotesize", gap=4)
    c.segment((GAMMA, low), (GAMMA, 0.4), color="muted", width=0.6, dash="dashed")
    c.label((GAMMA, 0.4), r"\gamma", pos="above", size="footnotesize", gap=3)
    for k, (d, up) in enumerate(zip(DELTA, UPPER)):
        y = -k * dy
        c.segment((0, y), (END, y), color="muted", width=0.6)
        c.tick((0, y), length=5)
        c.tick((END, y), length=5)
        c.label((0, y), "A_{%s}" % NAMES[k], pos="left", size="footnotesize", gap=8)
        c.label((END, y), r"\theta", pos="right", size="footnotesize", gap=5)
        c.tick((d, y), length=9, color="accent", width=1.0)
        c.label((d, y), NAMES[k], pos="above", size="footnotesize", gap=6)
        for x in ROOT + up:
            c.point((x, y), color="accent", r=2.1)
