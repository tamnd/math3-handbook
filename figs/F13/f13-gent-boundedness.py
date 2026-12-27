"""F13, Chapter 4, fig:gent-boundedness. The reach of a derivation without cuts, on the line of the places.
"""

from mhb.figlib import FULL, figure, tint

HALF = 3.9

HI = 1.5
ALT = ("A line of places from 0. A shaded strip lies on it from 0 to 2 to the alpha and is called the set M. It has marks "
       "at 2 to the alpha prime and at twice this value, before the end of the strip. Above the line two bows of equal length "
       "lead from 0 to the first mark, with the words first part, and from there to the second mark, with the words second "
       "part. The place of s is at most the first mark. A number n outside the strip is marked as not reached.")


@figure("f13-gent-boundedness", size=(0.95 * FULL, HI), alt=ALT)
def boundedness(c):
    W, H = (0.95 * FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, y = 0.6, 1.5
    x1, x2 = x0 + HALF, x0 + 2 * HALF
    c.polygon([(x0, y - 0.16), (x2 + 1.2, y - 0.16), (x2 + 1.2, y + 0.16), (x0, y + 0.16)], fill=tint("accent", 0.65),
              color="light", width=0.3)
    c.segment((x0, y), (W - 0.9, y), width=0.8)
    c.segment((W - 0.9, y), (W - 0.2, y), width=0.8, dash="dotted")
    for x, s in ((x0, "0"), (x1, r"2^{\alpha'}"), (x2, r"2^{\alpha'} + 2^{\alpha'}"), (x2 + 1.2, "")):
        c.tick((x, y), (0, 1), length=11)
        if s:
            c.label((x, y - 0.55), s, pos="center", size="small")
    c.label((x2 + 1.2, y + 0.55), r"2^\alpha", pos="center", size="small")
    for a, b, s in ((x0, x1, "first part of the step"), (x1, x2, "second part of the step")):
        r = (b - a) / 2 - 0.08
        pts = [((a + b) / 2 - r + 2 * r * k / 40, y + 0.3 + 3.0 * (k / 40) * (1 - k / 40)) for k in range(41)]
        c.path(pts[:-1], color="accent", width=0.9)
        c.arrow(pts[-3], pts[-1], color="accent", width=0.9)
        c.text(((a + b) / 2, y + 1.35), s, size="footnotesize", color="accent")
    c.point((x0 + 0.72 * HALF, y), r=2.0)
    c.label((x0 + 0.72 * HALF, y - 0.5), r"|s|", pos="center", size="small")
    c.brace((x2 + 1.2, y - 0.85), (x0, y - 0.85), "", amplitude=3)
    c.label(((x0 + x2 + 1.2) / 2, y - 1.23), r"M_{2^\alpha}", pos="center", size="small")
    c.point((W - 1.45, y), r=2.0, hollow=True)
    c.text((W - 1.45, y - 0.5), "not reached", size="footnotesize")
