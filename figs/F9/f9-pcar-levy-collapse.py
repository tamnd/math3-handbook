"""F9, Chapter 7, fig:pcar-levy-collapse. The cardinals below an inaccessible cardinal fall onto omega_1."""

from mhb.figlib import FULL, figure

UP = [(0.0, r"\omega"), (1.2, r"\omega_1^M"), (2.3, r"\omega_2^M"), (3.2, r"\omega_3^M"), (4.7, r"\lambda"),
      (6.4, r"\theta"), (7.6, r"(\theta^+)^M")]
KAPPA, THETA = 1.2, 6.4
DOWN = {0.0: r"\omega", 1.2: r"\omega_1", 6.4: r"\omega_2", 7.6: r"\omega_3"}
H = 1.5


def image(x):                                   # the size in M[G] of the cardinal at x
    return KAPPA if KAPPA < x < THETA else x


assert {image(x) for x, _ in UP} == set(DOWN)

ALT = ("Two horizontal lines. The upper one is M, with the points omega, omega_1, omega_2, omega_3, dots, lambda, "
       "dots, theta and theta^+. The lower one is M[G], with the points omega, omega_1, omega_2 and omega_3. Arrows "
       "go straight down from omega, omega_1, theta and theta^+. The upper points omega_2, omega_3 and lambda are "
       "hollow, and their dashed arrows all go to the lower omega_1. So theta stands above the lower omega_2.")


@figure("f9-pcar-levy-collapse", size=(FULL * 0.92, 1.7), alt=ALT)
def levy_collapse(c):
    for y, s in ((H, "M"), (0, "M[G]")):
        c.segment((-0.3, y), (8.2, y), color="muted", width=0.6)
        c.label((-0.3, y), s, pos="left", size="footnotesize", gap=6)
    for x, s in UP:
        lost = image(x) != x
        t = 0.09 / H
        z = image(x)
        end = (z + 0.1 * (x - z) + (0.05 if lost else 0), 0.1)
        c.arrow((x + t * (z - x), H - 0.09), end if lost else (x, 0.1), color="accent" if lost else "ink",
                width=0.9, dash="dashed" if lost else "solid")
        c.point((x, H), r=2.0, hollow=lost)
        c.label((x, H), s, pos="above", size="footnotesize", gap=5)
    for x in (3.95, 5.55):
        c.label((x, H), r"\cdots", pos="above", size="footnotesize", gap=7)
    for x, s in DOWN.items():
        c.point((x, 0), r=2.0)
        c.label((x, 0), s, pos="below", size="footnotesize", gap=5)
