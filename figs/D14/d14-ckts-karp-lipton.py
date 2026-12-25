"""D14, Chapter 6, fig:ckts-karp-lipton. Two orders of the quantifiers in the theorem of Karp and Lipton."""

from mhb.figlib import WIDE, figure, tint

ROWS = [("y", "z", None), ("C", "y", "z")]
SIGN = [(r"\forall y", r"\exists z"), (r"\exists C", r"\forall y")]
assert ROWS[0][0] == ROWS[1][1] and ROWS[0][1] == ROWS[1][2]   # z comes after y in both rows

ALT = ("Two rows of boxes. The upper row has the box for all y, then a colored box there is z, then a box test. Arrows "
       "lead from box to box. Under the arrow to the box with z stands the word guess. The lower row has a colored "
       "box there is C, then the box for all y, then a box z = C(x, y), then a box test. The box with z in the "
       "lower row is white, because z is computed. Under the arrow to it stands the word compute. The boxes test "
       "stand one above the other. At the left are the names Pi 2 for the upper row and Sigma 2 for the lower row.")


@figure("d14-ckts-karp-lipton", size=(WIDE, 2.2), alt=ALT)
def karp_lipton(c):
    h, x = 0.3, [0.0, 2.0, 4.4, 6.6]

    def box(k, y, tex, w, fill="white"):
        c.rounded_rect(x[k] - w, y - h, x[k] + w, y + h, 0.08, fill=fill)
        c.label((x[k], y), tex, pos="center")

    color, up, low = tint("accent", 0.7), 1.3, 0.0
    c.arrow((x[1] + 0.5, up), (x[2] - 0.5, up), width=0.8)
    c.arrow((x[2] + 0.5, up), (x[3] - 0.5, up), width=0.8)
    c.arrow((x[0] + 0.5, low), (x[1] - 0.5, low), width=0.8)
    c.arrow((x[1] + 0.5, low), (x[2] - 0.95, low), width=0.8)
    c.arrow((x[2] + 0.95, low), (x[3] - 0.5, low), width=0.8)
    box(1, up, SIGN[0][0], 0.5)
    box(2, up, SIGN[0][1], 0.5, color)
    box(0, low, SIGN[1][0], 0.5, color)
    box(1, low, SIGN[1][1], 0.5)
    box(2, low, "z = C(x, y)", 0.95)
    for y in (up, low):
        c.rounded_rect(x[3] - 0.5, y - h, x[3] + 0.5, y + h, 0.08, fill="white")
        c.text((x[3], y), "test", pos="center")
    c.text(((x[1] + x[2]) / 2, up), "guess", pos="below", size="footnotesize", color="muted")
    c.text(((x[1] + x[2] - 0.45) / 2, low), "compute", pos="below", size="footnotesize", color="muted")
    c.label((-0.9, up), r"\Pi_2^p", pos="left")
    c.label((-0.9, low), r"\Sigma_2^p", pos="left")
    c.view(-1.7, 7.3, -0.5, 1.8)
