"""D14, Chapter 10, fig:ipsp-classes. The classes MA and AM among the classes of the book.

The program checks that the lines give the inclusions of the text and that no line follows from the others.
"""

from mhb.figlib import figure, tint

LINES = [("NP", "MA"), ("BPP", "MA"), ("MA", "AM"), ("MA", "S2"), ("AM", "P2"), ("S2", "IP"), ("P2", "IP")]


def above(a, lines):
    out = {b for x, b in lines if x == a}
    return out | {c for b in out for c in above(b, lines)}


assert above("AM", LINES) == {"P2", "IP"} and above("MA", LINES) == {"AM", "S2", "P2", "IP"}
assert all(b not in above(a, [z for z in LINES if z != (a, b)]) for a, b in LINES)

ALT = ("Classes as boxes, with lines from a class up to a larger class. NP and BPP are at the bottom, and both have a line to MA. "
       "From MA one line goes up on the right to AM and one on the left to Sigma 2 p. A line goes from AM to Pi 2 p. "
       "Sigma 2 p and Pi 2 p both have a line to the box at the top, which says IP = PSPACE. The boxes MA, AM and IP = PSPACE are shaded.")

AT = {"NP": (-1.7, 0), "BPP": (1.7, 0), "MA": (0, 1.05), "AM": (1.7, 2.1), "S2": (-1.7, 3.15), "P2": (1.7, 3.15), "IP": (0, 4.2)}
TEX = {"S2": r"\Sigma_2^p", "P2": r"\Pi_2^p", "IP": r"\mathrm{IP} = \mathrm{PSPACE}"}
OURS = {"MA", "AM", "IP"}


@figure("d14-ipsp-classes", size=(4.0, 2.3), alt=ALT)
def draw(c):
    for a, b in LINES:
        c.segment(AT[a], AT[b], width=0.9)
    for k, (x, y) in AT.items():
        w = 1.45 if k == "IP" else 0.6
        c.rounded_rect(x - w, y - 0.31, x + w, y + 0.31, 0.12, width=0.8, color="accent" if k in OURS else "muted",
                       fill=tint("accent", 0.75) if k in OURS else "white")
        c.label((x, y), TEX.get(k, rf"\mathrm{{{k}}}"), pos="center", size="small")
    c.view(-4.0, 4.0, -0.4, 4.6)
