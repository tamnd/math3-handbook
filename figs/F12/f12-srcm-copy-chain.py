"""F12, Chapter 1, fig:srcm-copy-chain. Schematic drawing after Heath 1908, vol. I, ch. V, pp. 46-48, not to scale.
Euclid's text reaches us through lost copies. One line passes through the edition of Theon of Alexandria (fourth
century CE) and gives the manuscripts F, B and V; the Vatican manuscript P keeps an edition older than Theon's.
Heiberg built his critical edition (1883-1888) from these manuscripts. Dashed boxes and arrows are lost copies."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

CH = 0.072  # a rough width of one character of small text, in units of the page (1 unit = 1 in)
BH = 0.36   # the height of a box

# name: (centre x, centre y, text, lost)
BOX = {
    "euclid": (0.0, 3.0, "Euclid, about 300 BCE", False),
    "early": (-1.6, 2.1, "lost copies", True),
    "theon": (1.2, 2.1, "Theon's edition, 4th c.", True),
    "P": (-1.95, 1.2, "P: 10th c.", False),
    "F": (-0.65, 1.2, "F: 10th c.", False),
    "B": (0.65, 1.2, "B: 888", False),
    "V": (1.95, 1.2, "V: 12th c.", False),
    "heiberg": (0.0, 0.3, "Heiberg's edition, 1883-1888", False),
}
EDGES = [("euclid", "early"), ("euclid", "theon"), ("early", "P"), ("theon", "F"), ("theon", "B"), ("theon", "V"),
         ("P", "heiberg"), ("F", "heiberg"), ("B", "heiberg"), ("V", "heiberg")]


def half_width(k):
    return max(0.5, len(BOX[k][2]) * CH / 2 + 0.1)


# Boxes in one row do not meet, and the whole drawing fits the text block.
rows = {}
for k, (x, y, _, _) in BOX.items():
    rows.setdefault(y, []).append((x - half_width(k), x + half_width(k)))
for y, spans in rows.items():
    spans.sort()
    for (a0, a1), (b0, b1) in zip(spans, spans[1:]):
        assert b0 - a1 > 0.03, (y, a1, b0)
    assert spans[0][0] > -2.65 and spans[-1][1] < 2.65
# Every manuscript but P descends from Theon's edition (Heath 1908, p. 48: the others are "Theonine").
assert {b for a, b in EDGES if a == "theon"} == {"F", "B", "V"}
assert {b for a, b in EDGES if a == "early"} == {"P"}

ALT = ("A tree of boxes from top to bottom. At the top: Euclid, about 300 BCE. Two dashed arrows lead to two dashed "
       "boxes: lost copies on the left, and Theon's edition, fourth century, on the right. A dashed arrow leads from "
       "lost copies to the box P, 10th century. Dashed arrows lead from Theon's edition to F, 10th century, B, 888, "
       "and V, 12th century. Solid arrows lead from P, F, B and V to the bottom box: Heiberg's edition, 1883 to 1888.")


@figure("f12-srcm-copy-chain", size=(5.3, 2.8), aspect="equal", alt=ALT)
def draw(c):
    for k, (x, y, text, lost) in BOX.items():
        w = half_width(k)
        c.rounded_rect(x - w, y - BH / 2, x + w, y + BH / 2, 0.06, color="muted" if lost else "ink",
                       width=style.VECTOR, dash="dashed" if lost else "solid")
        c.text((x, y), text, color="muted" if lost else "ink")
    for a, b in EDGES:
        xa, ya, _, _ = BOX[a]
        xb, yb, _, _ = BOX[b]
        lost = BOX[a][3] or BOX[b][3]
        c.arrow((xa, ya - BH / 2), (xb, yb + BH / 2 + 0.02), color="muted" if lost else "ink", width=style.VECTOR,
                dash="dashed" if lost else "solid")
