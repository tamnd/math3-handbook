"""F12, Chapter 1, fig:srcm-timeline. The dates of the main sources and persons of Chapter 1 on one axis from 2000 BCE
to 2000 CE. Each date is the one that an opened source of the chapter gives: Hoyrup 2017 p. 8 (BM 13901), Robson 2001
p. 172 (Plimpton 322), Heath 1921 vol. I pp. 67, 113, 354 (Pythagoras, Iamblichus, Euclid, Archimedes, Vitruvius),
Heath 1908 vol. I pp. 46-48 (Theon, the Bodleian manuscript of 888) and its preface (Heiberg), Hoyrup 2017 p. 113
(al-Khwarizmi), Chivall et al. 2024 p. 7 (Bakhshali, four folios), the 1545 Ars Magna, and Liouville 1846 (Galois).
A year BCE is a negative number here; there is no year 0, which does not matter at this scale."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

# (label, first year, last year, row). A single year has first == last.
ITEMS = [
    ("BM 13901", -1800, -1600, 1),
    ("Plimpton 322", -1822, -1762, 2),
    ("Pythagoras", -572, -497, 3),
    ("Euclid", -300, -300, 1),
    ("Archimedes", -287, -212, 2),
    ("Vitruvius", -100, -1, 4),
    ("Iamblichus", 300, 350, 3),
    ("Theon", 300, 400, 1),
    ("al-Khwarizmi", 800, 850, 4),
    ("Bodleian Euclid", 888, 888, 2),
    ("Bakhshali", 889, 979, 1),
    ("Cardano", 1545, 1545, 1),
    ("Heiberg", 1883, 1888, 2),
    ("Galois", 1831, 1846, 4),
]
X0, X1 = -2000, 2000
U = 800.0  # years per unit
ROW = 0.42
CH = 0.075  # a rough width of one character of footnotesize text, in units of the page (1 unit = 1 in)

for name, a, b, r in ITEMS:
    assert X0 < a <= b < X1, name


def mid(a, b):
    return (a + b) / 2 / U


# Labels in one row must not meet: a label is centred on its item and is about CH per character wide.
for r in (1, 2, 3, 4):
    row = sorted((mid(a, b), len(n) * CH) for n, a, b, rr in ITEMS if rr == r)
    for (m0, w0), (m1, w1) in zip(row, row[1:]):
        assert m1 - m0 > (w0 + w1) / 2 + 0.05, (r, m0, m1)

ALT = ("A horizontal axis from 2000 BCE to 2000 CE with ticks and light vertical lines every 500 years. Above it, in four rows, marks with "
       "names: BM 13901 from 1800 to 1600 BCE, Plimpton 322 from 1822 to 1762 BCE, Pythagoras about 572 to 497 BCE, Euclid "
       "about 300 BCE, Archimedes 287 to 212 BCE, Vitruvius in the first century BCE, Iamblichus and Theon in the "
       "fourth century CE, al-Khwarizmi in the early ninth century, the Bodleian Euclid of 888, the Bakhshali "
       "manuscript 889 to 979, Cardano 1545, Galois 1831 to 1846, and Heiberg 1883 to 1888.")


@figure("f12-srcm-timeline", size=(5.3, 2.0), aspect="equal", alt=ALT)
def draw(c):
    c.segment((X0 / U, 0), (X1 / U, 0), color="ink", width=style.AXIS)
    names = {-2000: "2000 BCE", -1000: "1000 BCE", 1000: "1000 CE", 2000: "2000 CE"}
    for t in range(X0, X1 + 1, 500):
        c.segment((t / U, 0), (t / U, 4.4 * ROW), color="light", width=style.GRID)
        c.tick((t / U, 0))
        if t in names:
            c.label((t / U, 0), names[t], pos="below", size="footnotesize", math=False)
    for name, a, b, r in ITEMS:
        y = r * ROW
        if a == b:
            c.point((a / U, y), color="accent")
        else:
            c.segment((a / U, y), (max(b / U, a / U + 0.03), y), color="accent", width=2.4)
        c.label((mid(a, b), y), name, pos="above", size="footnotesize", math=False, gap=1.2)
