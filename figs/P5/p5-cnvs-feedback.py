"""P5, Chapter 8, fig:cnvs-feedback. A code with feedback for a channel.

The boxes are those of fig:cnvs-block. A line leaves the arrow of the output letter and goes back to the encoder.
"""

from mhb.figlib import FULL, figure, tint

BOXES = [(1.0, 2.6, "encoder"), (3.8, 5.4, "channel"), (6.6, 8.2, "decoder")]
ARROWS = [(0.0, 1.0, "m"), (2.6, 3.8, "x_i"), (5.4, 6.6, "y_i"), (8.2, 9.2, "\\hat m")]
LOOP = [(6.3, 0), (6.3, -1.0), (1.8, -1.0), (1.8, -0.46)]
assert ARROWS[2][0] < LOOP[0][0] < ARROWS[2][1]      # the loop starts at the output letter
assert BOXES[0][0] < LOOP[-1][0] < BOXES[0][1]       # and it ends at the encoder

ALT = ("Three boxes in a row, encoder, channel and decoder, joined by arrows for the input letter x i and the output "
       "letter y i. The message m enters the encoder, and the guess m hat leaves the decoder. From the arrow for y i "
       "a line runs back below the channel and ends with an arrow at the encoder. It has the label y to the i minus "
       "1, the word of the earlier outputs.")


@figure("p5-cnvs-feedback", size=(FULL, 1.3), alt=ALT)
def feedback(c):
    for x0, x1, name in BOXES:
        c.rounded_rect(x0, -0.42, x1, 0.42, 0.1, color="ink", width=0.9,
                       fill=tint("accent", 0.85) if name == "channel" else "white")
        c.text(((x0 + x1) / 2, 0), name, size="footnotesize")
    for x0, x1, name in ARROWS:
        c.arrow((x0, 0), (x1 - 0.04, 0), width=0.9)
        c.label(((x0 + x1) / 2 - 0.04, 0), name, pos="above", size="footnotesize", gap=4)
    c.polyline(LOOP, color="accent", width=1.1, arrow="->")
    c.point(LOOP[0], color="accent", r=1.7)
    c.label((4.6, -1.0), "y^{i-1}", pos="below", size="footnotesize", gap=4, color="accent")
