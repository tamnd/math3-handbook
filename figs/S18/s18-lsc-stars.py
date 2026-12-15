"""S18, Chapter 11, fig:lsc-stars (05-lsc-stars-music.md).

Apparent magnitudes from -27 to 7, brighter to the left. Sun -26.7, full Moon -12.7, Venus -4.6, Sirius -1.5,
Vega 0.0, Polaris 2.0, the faintest stars seen with the eye 6.
"""
from mhb.figlib import FULL, figure

THINGS = [(-26.7, "Sun"), (-12.7, "full Moon"), (-4.6, "Venus"), (-1.5, "Sirius"), (0.0, "Vega"),
          (2.0, "Polaris"), (6.0, "faintest")]
assert abs(10 ** (0.4 * 14) - 3.98e5) < 1e3


@figure("s18-lsc-stars", size=(FULL, 1.05), aspect="auto", alt="A scale of magnitudes from minus 27 to 7. Dots mark the Sun at minus 26.7, the full Moon at minus 12.7, Venus at minus 4.6, Sirius at minus 1.5, Vega at 0, Polaris at 2 and the faintest stars seen with the eye at 6. An arrow points to the left with the word brighter.")
def fig(c):
    c.path([(-28, 0), (7, 0)], color="ink", width=0.6)
    for k in range(-25, 10, 5):
        c.tick((k, 0), length=4)
        c.label((k, 0), f"{k}" if k >= 0 else f"-{-k}", pos="below", size="scriptsize", gap=3)
    for i, (m, name) in enumerate(THINGS):
        y = 0.45 if i % 2 == 0 else 0.95
        c.segment((m, 0.1), (m, y - 0.05), color="light", width=0.4)
        c.point((m, y), color="accent")
        c.text((m, y), name, pos="above", size="scriptsize", color="accent")
    c.arrow((-18, -0.75), (-26, -0.75), color="muted", width=0.5)
    c.text((-17.5, -0.75), "brighter", pos="right", size="scriptsize", color="muted")
    c.view(-29, 8.5, -1.0, 1.5)
