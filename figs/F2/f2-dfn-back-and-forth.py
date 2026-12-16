"""F2, Chapter 9, fig:dfn-back-and-forth. One forth step and one back step of the proof of Cantor's theorem, with two
pairs matched before.

Forth: a new point a of A between the first and the second matched point gets a partner b between their partners.
Back: a new point b' of B above all matched points gets a partner a' above all matched points of A. The program checks
that both extended maps keep the order.
"""

from mhb.figlib import FULL, figure

OLD = [(1.0, 1.4), (3.0, 2.8)]
FORTH = (2.1, 2.2)
BACK = (4.2, 4.1)


def keeps_order(pairs):
    return all((a < a2) == (b < b2) for a, b in pairs for a2, b2 in pairs)


assert keeps_order(OLD + [FORTH]) and keeps_order(OLD + [BACK])
assert OLD[0][0] < FORTH[0] < OLD[1][0] and all(BACK[1] > b for _, b in OLD)

ALT = ("Two panels, forth on the left and back on the right. Each has a line A on top and a line B below, with two "
       "pairs of points joined by grey segments. In the forth panel a new accent point a on A lies between the two "
       "matched points, and a dashed segment joins it to a point b on B between their partners. In the back panel a "
       "new accent point b prime on B lies to the right of all matched points, and a dashed segment joins it to a "
       "point a prime on A to the right of all matched points of A.")

H_IN = 1.45


@figure("f2-dfn-back-and-forth", size=(FULL, H_IN), alt=ALT)
def back_and_forth(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    ya, yb = H - 0.85, 0.5
    for k, (title, new, chosen) in enumerate([("forth", FORTH, "A"), ("back", BACK, "B")]):
        ox = 0.6 + k * 6.7
        c.text((ox + 2.6, H - 0.2), title, size="footnotesize", color="accent")
        c.segment((ox, ya), (ox + 5.2, ya), color="light", width=0.4)
        c.segment((ox, yb), (ox + 5.2, yb), color="light", width=0.4)
        c.label((ox - 0.1, ya), r"A", pos="left", size="small")
        c.label((ox - 0.1, yb), r"B", pos="left", size="small")
        for a, b in OLD:
            c.segment((ox + a, ya), (ox + b, yb), color="muted", width=0.5)
            c.point((ox + a, ya))
            c.point((ox + b, yb))
        a, b = new
        c.segment((ox + a, ya), (ox + b, yb), color="accent", width=0.6, dash="dashed")
        la, lb = (r"a", r"b") if chosen == "A" else (r"a'", r"b'")
        c.point((ox + a, ya), label=la, pos="above", color="accent" if chosen == "A" else "ink")
        c.point((ox + b, yb), label=lb, pos="below", color="accent" if chosen == "B" else "ink")
