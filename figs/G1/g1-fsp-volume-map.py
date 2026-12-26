"""G1, Chapter 12, fig:fsp-volume-map. The map of the volume G1 and the volumes that use it.

Four boxes in a row are the parts of G1 with their chapters: Part I (Chapters 1 to 3), Part II (4 to 7), Part III
(8 and 9) and Part IV (10 to 12), joined by arrows in reading order. Three boxes below are the later volumes:
F6 and F9, which use Parts I and III; G4 and G5, which use Parts I and II and Chapter 12; and N6, N7 and N10,
which use Parts II and IV. The program checks that the chapters of the parts are 1 to 12 once each.
"""

from mhb.figlib import FULL, figure

PARTS = [("Part I", "spaces, maps", range(1, 4)), ("Part II", "properties", range(4, 8)),
         ("Part III", "nets, filters", range(8, 10)), ("Part IV", "metrics, maps", range(10, 13))]
assert sorted(ch for _, _, r in PARTS for ch in r) == list(range(1, 13))
W, HT, GAP = 2.2, 1.0, 0.6
XS = [k * (W + GAP) for k in range(4)]
BELOW = [("F6, F9", "categories, forcing", 1.1, [0, 2]), ("G4, G5", "manifolds, homotopy", 4.4, [0, 1, 3]),
         ("N6, N7, N10", "measure, analysis", 7.9, [1, 3])]
ALT = ("Four boxes in a row, Part I to Part IV of the volume, with their chapters and a few words on each, joined by "
       "arrows from left to right. Below them three boxes: F6 and F9, G4 and G5, and N6, N7 and N10. Arrows go down "
       "from the parts to the volumes that use them: from Part I to the first and second box, from Part II to the "
       "second and third, from Part III to the first, and from Part IV to the second and third.")


def chapters(r):
    r = list(r)
    return f"Ch. {r[0]} to {r[-1]}" if len(r) > 2 else f"Ch. {r[0]} and {r[-1]}"


@figure("g1-fsp-volume-map", size=(FULL * 0.95, 2.3), aspect="equal", alt=ALT)
def volume_map(c):
    for x, (name, what, r) in zip(XS, PARTS):
        c.rounded_rect(x, 2.2, x + W, 2.2 + HT, 0.15, color="accent", width=0.8)
        c.text((x + W / 2, 2.2 + 0.75), name, size="scriptsize", color="accent")
        c.text((x + W / 2, 2.2 + 0.47), what, size="tiny")
        c.text((x + W / 2, 2.2 + 0.2), chapters(r), size="tiny", color="muted")
    for a, b in zip(XS, XS[1:]):
        c.arrow((a + W + 0.05, 2.7), (b - 0.05, 2.7), color="ink", width=0.6)
    for name, what, cx, src in BELOW:
        c.rounded_rect(cx - 1.2, 0, cx + 1.2, 0.85, 0.15, color="ink", width=0.7)
        c.text((cx, 0.58), name, size="scriptsize")
        c.text((cx, 0.25), what, size="tiny", color="muted")
        for k in src:
            c.arrow((XS[k] + W / 2, 2.15), (cx + max(-0.9, min(0.9, 0.3 * (XS[k] + W / 2 - cx))), 0.9), color="muted", width=0.5)
    c.view(-0.2, XS[3] + W + 0.2, -0.15, 3.35)
