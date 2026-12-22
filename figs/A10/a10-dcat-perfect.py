"""A10, Chapter 12, fig:dcat-perfect. Perfect complexes, bounded complexes and all complexes of abelian groups."""

from mhb.figlib import FULL, figure

ALT = ("Three nested rounded rectangles. The inner one, colored, has the name perfect and the examples Z, Z/6 shifted by 1, "
       "and the complex Z to Z with the map 2. The middle one has the name D b of Ab and the examples Q, Q/Z, and an "
       "infinite direct sum of copies of Z. The outer one has the name D of Ab and the examples: the direct sum of Z/2 "
       "shifted by n for all n at least 0, and the product of the Q shifted by minus n.")


@figure("a10-dcat-perfect", size=(FULL, 2.5), alt=ALT)
def perfect(c):
    c.rounded_rect(0, 0, 13.4, 4.0, 0.35, color="muted", width=0.9)
    c.rounded_rect(0.35, 0.35, 8.9, 3.45, 0.3, color="ink", width=0.9)
    c.region([(0.75, 0.75), (4.75, 0.75), (4.75, 2.8), (0.75, 2.8)], color="accent", k=0.85, edge="accent", width=1.0)
    c.label((2.75, 2.45), r"\text{perfect}", pos="center", size="small", color="accent")
    c.label((1.6, 1.85), r"\mathbb{Z}", pos="center")
    c.label((3.6, 1.85), r"\mathbb{Z}/6\,[1]", pos="center")
    c.label((2.75, 1.15), r"\mathbb{Z} \xrightarrow{2} \mathbb{Z}", pos="center")
    c.label((6.9, 3.1), r"\mathsf{D}^b(\mathsf{Ab})", pos="center", size="small")
    c.label((5.8, 1.9), r"\mathbb{Q}", pos="center")
    c.label((7.7, 1.9), r"\mathbb{Q}/\mathbb{Z}", pos="center")
    c.label((6.8, 0.95), r"\mathbb{Z}^{(\mathbb{N})}", pos="center")
    c.label((11.2, 3.5), r"\mathsf{D}(\mathsf{Ab})", pos="center", size="small")
    c.label((11.2, 2.4), r"\bigoplus_{n \geq 0} \mathbb{Z}/2\,[n]", pos="center")
    c.label((11.2, 1.0), r"\prod_{n \geq 0} \mathbb{Q}[-n]", pos="center")
