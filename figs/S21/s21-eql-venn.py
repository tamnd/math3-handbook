"""S21, Chapter 7, fig:eql-venn (02-eql-rules.md).

Two events A and B as two overlapping circles in the rectangle of the sample space Omega. The lens is A cap B,
which the sum P(A) + P(B) covers two times.
"""
import math

from mhb.figlib import FULL, figure

R, D = 1.3, 1.5          # radius of each circle and distance of the centres
CA, CB = (-D / 2, 0.0), (D / 2, 0.0)
assert D < 2 * R          # the circles overlap


def lens(n=40):
    """The boundary of the overlap of the two circles."""
    h = math.acos((D / 2) / R)
    pts = [(CA[0] + R * math.cos(t), R * math.sin(t)) for t in [-h + 2 * h * i / n for i in range(n + 1)]]
    pts += [(CB[0] + R * math.cos(t), R * math.sin(t)) for t in [math.pi - h + 2 * h * i / n for i in range(n + 1)]]
    return pts


@figure("s21-eql-venn", size=(FULL * 0.55, 2.0), alt="A rectangle labelled Omega with two overlapping circles A and B inside. The two circles are lightly shaded, and the lens where they overlap is shaded darker and labelled A intersect B.")
def venn(c):
    c.polygon([(-3.2, -1.8), (3.2, -1.8), (3.2, 1.8), (-3.2, 1.8)], color="ink")
    c.circle(CA, R, color="ink", fill=None)
    c.circle(CB, R, color="ink", fill=None)
    c.region([(CA[0] + R * math.cos(t / 72 * math.pi), R * math.sin(t / 72 * math.pi)) for t in range(144)],
             color="accent", k=0.85)
    c.region([(CB[0] + R * math.cos(t / 72 * math.pi), R * math.sin(t / 72 * math.pi)) for t in range(144)],
             color="accent", k=0.85)
    c.region(lens(), color="accent", k=0.45)
    c.label((-3.2, 1.8), r"\Omega", pos="below right")
    c.label((CA[0] - 0.55, 0.0), "A", pos="center")
    c.label((CB[0] + 0.55, 0.0), "B", pos="center")
    c.label((0, -1.3), r"A \cap B", pos="below", size="footnotesize")
    c.segment((0, -0.45), (0, -1.3), color="muted", width=0.4)
