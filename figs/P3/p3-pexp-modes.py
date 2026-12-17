"""P3, Chapter 2, fig:pexp-modes. The four modes of convergence, the arrows between them and the counterexamples.

Solid arrows are the implications of thm:pexp-modes: almost surely and in L^p each give in probability, which gives
in law. Next to each solid arrow is what is needed to go back and the counterexample that shows it is needed. The
dashed arrows between almost surely and L^p fail both ways, with the spikes n 1{U < 1/n} and the typewriter. The
program checks that each solid arrow has a note and that the boxes do not overlap.
"""

from mhb.figlib import FULL, figure, tint

W, H = 2.7, 0.62
BOX = {"as": (1.6, 3.0, "almost surely"), "lp": (8.6, 3.0, r"in $L^p$"), "pr": (5.1, 1.55, "in probability"),
       "law": (5.1, 0.0, "in law")}
SOLID = [("as", "pr", "back along a subsequence", "typewriter", "left"),
         ("lp", "pr", "back if uniformly integrable", "spikes", "right"),
         ("pr", "law", "back if the limit is a constant", "flip", "right")]
names = list(BOX)
for i, p in enumerate(names):
    for q in names[i + 1:]:
        (x1, y1, _), (x2, y2, _) = BOX[p], BOX[q]
        assert abs(x1 - x2) > W or abs(y1 - y2) > H
assert all(len(s) == 5 and s[2] and s[3] for s in SOLID)

ALT = ("Four boxes: almost surely at the top left, in L^p at the top right, in probability in the middle and in law "
       "at the bottom. Solid arrows go from almost surely and from L^p down to in probability, and from in "
       "probability down to in law. Notes say how to go back: along a subsequence (the typewriter shows why), if "
       "uniformly integrable (the spikes show why), and if the limit is a constant (the flip shows why). Two dashed "
       "arrows between the top boxes fail both ways: the spikes and the typewriter.")


def edge(p, q):
    """The ends of an arrow from box p to box q, on the box edges."""
    (x1, y1, _), (x2, y2, _) = BOX[p], BOX[q]
    dx, dy = x2 - x1, y2 - y1
    t1 = min(W / 2 / abs(dx) if dx else 9, H / 2 / abs(dy) if dy else 9) + 0.04
    return (x1 + t1 * dx, y1 + t1 * dy), (x2 - t1 * dx, y2 - t1 * dy)


@figure("p3-pexp-modes", size=(FULL, 2.6), aspect="auto", alt=ALT)
def modes(c):
    for key, (x, y, name) in BOX.items():
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.1, color="accent", width=0.6,
                       fill=tint("accent", 0.88))
        c.text((x, y), name, size="small")
    for p, q, note, ex, side in SOLID:
        s, e = edge(p, q)
        c.arrow(s, e, width=0.8)
        mx, my = (s[0] + e[0]) / 2, (s[1] + e[1]) / 2
        if side == "left":
            c.text((mx - 0.2, my), f"{note} ({ex})", pos="left", size="footnotesize", color="muted")
        else:
            c.text((mx + 0.2, my), f"{note} ({ex})", pos="right", size="footnotesize", color="muted")
    xa, xb = BOX["as"][0] + W / 2 + 0.1, BOX["lp"][0] - W / 2 - 0.1
    c.arrow((xa, 3.12), (xb, 3.12), dash="dashed", color="muted", width=0.6)
    c.arrow((xb, 2.88), (xa, 2.88), dash="dashed", color="muted", width=0.6)
    c.text(((xa + xb) / 2, 3.15), "fails: spikes", pos="above", size="footnotesize", color="muted")
    c.text(((xa + xb) / 2, 2.85), "fails: typewriter", pos="below", size="footnotesize", color="muted")
