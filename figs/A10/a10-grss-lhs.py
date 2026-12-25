"""A10, Chapter 10, fig:grss-lhs. The second page for a normal subgroup, with the groups on its two edges."""

from mhb.figlib import FULL, figure


def name(p, q):
    if q == 0:
        return r"A^G" if p == 0 else f"H^{p}(Q, A^N)"
    return f"H^{q}(N, A)^Q" if p == 0 else f"H^{p}(Q, H^{q}(N, A))"


assert name(0, 0) == "A^G" and name(0, 2) == "H^2(N, A)^Q" and name(2, 0) == "H^2(Q, A^N)"

ALT = ("A grid of places with p from 0 to 3 and q from 0 to 2. The column p equal to 0 and the row q equal to 0 are shaded. "
       "The place (0, 0) has the group of the invariants of G on A. The lower edge has the groups H p of Q with values in "
       "the invariants of N on A. The left edge has the invariants of Q on H q of N with values in A. The other places "
       "have the groups H p of Q with values in H q of N with values in A.")
S = 3.0


@figure("a10-grss-lhs", size=(FULL, 2.1), alt=ALT)
def lhs(c):
    x1, y1 = 3 * S + 1.4, 2 * 1.3 + 0.45
    c.region([(-1.2, -0.4), (x1, -0.4), (x1, 0.45), (1.2, 0.45), (1.2, y1), (-1.2, y1)], k=0.85)
    for p in range(4):
        for q in range(3):
            c.label((S * p, 1.3 * q), name(p, q), pos="center", size="footnotesize",
                    color="ink" if p * q == 0 else "muted")
        c.label((S * p, -0.8), str(p), pos="center", size="footnotesize")
    for q in range(3):
        c.label((-1.6, 1.3 * q), str(q), pos="center", size="footnotesize")
    c.label((x1 + 0.1, -0.8), "p", pos="center")
    c.label((-1.6, 2 * 1.3 + 0.65), "q", pos="center")
