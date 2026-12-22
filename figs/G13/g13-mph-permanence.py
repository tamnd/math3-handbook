"""G13, Chapter 5, fig:mph-permanence. A property P under composition and under base change."""

from mhb.figlib import FULL, figure

P = r"\mathbf{P}"
ALT = ("Two diagrams of arrows. Left, arrows f from X to Y and g from Y to S, each with the letter P, and a bent dashed arrow with "
       "the letter P from X to S. Right, a square with the base change of X at the top left, X at the top right, S' at the bottom "
       "left and S at the bottom right. The right vertical arrow f has the letter P, and the left vertical arrow is dashed and has "
       "the letter P too.")


@figure("g13-mph-permanence", size=(FULL, 1.7), alt=ALT)
def permanence(c):
    for x, name in ((0, "X"), (2.2, "Y"), (4.4, "S")):
        c.label((x, 0), name, pos="center")
    for x, name in ((0, "f"), (2.2, "g")):
        c.arrow((x + 0.3, 0), (x + 1.9, 0), width=0.8)
        c.label((x + 1.1, 0), name, pos="below", gap=4)
        c.label((x + 1.1, 0), P, pos="above", gap=4)
    pts = [(0.15 + 4.1 * k / 40, 0.32 + 1.1 * (1 - (k / 20 - 1) ** 2)) for k in range(41)]
    c.path(pts, color="accent", width=1.0, arrow="->", dash="dashed")
    c.label((2.2, 1.42), P, pos="above", gap=4, color="accent")
    c.label((2.2, 1.42), r"g \circ f", pos="below", gap=4)
    x, y, w, h = 7.2, -0.35, 2.8, 1.9
    for p, name in (((x, y + h), "X_{S'}"), ((x + w, y + h), "X"), ((x, y), "S'"), ((x + w, y), "S")):
        c.label(p, name, pos="center")
    c.arrow((x + 0.5, y + h), (x + w - 0.3, y + h), width=0.8)
    c.arrow((x + 0.35, y), (x + w - 0.3, y), width=0.8)
    c.arrow((x + w, y + h - 0.32), (x + w, y + 0.32), width=0.8)
    c.arrow((x, y + h - 0.32), (x, y + 0.32), color="accent", width=1.0, dash="dashed")
    c.label((x + w, y + h / 2), "f", pos="left", gap=4)
    c.label((x + w, y + h / 2), P, pos="right", gap=4)
    c.label((x, y + h / 2), P, pos="left", gap=4, color="accent")
