"""F9, Chapter 1, fig:absm-collapse. A countable X below H(omega_3) and its collapse M.

The ordinals of X are intervals and points on the upper line. The collapse closes the gaps: the image of a point is the
length of the part of X below it, where a single point counts as a short piece.
"""

from mhb.figlib import FULL, figure

DELTA, W1, W2, W3 = 1.5, 4.0, 7.4, 10.4
DOT = 0.16
# The pieces of X as (start, length). A length of DOT stands for one dot. X has no piece between delta and omega_1.
PIECES = [(0.0, DELTA), (W1, DELTA), (6.1, DOT), (6.6, DOT), (W2, DELTA), (9.4, DOT)]
assert not any(DELTA <= s < W1 for s, _ in PIECES)
assert all(s + n <= t for (s, n), (t, _) in zip(PIECES, PIECES[1:]))


def image(x):
    return sum(n for s, n in PIECES if s < x)


assert image(W1) == DELTA and all(image(s) <= s for s, _ in PIECES) and image(W1) < image(W2)
END = sum(n for _, n in PIECES) + 0.3
UPY, LOWY = 1.6, 0.0

ALT = ("Two horizontal lines. The upper one shows the ordinals of H(omega_3), with marks at 0, delta_X, omega_1, "
       "omega_2 and omega_3. The ordinals of X are thick: all from 0 to delta_X, none from there to omega_1, then a "
       "thick part that starts at omega_1, two dots, a thick part that starts at omega_2, and a dot. The lower line "
       "shows the ordinals of M without gaps. Dashed arrows take omega_1 down to delta_X, and omega_2 down to its "
       "image.")


@figure("f9-absm-collapse", size=(FULL * 0.95, 1.9), alt=ALT)
def collapse(c):
    c.segment((0, UPY), (W3, UPY), color="muted", width=0.5)
    c.segment((0, LOWY), (END, LOWY), color="muted", width=0.5)
    for s, n in PIECES:
        t = image(s)
        if n == DOT:
            c.point((s, UPY), r=2.0, color="accent")
            c.point((t + DOT / 2, LOWY), r=2.0, color="accent")
        else:
            c.segment((s, UPY), (s + n - 0.04, UPY), color="accent", width=2.6)
            c.segment((t, LOWY), (t + n - 0.04, LOWY), color="accent", width=2.6)
    for x, name in ((0, "0"), (DELTA, r"\delta_X"), (W1, r"\omega_1"), (W2, r"\omega_2"), (W3, r"\omega_3")):
        c.tick((x, UPY), length=6)
        c.label((x, UPY), name, pos="above", size="footnotesize", gap=5)
    low = ((0, "0"), (image(W1), r"\pi(\omega_1) = \delta_X"), (image(W2), r"\pi(\omega_2)"), (END, r"\alpha"))
    for x, name in low:
        c.tick((x, LOWY), length=6)
        c.label((x, LOWY), name, pos="below", size="footnotesize", gap=5)
    for x in (W1, W2):
        y, dx = 0.16, image(x) - x
        k = y / (UPY - LOWY)
        c.arrow((x + k * dx, UPY - y), (x + (1 - k) * dx, LOWY + y), color="ink", width=0.6, dash="dashed")
    c.label((0, UPY), r"X \subseteq H(\omega_3)", pos="left", size="footnotesize", gap=8)
    c.label((0, LOWY), "M", pos="left", size="footnotesize", gap=8)
    c.label((5.0, 0.85), r"\pi", pos="center", size="footnotesize")
