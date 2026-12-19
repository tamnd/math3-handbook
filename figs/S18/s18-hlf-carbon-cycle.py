"""S18, Chapter 10, fig:hlf-carbon-cycle (04-hlf-dating.md).

A diagram of boxes and arrows: rays from space -> air with carbon-14 -> plant -> animal; plant and animal -> death ->
decay with the half-life 5730 years.
"""
from mhb.figlib import FULL, figure

BOXES = {"air": (0.0, 2.0, "air: carbon-14 is made"), "plant": (0.0, 0.0, "plant takes in carbon"),
         "animal": (5.0, 0.0, "animal eats the plant"), "dead": (10.0, 0.0, "after death: no intake"),
         "decay": (10.0, 2.0, "carbon-14 decays, half-life 5730 years")}
W, HH = 4.3, 0.7
assert len({(x, y) for x, y, _ in BOXES.values()}) == len(BOXES)


@figure("s18-hlf-carbon-cycle", size=(FULL * 0.95, 1.7), aspect="equal", alt="A diagram. Wavy rays from space point at a box: air, carbon-14 is made. An arrow goes down to a box: plant takes in carbon. An arrow goes right to a box: animal eats the plant. An arrow goes right to a box: after death, no intake. An arrow goes up to a box: carbon-14 decays, half-life 5730 years.")
def fig(c):
    for x, y, words in BOXES.values():
        w = W + 3.1 if "decays" in words else W  # room for the long text
        c.rounded_rect(x - w / 2, y - HH / 2, x + w / 2, y + HH / 2, 0.15, color="muted")
        c.text((x, y), words, size="footnotesize")
    c.arrow((0, 2 - HH / 2), (0, HH / 2), color="series1")
    c.arrow((W / 2, 0), (5.0 - W / 2, 0), color="series1")
    c.arrow((5.0 + W / 2, 0), (10.0 - W / 2, 0), color="series1")
    c.arrow((10.0, HH / 2), (10.0, 2 - HH / 2), color="series1")
    for k in range(3):
        c.arrow((-4.5 + 0.3 * k, 3.0 - 0.2 * k), (-2.35, 2.35 - 0.2 * k), color="series2", dash="dashed")
    c.text((-4.3, 3.05), "rays from space", pos="above", size="footnotesize", color="series2")
