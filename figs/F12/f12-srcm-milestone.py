"""F12, Chapter 1, fig:srcm-milestone. The six steps of the milestone of the volume, the solution of polynomial
equations, in their order, with the topic of each step and its home sections in this book (plan Section 4.4). The
boxes are in order, not on a scale of years. Years for the order check: Hoyrup 2017, p. 8 (BM 13901, Old Babylonian)
and p. 113 (al-Khwarizmi, earlier ninth century); the Ars Magna, 1545; Abel in Crelle's journal, 1826."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

# (name, topic, home, a year for the order check)
STEPS = [
    ("BM 13901", "a square and its side", "Sections 2.1, 2.4", -1700),
    ("al-Khwarizmi", "six cases", "Sections 6.1, 6.3-6.4", 825),
    ("Khayyam", "cubics by conics", "Sections 6.5, 6.6", None),
    ("Cardano and Ferrari", "cubic and quartic", "Sections 7.1, 7.3-7.7", 1545),
    ("Lagrange", "resolvents", "Sections 11.1, 11.2", None),
    ("Abel and Galois", "degree five", "Sections 11.4-11.6", 1826),
]
years = [y for *_, y in STEPS if y is not None]
assert years == sorted(years)

W, H = 1.58, 0.78   # box width and height
DX, DY = 1.86, 1.15  # distance between box centres
CH = 0.07


def centre(i):
    r, k = divmod(i, 3)
    return ((k - 1) * DX, -r * DY)


for name, d, h, _ in STEPS:
    assert max(len(name), len(d), len(h)) * CH < W - 0.05, name
assert DX - W > 0.25

ALT = ("Six boxes in two rows of three, joined by arrows in reading order. Top row: BM 13901, a square and its "
       "side, Sections 2.1 and 2.4; al-Khwarizmi, six cases, Sections 6.1, 6.3 and 6.4; Khayyam, cubics by conics, "
       "Sections 6.5 and 6.6. Bottom row: Cardano and Ferrari, cubic and quartic, Sections 7.1 and 7.3 to 7.7; "
       "Lagrange, resolvents, Sections 11.1 and 11.2; Abel and Galois, degree five, Sections 11.4 to 11.6.")


@figure("f12-srcm-milestone", size=(5.3, 2.2), aspect="equal", alt=ALT)
def draw(c):
    for i, (name, d, h, _) in enumerate(STEPS):
        x, y = centre(i)
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.08, color="accent", width=style.VECTOR)
        c.text((x, y + 0.22), name, size="footnotesize")
        c.text((x, y), d, size="footnotesize", color="muted")
        c.text((x, y - 0.22), h, size="footnotesize")
    for i in (0, 1, 3, 4):
        (x0, y0), (x1, y1) = centre(i), centre(i + 1)
        c.arrow((x0 + W / 2 + 0.03, y0), (x1 - W / 2 - 0.03, y1), color="ink", width=style.VECTOR)
    (x2, y2), (x3, y3) = centre(2), centre(3)
    ym = (y2 + y3) / 2
    c.path([(x2, y2 - H / 2 - 0.02), (x2, ym), (x3, ym), (x3, y3 + H / 2 + 0.03)], color="ink", width=style.VECTOR,
           arrow="->")
