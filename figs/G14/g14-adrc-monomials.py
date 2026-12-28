"""G14, Chapter 10, fig:adrc-monomials. The forms z^m dz that are not exact, in the characteristics 0, 3 and 5."""

from mhb.figlib import FULL, figure

M = range(-7, 9)
CHARS = (0, 3, 5)


def exact(m, p):
    """z^m dz = d(c z^(m+1)) has the solution c = 1/(m+1), if m + 1 is not 0 in the field."""
    return (m + 1) % p != 0 if p else m != -1


BAD = {p: [m for m in M if not exact(m, p)] for p in CHARS}
assert BAD == {0: [-1], 3: [-7, -4, -1, 2, 5, 8], 5: [-6, -1, 4]}

ALT = ("Three rows of circles for m from -7 to 8. In characteristic 0 only m = -1 is filled. In characteristic 3 the "
       "filled circles are at -7, -4, -1, 2, 5 and 8. In characteristic 5 they are at -6, -1 and 4. A grey field behind "
       "the circles with m at least 0 marks the forms on the line A^1.")


@figure("g14-adrc-monomials", size=(FULL, 1.7), alt=ALT)
def monomials(c):
    c.region([(-0.45, -2.5), (8.45, -2.5), (8.45, 0.5), (-0.45, 0.5)], color="muted", k=0.9)
    for r, p in enumerate(CHARS):
        c.text((-8.0, -r), f"characteristic {p}", pos="left", size="footnotesize")
        for m in M:
            c.point((m, -r), color="series1" if m in BAD[p] else "muted", r=3.4, hollow=m not in BAD[p])
    c.label((-8.0, 1.0), "m", pos="left", size="footnotesize")
    for m in M:
        c.label((m, 1.0), str(m), pos="center", size="footnotesize")
    c.label((4, -2.6), r"\text{forms on } \mathbb{A}^1", pos="below", size="footnotesize")
    c.label((-4, -2.6), r"\text{only on } \mathbb{G}_m", pos="below", size="footnotesize")
