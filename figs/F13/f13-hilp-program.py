"""F13, Chapter 1, fig:hilp-program. Hilbert's program as a map: ideal mathematics above, real statements below, a proof
that goes up and comes back down, and a finitary consistency proof that would make the detour safe. The program checks
that each piece of text lies in its box.
"""

from mhb.figlib import figure, tint
from mhb.figlib.tikz import text_size

WI, HI = 5.05, 2.15
ALT = ("Two wide boxes, one above the other. The upper box is ideal mathematics: infinite sets and all of analysis. The "
       "lower box on the left is real statements, with finite objects that one can check. A path starts in the lower "
       "box, goes up into the upper box, runs to the right through it, and comes down to a real statement in the "
       "lower box. A second box at the lower right is a finitary proof of consistency. An arrow leads from it up to "
       "the ideal mathematics, and it says that the system above is consistent.")


@figure("f13-hilp-program", size=(WI, HI), alt=ALT)
def program(c):
    W, H = (WI - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)

    def box(x0, y0, x1, y1, color, k):
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=color, width=0.6, fill=tint(color, k) if k < 1 else "white")

    def words(x, y, s, x0, x1, **kw):
        w = text_size(s, kw.get("size", "small"))[0]
        assert x0 < x - w / 2 and x + w / 2 < x1, s
        c.text((x, y), s, pos="center", **kw)

    up, low = 3.0, 1.75
    box(0.03, up, W - 0.03, H - 0.03, "accent", 0.88)
    box(0.03, 0.03, 7.9, low, "ink", 1)
    box(8.6, 0.03, W - 0.03, low, "muted", 1)
    words(2.3, H - 0.4, "ideal mathematics", 0, 5, size="small", color="accent")
    words(5.0, up + 0.72, "infinite sets, all of analysis", 1.6, 8.4, size="footnotesize")
    words(3.95, 0.72, "real statements", 0, 7.9, size="small")
    words(3.95, 0.32, "finite objects that one can check", 0, 7.9, size="footnotesize", color="muted")
    c.polyline([(1.3, 1.2), (1.3, up + 0.35), (6.6, up + 0.35), (6.6, 1.3)], width=1.0, arrow="->")
    c.point((1.3, 1.2))
    c.text((1.4, 2.35), "a proof goes up", pos="right", size="footnotesize")
    c.text((6.5, 2.35), "and comes down", pos="left", size="footnotesize")
    cx = (8.6 + W) / 2
    words(cx, 1.2, "finitary proof of", 8.6, W, size="small")
    words(cx, 0.75, "consistency", 8.6, W, size="small")
    c.arrow((cx, low + 0.05), (cx, up - 0.05), color="accent", width=1.0)
    c.text((cx - 0.1, 2.35), "makes it safe", pos="left", size="footnotesize", color="accent")
