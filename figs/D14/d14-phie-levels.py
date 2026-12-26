"""D14, Chapter 4, fig:phie-levels. The levels of the polynomial hierarchy and their inclusions.

The program builds the inclusions from the rules of the chapter and checks that the larger class is always higher.
"""

from mhb.figlib import WIDE, figure

LEVELS = 3
AT = {"P": (0.0, 0.0)}
NAME = {"P": r"\mathrm{P} = \Delta_1^p"}
LINES = []
below = "P"
for k in range(1, LEVELS + 1):
    y = 1.8 * k - 0.9
    AT |= {f"S{k}": (-1.7, y), f"P{k}": (1.7, y)}
    NAME |= {f"S{k}": rf"\Sigma_{k}^p", f"P{k}": rf"\Pi_{k}^p"}
    LINES += [(below, f"S{k}"), (below, f"P{k}")]
    if k < LEVELS:
        AT[f"D{k + 1}"] = (0.0, y + 0.9)
        NAME[f"D{k + 1}"] = rf"\Delta_{k + 1}^p"
        LINES += [(f"S{k}", f"D{k + 1}"), (f"P{k}", f"D{k + 1}")]
        below = f"D{k + 1}"
NAME["S1"] = r"\mathrm{NP} = \Sigma_1^p"
NAME["P1"] = r"\Pi_1^p = \mathrm{coNP}"
AT |= {"PH": (0.0, 6.3), "PSPACE": (0.0, 7.2)}
NAME |= {"PH": r"\mathrm{PH}", "PSPACE": r"\mathrm{PSPACE}"}
LINES.append(("PH", "PSPACE"))
assert all(AT[a][1] < AT[b][1] for a, b in LINES)
assert len(LINES) == 2 * LEVELS + 2 * (LEVELS - 1) + 1

ALT = ("A tower of classes, joined by lines that go up from a class to a larger one. At the bottom is P, which is "
       "Delta 1. Above it are Sigma 1, which is NP, on the left and Pi 1, which is coNP, on the right. Both have "
       "lines up to Delta 2 in the middle. Delta 2 has lines up to Sigma 2 on the left and Pi 2 on the right, and "
       "both have lines up to Delta 3. Above are Sigma 3 and Pi 3. Two dotted lines lead from Sigma 3 and Pi 3 up to "
       "PH, and at the top is PSPACE. Gray texts at the left name the levels.")


@figure("d14-phie-levels", size=(WIDE, 3.6), alt=ALT)
def levels(c):
    for a, b in LINES:
        c.segment(AT[a], AT[b], width=0.8)
    for s in (-1, 1):   # the way from level 3 up to PH goes on without end
        (x, y), (_, top) = AT["S3" if s < 0 else "P3"], AT["PH"]
        c.segment((x, y), (0.62 * x, y + 0.38 * (top - y)), width=0.8)
        c.segment((0.62 * x, y + 0.38 * (top - y)), (0.0, top), width=0.8, dash="dotted")
    half = {"P": 0.75, "S1": 0.85, "P1": 0.95, "PH": 0.35, "PSPACE": 0.7}
    for n, (x, y) in AT.items():
        w = half.get(n, 0.33)
        c.rounded_rect(x - w, y - 0.27, x + w, y + 0.27, 0.08, color=None, fill="white")
        c.label((x, y), NAME[n], pos="center")
    for k in range(LEVELS + 1):
        c.text((-4.5, 0.0 if k == 0 else AT[f"S{k}"][1]), f"level {k}", size="footnotesize", color="muted")
    c.view(-5.1, 3.9, -0.35, 7.5)
