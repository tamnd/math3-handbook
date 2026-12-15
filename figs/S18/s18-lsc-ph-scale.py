"""S18, Chapter 11, fig:lsc-ph-scale (03-lsc-ph.md).

The pH scale from 0 to 14, with the concentration of hydrogen ions 10^(-pH) mol/L under every second mark.
Rounded values: stomach acid 1.5, lemon juice 2.3, coffee 5, pure water 7, blood 7.4, seawater 8.1, household
ammonia 11.5, bleach 12.5.
"""
from mhb.figlib import FULL, figure

THINGS = [(1.5, "stomach acid"), (2.3, "lemon juice"), (5.0, "coffee"), (7.0, "pure water"), (7.4, "blood"),
          (8.1, "seawater"), (11.5, "ammonia"), (12.5, "bleach")]
assert all(0 <= p <= 14 for p, _ in THINGS) and abs(10 ** -7.4 - 3.98e-8) < 1e-10
LEVEL = [0.55, 1.05, 0.55, 0.55, 1.05, 1.55, 0.55, 1.05]


@figure("s18-lsc-ph-scale", size=(FULL, 1.55), aspect="auto", alt="A horizontal pH scale from 0 to 14. Above it, dots for stomach acid at 1.5, lemon juice at 2.3, coffee at 5, pure water at 7, blood at 7.4, seawater at 8.1, ammonia at 11.5 and bleach at 12.5. Below every second mark, the concentration of hydrogen ions: 1, 10 to the minus 2, and so on down to 10 to the minus 14 moles per litre. Acid is to the left of 7 and basic to the right.")
def fig(c):
    c.path([(0, 0), (14, 0)], color="ink", width=0.6)
    for k in range(15):
        c.tick((k, 0), length=5 if k % 2 == 0 else 3)
        c.label((k, 0), str(k), pos="above", size="scriptsize", gap=3.5)
    for k in range(0, 15, 2):
        c.label((k, 0), "1" if k == 0 else f"10^{{-{k}}}", pos="below", size="scriptsize", color="muted", gap=3.5)
    for (p, name), y in zip(THINGS, LEVEL):
        c.segment((p, 0.3), (p, y - 0.06), color="light", width=0.4)
        c.point((p, y), color="accent")
        c.text((p, y), name, pos="above", size="scriptsize", color="accent")
    c.text((3.5, -0.75), "acid", pos="center", size="scriptsize")
    c.text((10.5, -0.75), "basic", pos="center", size="scriptsize")
    c.text((14.4, -0.4), "mol/L", pos="right", size="scriptsize", color="muted")
    c.view(-0.5, 15.6, -0.95, 2.0)
