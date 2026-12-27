"""P5, Chapter 12, fig:mbch-broadcast. A broadcast channel, and a physically degraded one."""

from mhb.figlib import FULL, figure

ALT = ("Two block diagrams. Left: an arrow with X goes from the box of the sender to a box with the channel W, and "
       "two arrows with Y and Z go from this box to the boxes of receiver 1 and receiver 2. Right: an arrow "
       "with X goes from the sender to a box W1. Its output Y goes to receiver 1 and also down to a box V. The output Z of V goes to "
       "receiver 2.")


def box(c, x0, x1, y, words, math=False):
    c.rounded_rect(x0, y - 0.4, x1, y + 0.4, 0.12, color="ink", width=0.9, fill="white")
    if math:
        c.label(((x0 + x1) / 2, y), words, pos="center", size="footnotesize")
    else:
        c.text(((x0 + x1) / 2, y), words, size="footnotesize")


@figure("p5-mbch-broadcast", size=(FULL, 1.7), panels=2, alt=ALT)
def broadcast(a, b):
    box(a, 0, 1.7, 0, "sender")
    a.arrow((1.7, 0), (2.7, 0), width=1.0)
    a.label((2.15, 0), "X", pos="above", size="footnotesize")
    a.rounded_rect(2.7, -1.35, 3.6, 1.35, 0.12, color="ink", width=0.9, fill="white")
    a.label((3.15, 0), "W", pos="center", size="footnotesize")
    for y, letter, words in ((0.9, "Y", "receiver 1"), (-0.9, "Z", "receiver 2")):
        a.arrow((3.6, y), (4.7, y), width=1.0)
        a.label((4.1, y), letter, pos="above", size="footnotesize")
        box(a, 4.7, 6.9, y, words)
    box(b, 0, 1.7, 0.9, "sender")
    b.arrow((1.7, 0.9), (2.6, 0.9), width=1.0)
    b.label((2.1, 0.9), "X", pos="above", size="footnotesize")
    box(b, 2.6, 3.4, 0.9, "W_1", True)
    b.arrow((3.4, 0.9), (4.7, 0.9), width=1.0)
    b.label((4.25, 0.9), "Y", pos="above", size="footnotesize")
    box(b, 4.7, 6.9, 0.9, "receiver 1")
    b.arrow((3.85, 0.9), (3.85, -0.5), width=1.0)
    b.point((3.85, 0.9), r=1.4)
    box(b, 3.45, 4.25, -0.9, "V", True)
    b.arrow((4.25, -0.9), (5.2, -0.9), width=1.0)
    b.label((4.7, -0.9), "Z", pos="above", size="footnotesize")
    box(b, 5.2, 7.4, -0.9, "receiver 2")
