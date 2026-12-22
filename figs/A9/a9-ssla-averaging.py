"""A9, Chapter 5, fig:ssla-averaging. The average over a group beside the Casimir element.

A diagram with no computed numbers: two chains of three boxes that both end in an invariant complement.
"""

from mhb.figlib import FULL, figure, tint

LEFT = [r"\text{a projection } \pi : V \to W", r"\bar\pi = \frac{1}{\lvert G \rvert} \sum_{g} g\pi g^{-1}",
        r"V = W \oplus \ker \bar\pi"]
RIGHT = [r"\mathcal{W} \subset \mathcal{V} \text{ of codimension } 1", r"\textstyle c = \sum_i x_iy_i,\ \ c\psi = 0",
         r"V = W \oplus \ker \psi"]

ALT = ("Two columns of three boxes joined by arrows downward. Left, for a finite group G: a projection pi from V to W, "
       "the average pi-bar of g pi g^{-1} over G, and V = W plus ker pi-bar. Right, for a semisimple Lie algebra L: "
       "script W in script V of codimension 1, the Casimir element c with c psi = 0, and V = W plus ker psi.")


@figure("a9-ssla-averaging", size=(FULL, 2.6), alt=ALT)
def averaging(c):
    for x, head, items in ((0, r"\text{finite group } G", LEFT), (2.65, r"\text{semisimple algebra } L", RIGHT)):
        c.label((x + 1.15, 0.06), head, pos="above", size="footnotesize")
        for i, t in enumerate(items):
            y = -0.72 * i
            mid = i == 1
            c.rounded_rect(x, y - 0.5, x + 2.3, y, 0.06, fill=tint("accent", 0.82) if mid else None,
                           color="accent" if mid else "ink", width=0.7)
            c.label((x + 1.15, y - 0.25), t, pos="center", size="footnotesize")
            if i:
                c.arrow((x + 1.15, y + 0.2), (x + 1.15, y + 0.02), color="ink", width=0.8)
