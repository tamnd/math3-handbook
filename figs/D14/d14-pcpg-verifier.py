"""D14, Chapter 11, fig:pcpg-verifier. One run of a verifier that asks three questions."""

from mhb.figlib import FULL, figure, tint

PROOF = "1011010010010100101101"
ASKED = [4, 11, 19]
BITS = [int(PROOF[p - 1]) for p in ASKED]
assert len(PROOF) == 22 and BITS == [1, 0, 1]

ALT = ("At the top is a row of 22 cells with bits, with the label proof. Dots at its right end say that it goes on. Three cells, number 4, 11 and 19, have a heavy coloured frame, and they contain the bits 1, 0 and 1. "
       "Below is a box with the word verifier. Three double arrows join it to the three cells: a place goes up and a bit comes down. "
       "From the left two arrows enter the box, one from the input x and one from the coins rho. An arrow leaves the box on the right to the words accept or reject.")

W = 0.62


@figure("d14-pcpg-verifier", size=(FULL, 1.75), alt=ALT)
def draw(c):
    y = 3.1
    for k, b in enumerate(PROOF, start=1):
        x = W * (k - 1)
        c.polygon([(x, y), (x + W, y), (x + W, y + W), (x, y + W)], width=0.5, color="muted")
    for k in ASKED:
        x = W * (k - 1)
        c.polygon([(x, y), (x + W, y), (x + W, y + W), (x, y + W)], width=1.8, color="accent", fill=tint("accent", 0.85))
    for k, b in enumerate(PROOF, start=1):
        c.label((W * (k - 0.5), y + W / 2), rf"\mathtt{{{b}}}", pos="center", size="footnotesize")
    c.label((W * len(PROOF) + 0.32, y + W / 2), r"\cdots", pos="center", size="small")
    c.text((W * len(PROOF) / 2, y + W + 0.3), "proof", size="small")
    x0, x1 = 4.7, 9.0
    c.rounded_rect(x0, 0, x1, 1.5, 0.15, width=1.0, fill=tint("accent", 0.92))
    c.text(((x0 + x1) / 2, 0.75), "verifier", size="small")
    for k, x in zip(ASKED, (5.5, 6.85, 8.2)):
        c.arrow((x, 1.56), (W * (k - 0.5), y - 0.08), color="accent", width=1.1, both=True)
    c.arrow((2.6, 1.1), (x0 - 0.06, 1.1), width=0.9)
    c.label((2.5, 1.1), r"\text{input } x", pos="left", size="small")
    c.arrow((2.6, 0.4), (x0 - 0.06, 0.4), width=0.9)
    c.label((2.5, 0.4), r"\text{coins } \rho", pos="left", size="small")
    c.arrow((x1 + 0.06, 0.75), (10.6, 0.75), width=0.9)
    c.text((10.7, 0.75), "accept or reject", pos="right", size="small")
    c.view(-0.1, 14.4, -0.1, 4.3)
