"""D5, Chapter 8, fig:bwd-erasures. The pairs of s erasures and e errors with 2e + s <= 16.

The program counts the pairs. TestErasures in examples/D5/rsdecode decodes random words for them.
"""

from mhb.figlib import FULL, figure

R = 16
GOOD = [(s, e) for s in range(R + 1) for e in range(R // 2 + 1) if 2 * e + s <= R]
assert len(GOOD) == 81 and (0, 8) in GOOD and (16, 0) in GOOD and (1, 8) not in GOOD

ALT = ("A lattice with s = 0 to 16 on the horizontal axis and e = 0 to 9 on the vertical axis. The points on and below "
       "the line from (0, 8) to (16, 0) are filled, and the others are hollow.")


@figure("d5-bwd-erasures", size=(FULL * 0.7, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.region([(0, 0), (16, 0), (0, 8)], color="accent")
    c.segment((0, 8), (16, 0), color="accent", width=1.0)
    for s in range(R + 1):
        for e in range(10):
            ok = (s, e) in GOOD
            c.point((s, e), color="ink" if ok else "muted", hollow=not ok, r=1.7 if ok else 1.3)
        if s % 4 == 0:
            c.label((s, -0.3), str(s), pos="below", size="scriptsize", color="muted")
    for e in range(0, 10, 2):
        c.label((-0.35, e), str(e), pos="left", size="scriptsize", color="muted")
    c.label((16.6, 0), "s", pos="right", size="footnotesize")
    c.label((0, 9.4), "e", pos="above", size="footnotesize")
