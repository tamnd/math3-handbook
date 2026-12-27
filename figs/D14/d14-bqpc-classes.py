"""D14, Chapter 8, fig:bqpc-classes. BQP among the classes of the book.

The program checks that the lines give the chains of the text and that no line follows from the others.
"""

from mhb.figlib import figure, tint

LINES = [("P", "BPP"), ("P", "NP"), ("BPP", "BQP"), ("BQP", "PP"), ("NP", "PP"), ("NP", "PH"), ("BPP", "PH"),
         ("PP", "PPP"), ("PH", "PPP"), ("PPP", "PSPACE")]


def above(a, lines):
    out = {b for x, b in lines if x == a}
    return out | {c for b in out for c in above(b, lines)}


assert above("BQP", LINES) == {"PP", "PPP", "PSPACE"}
assert {a for a, _ in LINES if "BQP" in above(a, LINES)} == {"P", "BPP"}
assert all(b not in above(a, [z for z in LINES if z != (a, b)]) for a, b in LINES)

ALT = ("Eight classes as boxes, with lines from a class up to a larger class. P is at the bottom. On the left above P are BPP, BQP in a shaded box, and PP. On the right are NP and PH. "
       "Lines go from P to BPP and NP, from BPP to BQP and from BQP to PP; the last two are coloured. Two further lines cross in the middle, from BPP to PH and from NP to PP. A line goes from NP to PH. "
       "PP and PH have lines to P with an oracle in PP, which is above them, and this class has a line to PSPACE at the top.")

AT = {"P": (0, 0), "BPP": (-1.9, 1.05), "NP": (1.9, 1.05), "BQP": (-1.9, 2.15), "PP": (-1.9, 3.25), "PH": (1.9, 3.25),
      "PPP": (0, 4.3), "PSPACE": (0, 5.3)}
TEX = {"PPP": r"\mathrm{P}^{\mathrm{PP}}"}
HALF = {"PSPACE": 0.85, "PPP": 0.6}


@figure("d14-bqpc-classes", size=(4.0, 2.75), alt=ALT)
def draw(c):
    for a, b in LINES:
        c.segment(AT[a], AT[b], width=0.9, color="accent" if "BQP" in (a, b) else "ink")
    for k, (x, y) in AT.items():
        w = HALF.get(k, 0.55)
        c.rounded_rect(x - w, y - 0.29, x + w, y + 0.29, 0.12, width=0.8, color="accent" if k == "BQP" else "muted",
                       fill=tint("accent", 0.7) if k == "BQP" else "white")
        c.label((x, y), TEX.get(k, rf"\mathrm{{{k}}}"), pos="center", size="small")
    c.view(-4.0, 4.0, -0.4, 5.7)
