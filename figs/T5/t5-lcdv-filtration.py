"""T5, Chapter 4, fig:lcdv-filtration. The chain of the unit groups with its quotients and the indices for q = 5.

The program counts the units of Z/5^5 that are 1 modulo 5^n and checks the indices.
"""

from mhb.figlib import FULL, figure, tint

UNITS = [u for u in range(5 ** 5) if u % 5]
INDEX = [len(UNITS) // len([u for u in UNITS if u % 5 ** n == 1 % 5 ** n]) for n in range(5)]
assert INDEX == [1, 4, 20, 100, 500]

ALT = ("A chain of five boxes of decreasing height for the unit groups of level 0 to 4, joined by the sign for a larger "
       "group. The first gap has the quotient k with the multiplication, and the three others the additive group k. "
       f"Under the boxes are the indices {', '.join(map(str, INDEX))}.")


@figure("t5-lcdv-filtration", size=(FULL, 1.75), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.55, 11.6, -1.75, 1.75)
    for n in range(5):
        x, h = 2.4 * n, 0.95 - 0.13 * n
        c.rounded_rect(x - 0.72, -h, x + 0.72, h, 0.12, color="accent", width=0.9, fill=tint("accent", 0.65 + 0.07 * n))
        c.label((x, 0), "U_K" + (rf"^{{({n})}}" if n else ""), pos="center", size="small")
        c.label((x, -1.45), str(INDEX[n]), pos="center", size="footnotesize")
        c.label((x + 1.2, 0), r"\supset", pos="center", size="small")
        if n < 4:
            c.brace((x + 0.1, 1.1), (x + 2.3, 1.1), label=r"k^\times" if n == 0 else "k", size="footnotesize")
    c.label((11.25, 0), r"\cdots", pos="center", size="small")
    c.text((-0.75, -1.45), "index", pos="left", size="scriptsize", color="muted")
