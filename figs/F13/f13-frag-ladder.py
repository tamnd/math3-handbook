"""F13, Chapter 8, fig:frag-ladder. Induction and collection take turns on the ladder of fragments.
"""

from mhb.figlib import FULL, figure, tint

LEVELS = 2  # the ladder is drawn from I Sigma_2 down to I Sigma_0


def names(kind, n):
    """The theories that are the same: four forms of induction, or two of collection."""
    if kind == "I":
        return [rf"\mathsf{{{k}}}\{c}_{n}" for k in "IL" for c in ("Sigma", "Pi")]
    return [rf"\mathsf{{B}}\Sigma_{n}", rf"\mathsf{{B}}\Pi_{n - 1}"]


STEPS = [("I", LEVELS)] + [s for n in range(LEVELS, 0, -1) for s in (("B", n), ("I", n - 1))]
assert STEPS == [("I", 2), ("B", 2), ("I", 1), ("B", 1), ("I", 0)]

HI = 2.75
ALT = ("Two columns of boxes. The left column has the title induction, least number, and three boxes, each with "
       "four theories, for the numbers two, one and zero from the top down. The right column has the title "
       "collection and two boxes, each with two theories, at heights between the left ones. Arrows go from the "
       "top box on the left to the upper box on the right, back to the middle box on the left, to the lower box "
       "on the right, and to the last box on the left. Dots above the top box show that the ladder goes on.")


@figure("f13-frag-ladder", size=(FULL, HI), alt=ALT)
def ladder(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    left, right = 3.6, W - 2.9
    wide = {"I": 2.55, "B": 1.4}
    c.text((left, H - 0.22), "induction, least number", size="footnotesize", color="muted")
    c.text((right, H - 0.22), "collection", size="footnotesize", color="muted")
    c.label((left, H - 0.72), r"\vdots", pos="center", size="small", color="muted")
    ys = [H - 1.45 - 1.15 * i for i in range(len(STEPS))]
    for (kind, n), y in zip(STEPS, ys):
        x, w = (left if kind == "I" else right), wide[kind]
        c.rounded_rect(x - w, y - 0.32, x + w, y + 0.32, 0.1, width=0.7, color="ink",
                       fill="white" if kind == "I" else tint("accent", 0.85))
        c.label((x, y), r" = ".join(names(kind, n)), pos="center", size="small")
    for (kind, _), y, z in zip(STEPS, ys, ys[1:]):
        if kind == "I":
            c.arrow((left + wide["I"] + 0.08, y - 0.1), (right - wide["B"] - 0.08, z + 0.15), width=0.9, color="accent")
        else:
            c.arrow((right - wide["B"] - 0.08, y - 0.15), (left + wide["I"] + 0.08, z + 0.1), width=0.9, color="accent")
