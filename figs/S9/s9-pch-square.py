"""S9, Chapter 7, fig:pch-square. Why up p % and down p % lose p^2/100 %: a square of side 1 (the start) and a
rectangle of sides 1 + r and 1 - r, with r = p/100. The rectangle gains a strip r by 1 - r on the right and loses a
strip 1 by r at the top; what is lost and not won back is the small square r by r. Drawn with r = 0.3."""

from mhb.figlib import FULL, figure, tint

R = 0.3
S = 3.2


@figure("s9-pch-square", size=(FULL, 1.9), alt="A unit square with a strip of height r cut from its top and a strip of width r added on its right; the corner square of side r is lost.")
def square(c):
    s, r = S, R * S
    c.polygon([(0, 0), (s - 0, 0), (s, s - r), (0, s - r)], color="ink", width=0.8, fill=tint("muted", 0.8))
    c.polygon([(s, 0), (s + r, 0), (s + r, s - r), (s, s - r)], color="ink", width=0.8, fill=tint("accent", 0.6))
    c.polygon([(0, s - r), (s, s - r), (s, s), (0, s)], color="ink", width=0.8, dash="dashed", fill="white")
    c.polygon([(s, s - r), (s + r, s - r), (s + r, s), (s, s)], color="ink", width=0.8, dash="dashed",
              fill=tint("accent", 0.85))
    c.label((s + r / 2, s - r / 2), r"r^2", size="small")
    c.text((s / 2, s - r / 2), "lost", size="small")
    c.text((s + r / 2, (s - r) / 2), "won", size="small")
    c.brace((s, -0.15), (0, -0.15), "1", size="small")
    c.brace((s + r, -0.15), (s, -0.15), "r", size="small")
    c.brace((s + r + 0.15, s - r), (s + r + 0.15, 0), "1 - r", size="small")
    c.brace((-0.15, s - r), (-0.15, s), "r", size="small")
