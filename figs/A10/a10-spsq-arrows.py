"""A10, Chapter 8, fig:spsq-arrows. The differentials d_1 to d_4 that leave one place, with lines of constant total degree."""

from mhb.figlib import FULL, figure

START = (1, 4)
ENDS = {r: (START[0] + r, START[1] - r + 1) for r in range(1, 5)}
assert ENDS == {1: (2, 4), 2: (3, 3), 3: (4, 2), 4: (5, 1)}
assert all(p + q == sum(START) + 1 for p, q in ENDS.values())

ALT = ("A grid of places with p to the right and q upward. Gray lines slope down to the right through places of the same "
       "total degree. From the place (1, 4) four colored arrows leave: d 1 to (2, 4), d 2 to (3, 3), d 3 to (4, 2) and "
       "d 4 to (5, 1). All four ends lie on the next gray line.")
S = 1.5


@figure("a10-spsq-arrows", size=(FULL, 3.1), alt=ALT)
def arrows(c):
    for n in range(4, 8):
        p0, p1 = max(-0.3, n - 5.3), min(6.3, n + 0.3)
        c.segment((S * p0, n - p0), (S * p1, n - p1), color="light", width=1.2 if n in (5, 6) else 0.7)
    for p in range(7):
        for q in range(6):
            c.point((S * p, q), r=1.2, color="muted")
        c.label((S * p, -0.35), str(p), pos="center", size="footnotesize")
    for q in range(6):
        c.label((-0.6, q), str(q), pos="center", size="footnotesize")
    c.label((S * 6 + 0.6, -0.35), "p", pos="center")
    c.label((-0.6, 5.55), "q", pos="center")
    a, b = S * START[0], START[1]
    for r, (p, q) in ENDS.items():
        u, v = S * p, q
        f = 0.14 / ((u - a) ** 2 + (v - b) ** 2) ** 0.5
        c.arrow((a + f * (u - a), b + f * (v - b)), (u - f * (u - a), v - f * (v - b)), color="accent", width=1.0)
        c.point((u, v), r=2.2)
        c.label((u + 0.14, v + 0.1), f"d_{r}", pos="above right", color="accent", halo=True)
    c.point((a, b), r=2.6, color="accent")
