"""N16, Chapter 9, fig:orn-hierarchy. Five classes of invertible systems, each inside the next, with a system in each gap.

The picture has no data. The program asserts that the boxes are nested. The systems in the gaps have their proofs or sources in
the text after the figure.
"""

from mhb.figlib import FULL, figure, tint

ROWS = (("ergodic", "irrational rotation"), ("weakly mixing", "Chacon's map"),
        ("mixing", "horocycle flow, time 1"), ("Kolmogorov", "random walk, random scenery"),
        ("Bernoulli", "coin, cat map"))
BOXES = [(0.22 * k, 0.12 * k, 10 - 0.22 * k, 5.4 - 0.95 * k) for k in range(5)]
for (a, b, c, d), (e, f, g, h) in zip(BOXES, BOXES[1:]):
    assert a < e and b < f and c > g and d > h

ALT = ("Five boxes inside each other with the names ergodic, weakly mixing, mixing, Kolmogorov and Bernoulli from outside "
       "to inside. On the right each box has a system: irrational rotation, Chacon's map, horocycle flow at time 1, random "
       "walk in a random scenery, and in the inner box the coin and the cat map.")


@figure("n16-orn-hierarchy", size=(FULL * 0.9, 2.7), aspect="auto", alt=ALT)
def hierarchy(c):
    for k, ((x0, y0, x1, y1), (name, system)) in enumerate(zip(BOXES, ROWS)):
        c.rounded_rect(x0, y0, x1, y1, 0.18, color="accent" if k == 4 else "ink", width=0.9 if k == 4 else 0.7,
                       fill=tint("accent", 0.95 - 0.07 * k))
        c.text((x0 + 0.2, y1 - 0.47), name, pos="right")
        c.point((5.0, y1 - 0.47), color="accent", r=1.7)
        c.text((5.1, y1 - 0.47), system, pos="right", size="footnotesize")
