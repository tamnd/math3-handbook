"""F2, Chapter 9, fig:dfn-ax-grothendieck. The plan of the proof of the Ax-Grothendieck theorem: from a finite field L,
to the algebraic closure K_p of F_p, to ACF_p, to C, with the tool of each step on the arrows.

The program checks the first step on a small case: over F_5, the injective map x -> x^3 is surjective, and the map
x -> x^2 is neither.
"""

from mhb.figlib import FULL, figure

P = 5
cube = {x ** 3 % P for x in range(P)}
square = {x ** 2 % P for x in range(P)}
assert len(cube) == P and len(square) < P

BOXES = [
    (r"L \models \sigma_{n,d}", r"\text{finite field}"),
    (r"K_p \models \sigma_{n,d}", r"\text{closure of } \mathbb{F}_p"),
    (r"\mathrm{ACF}_p \models \sigma_{n,d}", r"\text{each prime } p"),
    (r"\mathbb{C} \models \sigma_{n,d}", r"\text{characteristic } 0"),
]
TOOLS = ["union", "completeness", "compactness"]

ALT = ("Four rounded boxes in a row joined by arrows. Box 1: L satisfies sigma n d, a finite field, by the "
       "pigeonhole principle. Box 2: K p satisfies sigma n d, the closure of F p. Box 3: ACF p entails sigma n d, "
       "for each prime p. Box 4: C satisfies sigma n d, characteristic 0. The arrows are labelled union, "
       "completeness and compactness.")

H_IN = 1.15


@figure("f2-dfn-ax-grothendieck", size=(FULL, H_IN), alt=ALT)
def ax_grothendieck(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    bw, gap = 2.65, 0.83
    y0, y1 = 0.2, 1.8
    for i, (m, t) in enumerate(BOXES):
        x = 0.05 + i * (bw + gap)
        col = "accent" if i in (0, 3) else "muted"
        c.rounded_rect(x, y0, x + bw, y1, 0.2, color=col, width=0.6)
        c.label((x + bw / 2, y1 - 0.5), m, pos="center", size="footnotesize")
        c.label((x + bw / 2, y0 + 0.4), t, pos="center", size="footnotesize", color="muted")
        if i < 3:
            c.arrow((x + bw + 0.08, 1.0), (x + bw + gap - 0.08, 1.0), color="accent", width=0.6)
            c.text((x + bw + gap / 2, y1 + 0.3), TOOLS[i], size="footnotesize", color="accent")
