"""P5, Chapter 9, fig:ccth-separation. The source code and the channel code around a channel.

Five boxes stand on one line, joined by arrows with the letters of the chapter. The program checks that each arrow ends
where the next box begins.
"""

from mhb.figlib import FULL, figure, tint

NAMES = [("source", "encoder"), ("channel", "encoder"), ("channel", ""), ("channel", "decoder"), ("source", "decoder")]
LETTERS = ["V^n", "m", "X^n", "Y^n", "\\hat m", "\\hat V^n"]
BOX, GAP, HIGH = 1.55, 0.72, 0.5
STARTS = [GAP + k * (BOX + GAP) for k in range(5)]
ARROWS = [(k * (BOX + GAP), k * (BOX + GAP) + GAP) for k in range(6)]
assert all(abs(end - x) < 1e-12 for (_, end), x in zip(ARROWS, STARTS))
assert all(abs(x + BOX - start) < 1e-12 for x, (start, _) in zip(STARTS, ARROWS[1:]))

ALT = ("Five boxes in a row, joined by arrows from left to right: source encoder, channel encoder, channel, channel "
       "decoder and source decoder. The source word V to the n enters. The number m goes from the first to the second "
       "box, X to the n enters the channel, Y to the n leaves it, m hat goes from the fourth to the fifth box, and V hat "
       "to the n comes out. A brace below the first two boxes says joint encoder, and a brace below the last two says "
       "joint decoder.")


@figure("p5-ccth-separation", size=(FULL, 1.5), alt=ALT)
def separation(c):
    for x, (one, two) in zip(STARTS, NAMES):
        middle = not two
        c.rounded_rect(x, -HIGH, x + BOX, HIGH, 0.1, color="accent" if middle else "ink",
                       fill=tint("accent", 0.85) if middle else "white", width=0.9)
        if middle:
            c.text((x + BOX / 2, 0), one, size="footnotesize")
        else:
            c.text((x + BOX / 2, 0.2), one, size="footnotesize")
            c.text((x + BOX / 2, -0.2), two, size="footnotesize")
    for (x0, x1), name in zip(ARROWS, LETTERS):
        c.arrow((x0, 0), (x1 - 0.03, 0), width=0.9)
        c.label(((x0 + x1) / 2 - 0.03, 0), name, pos="above", size="footnotesize", gap=4)
    c.brace((STARTS[1] + BOX, -HIGH - 0.12), (STARTS[0], -HIGH - 0.12), "joint encoder", math=False, size="footnotesize")
    c.brace((STARTS[4] + BOX, -HIGH - 0.12), (STARTS[3], -HIGH - 0.12), "joint decoder", math=False, size="footnotesize")
