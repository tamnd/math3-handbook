"""S8, Chapter 1, fig:nxt-opening, fig:nxt-core and fig:nxt-groups: Kim's necklace with the core purple, purple,
white. The opening shows 11 beads and an empty place; the second figure cuts 12 beads into 4 cores; the third numbers
20 beads in cores of 3 and rings bead 20.

Method: the kinds of the beads come from the core by the rule of the place in the core (prop:nxt-far): bead m is
bead r of the core, r the remainder of m by 3, with 0 for the last. The code checks that bead 20 is purple, that bead
40 is purple, and that 40 beads have 13 white ones.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s8kit_nxt import bead_places, beads, check

CORE = "PPW"


def kind(m: int) -> str:
    r = m % len(CORE)
    return CORE[r - 1] if r else CORE[-1]


check("bead 20", kind(20), "P")
check("bead 40", kind(40), "P")
check("white beads in 40", sum(kind(m) == "W" for m in range(1, 41)), 13)


ALT_NXT_OPENING = ("A string of 11 beads in a row, in the order purple, purple, white, again and again, ending with "
                   "two purple beads. After them is a dashed ring with a question mark, and the string goes on as a "
                   "dashed line.")


@figure("s8-nxt-opening", size=(FULL, 0.75), alt=ALT_NXT_OPENING)
def opening(c):
    kid(c)
    # the string stops at the ring of the empty place, so it does not run through the "?"
    q = bead_places(12)[-1][0]
    c.segment((-0.45, 0), (q - 0.24, 0), color="muted", width=0.6)
    c.segment((q + 0.24, 0), (q + 0.45, 0), color="muted", width=0.6)
    beads(c, "".join(kind(m) for m in range(1, 12)) + "?", string=False)
    c.segment((q + 0.45, 0), (q + 1.4, 0), color="muted", width=0.6, dash="dashed")


ALT_NXT_CORE = ("12 beads on a string, in the order purple, purple, white, four times. Under each group of 3 beads "
                "is a brace labelled core.")


@figure("s8-nxt-core", size=(FULL, 1.0), alt=ALT_NXT_CORE)
def core(c):
    kid(c)
    step = 0.62
    pts = beads(c, CORE * 4, step=step, gaps=(3, 6, 9))
    for k in range(4):
        a, b = pts[3 * k][0] - 0.28, pts[3 * k + 2][0] + 0.28
        c.brace((b, -0.4), (a, -0.4), "core", math=False, size="normalsize")


ALT_NXT_GROUPS = ("20 beads on a string, numbered 1 to 20 underneath. They sit in boxes of 3, each purple, purple, "
                  "white; the last box holds only beads 19 and 20, both purple. Bead 20 is ringed.")


@figure("s8-nxt-groups", size=(FULL, 1.25), alt=ALT_NXT_GROUPS)
def groups(c):
    kid(c)
    step = 0.62
    kinds = "".join(kind(m) for m in range(1, 21))
    gaps = tuple(range(3, 20, 3))
    places = bead_places(20, step=step, gaps=gaps)
    for k in range(0, 20, 3):
        a = places[k][0] - 0.3
        b = places[min(k + 2, 19)][0] + 0.3
        c.rounded_rect(a, -0.38, b, 0.38, 0.12, color="muted", width=0.4, fill=tint("accent", 0.92))
    pts = beads(c, kinds, step=step, gaps=gaps, string=True)
    for m, p in enumerate(pts, start=1):
        c.label((p[0], -0.45), str(m), pos="below", size="normalsize", color="accent" if m == 20 else "ink")
    c.circle(pts[19], 0.36, color="accent", width=1.4)
