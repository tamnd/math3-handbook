"""P5, Chapter 8, fig:cnvs-block. The way of a message through the encoder, the channel and the decoder.

The boxes stand on one line with arrows between them. The letters above the arrows are those of the chapter: the
message m, the codeword x^n, the output word y^n and the guess.
"""

from mhb.figlib import FULL, figure, tint

BOXES = [(1.0, 2.6, "encoder"), (3.8, 5.4, "channel"), (6.6, 8.2, "decoder")]
ARROWS = [(0.0, 1.0, "m"), (2.6, 3.8, "x^n(m)"), (5.4, 6.6, "y^n"), (8.2, 9.2, "\\hat m")]
for (_, end, _), (start, _, _) in zip(BOXES, BOXES[1:]):
    assert any(a == end and b == start for a, b, _ in ARROWS)

ALT = ("Three boxes in a row, joined by arrows from left to right. The message m enters the encoder. The word x to the "
       "n goes from the encoder to the channel, and the word y to the n goes from the channel to the decoder. The "
       "guess m hat leaves the decoder.")


@figure("p5-cnvs-block", size=(FULL, 0.9), alt=ALT)
def block(c):
    for x0, x1, name in BOXES:
        middle = name == "channel"
        c.rounded_rect(x0, -0.42, x1, 0.42, 0.1, color="accent" if middle else "ink",
                       fill=tint("accent", 0.85) if middle else "white", width=0.9)
        c.text(((x0 + x1) / 2, 0), name, size="footnotesize")
    for x0, x1, name in ARROWS:
        c.arrow((x0, 0), (x1 - 0.04, 0), width=0.9)
        c.label(((x0 + x1) / 2 - 0.04, 0), name, pos="above", size="footnotesize", gap=4)
