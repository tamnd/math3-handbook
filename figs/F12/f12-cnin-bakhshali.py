"""F12, Chapter 5, fig:cnin-bakhshali. Claims about the date of the Bakhshali manuscript, as ranges of calendar years.
From the top: the range of the 8th to the 12th century that the Bodleian press release of 2017 gives as the earlier
view; the 3rd or 4th century of that press release; the calibrated ranges (95.4 percent) of folios 15, 16, 23, 33 and
55 in Chivall et al. 2024, p. 4; and the range 889 to 979 CE for the four folios without folio 16 (p. 7). A century
is drawn as the years 1 to 100 of it, so the 3rd and 4th centuries are 201 to 400. The program checks that the range
of the four folios meets each of their own ranges (it starts one year before the range of folio 23) and that the
ranges of the press release miss it."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

FOLIOS = {"15": (773, 986), "16": (901, 1032), "23": (890, 1014), "33": (885, 995), "55": (774, 991)}
FOUR = (889, 979)
EARLIER = (701, 1200)
RELEASE = (201, 400)
for name in ("15", "23", "33", "55"):
    lo, hi = FOLIOS[name]
    assert lo <= FOUR[1] and FOUR[0] <= hi
assert RELEASE[1] < FOUR[0] and EARLIER[0] < FOUR[0] and FOUR[1] < EARLIER[1]

ROWS = ([("8th to 12th century", EARLIER, "muted"), ("release of 2017", RELEASE, "series2")]
        + [(f"folio {k}", v, "series1") for k, v in FOLIOS.items()]
        + [("four folios", FOUR, "series3")])
S = 100.0  # years per unit
DY, BAR = 0.42, 0.13
X0, X1 = 100, 1300

ALT = ("Horizontal bars of calendar years on an axis from 100 to 1300 CE. From the top: the 8th to the 12th century, "
       "701 to 1200, the earlier view; the 3rd or 4th century, 201 to 400, from the press release of 2017; folio 15, "
       "773 to 986; folio 16, 901 to 1032; folio 23, 890 to 1014; folio 33, 885 to 995; folio 55, 774 to 991; and "
       "the four folios without folio 16, 889 to 979. The bar of the press release lies far to the left of all the "
       "radiocarbon ranges. Two dotted vertical lines mark 889 and 979.")


@figure("f12-cnin-bakhshali", size=(4.25, 2.3), aspect="auto", alt=ALT)
def draw(c):
    n = len(ROWS)
    for i, (name, (lo, hi), col) in enumerate(ROWS):
        y = (n - i) * DY
        c.region([(lo / S, y - BAR), (hi / S, y - BAR), (hi / S, y + BAR), (lo / S, y + BAR)], color=col, edge=col,
                 k=0.45)
        c.text((X0 / S - 0.1, y), name, pos="left", size="footnotesize")
    c.segment((X0 / S, 0.2), (X1 / S, 0.2), color="ink", width=style.VECTOR)
    for year in range(X0, X1 + 1, 200):
        c.segment((year / S, 0.2), (year / S, 0.12), color="ink", width=style.CONSTR)
        c.text((year / S, 0.1), str(year), pos="below", size="footnotesize")
    c.segment((FOUR[0] / S, 0.2), (FOUR[0] / S, (n + 0.5) * DY), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((FOUR[1] / S, 0.2), (FOUR[1] / S, (n + 0.5) * DY), color="muted", width=style.CONSTR, dash="dotted")
    c.text((X1 / S, -0.25), "year CE", pos="below left", size="footnotesize")
