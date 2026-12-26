"""C9, Chapter 4, fig:hmsg-sponge. The sponge construction of FIPS 202, Algorithm 8.

The state of b = r + c bits is drawn as two lanes: the rate part of r bits on top and the capacity part of c bits
below. Absorbing: each block P_i of r bits is added (exclusive or) to the rate part, and then the permutation f acts
on the whole state. Squeezing: the rate part is read out as Z_0, then f acts, and the rate part is read out as Z_1.
The capacity part is never touched by the input and never read out.
"""

from mhb.figlib import figure, style, tint

ALT = ("Two horizontal lanes, the upper one marked r and the lower one marked c, both starting from zero. Three "
       "blocks P_0, P_1 and P_2 come from above and are added into the upper lane at circles with a plus sign; after "
       "each addition a tall box f covers both lanes. After the third box the upper lane gives the output Z_0, a "
       "fourth box f follows, and the upper lane gives Z_1. A dashed line separates the absorbing phase on the left "
       "from the squeezing phase on the right.")

TOP, BOT = 1.0, 0.0
FW = 0.56
XORS = [0.8, 2.3, 3.8]
FS = [1.5, 3.0, 4.5, 5.9]
TAPS = [5.2, 6.6]
R = 0.15
SPLIT = 4.95

assert all(XORS[i] < FS[i] for i in range(3)) and FS[2] < SPLIT < TAPS[0] < FS[3] < TAPS[1]


def xor(c, x, y):
    c.circle((x, y), R, color="ink", width=style.VECTOR)
    c.segment((x - R, y), (x + R, y), width=style.VECTOR)
    c.segment((x, y - R), (x, y + R), width=style.VECTOR)


@figure("c9-hmsg-sponge", size=(5.3, 2.3), aspect="equal", alt=ALT)
def sponge(c):
    c.label((0.0, TOP), "r", pos="left", size="footnotesize")
    c.label((0.0, BOT), "c", pos="left", size="footnotesize")
    c.label((0.12, TOP), "0", pos="above", size="footnotesize", color="muted")
    c.label((0.12, BOT), "0", pos="above", size="footnotesize", color="muted")
    # the rate lane, broken at the circles and the boxes
    marks = [0.0]
    for i in range(3):
        marks += [XORS[i] - R, XORS[i] + R, FS[i] - FW / 2, FS[i] + FW / 2]
    marks += [FS[3] - FW / 2, FS[3] + FW / 2, TAPS[1] + 0.5]
    for a, b in zip(marks[::2], marks[1::2]):
        c.arrow((a, TOP), (b, TOP))
    # the capacity lane
    xs = [0.0] + [v for f in FS for v in (f - FW / 2, f + FW / 2)] + [TAPS[1] + 0.5]
    for a, b in zip(xs[::2], xs[1::2]):
        c.arrow((a, BOT), (b, BOT))
    for x in XORS:
        xor(c, x, TOP)
    for i, x in enumerate(XORS):
        c.arrow((x, 1.85), (x, TOP + R))
        c.label((x, 1.85), f"P_{i}", pos="above", size="footnotesize")
    for x in FS:
        c.rounded_rect(x - FW / 2, -0.3, x + FW / 2, 1.3, 0.08, color="ink")
        c.label((x, 0.5), "f", pos="center")
    for i, x in enumerate(TAPS):
        c.arrow((x, TOP), (x, 1.85), color="accent")
        c.label((x, 1.85), f"Z_{i}", pos="above", size="footnotesize", color="accent")
    c.segment((SPLIT, -0.75), (SPLIT, 2.15), color="muted", dash="dashed", width=style.CONSTR)
    c.text(((XORS[0] + FS[2]) / 2, -0.62), "absorbing", size="footnotesize", color="muted")
    c.text(((SPLIT + TAPS[1] + 0.5) / 2, -0.62), "squeezing", size="footnotesize", color="muted")
