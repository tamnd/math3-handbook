"""F9, Chapter 3, fig:gchl-condensation. A submodel X of L_delta with gaps, and its collapse, a stage L_beta.

X is drawn as the parts of the cone L_delta over some intervals of heights. The collapse closes the gaps.
"""

from mhb.figlib import FULL, figure, tint

DELTA = 3.0
PIECES = [(0.0, 0.8), (1.25, 0.28), (1.85, 0.18), (2.4, 0.22)]      # X as (start, length); the first piece holds T
assert all(s + n < t for (s, n), (t, _) in zip(PIECES, PIECES[1:])) and PIECES[-1][0] + PIECES[-1][1] <= DELTA


def image(h):                                  # the collapse of the start of a piece
    return sum(n for s, n in PIECES if s < h)


BETA = sum(n for _, n in PIECES)
assert image(0.0) == 0 and all(image(s) <= s for s, _ in PIECES) and BETA <= DELTA


def half(h):                                   # half the width of L at the height h
    return 0.12 + 0.5 * h


def slab(x0, h, n):
    return [(x0 - half(h), h), (x0 + half(h), h), (x0 + half(h + n), h + n), (x0 - half(h + n), h + n)]


ALT = ("Left, a tall cone with the label L_delta. Four shaded slabs with gaps between them form X. The lowest slab starts "
       "at the bottom and has the label T. Right, a lower cone with the label L_beta, made of the same four slabs "
       "without gaps. Dashed arrows with the label pi lead from the slabs on the left to their places on the right. The "
       "slab T is at the same height on both sides.")


@figure("f9-gchl-condensation", size=(FULL * 0.95, 2.1), alt=ALT)
def condensation(c):
    left, right = 2.1, 7.6
    c.polygon([(left - half(0), 0), (left + half(0), 0), (left + half(DELTA), DELTA), (left - half(DELTA), DELTA)],
              color="ink", width=0.8)
    for k, (s, n) in enumerate(PIECES):
        t = image(s)
        fill = tint("accent", 0.55 if k == 0 else 0.8)
        c.polygon(slab(left, s, n), fill=fill, color="accent", width=0.6)
        c.polygon(slab(right, t, n), fill=fill, color="accent", width=0.6)
        a, b = (left + half(s + n / 2) + 0.12, s + n / 2), (right - half(t + n / 2) - 0.12, t + n / 2)
        c.arrow(a, b, color="ink", width=0.6, dash="dashed")
    c.label((left, 0.5), "T", pos="center", size="footnotesize")
    c.label((right, 0.5), "T", pos="center", size="footnotesize")
    c.label((left, 2.51), "X", pos="center", size="footnotesize")
    c.label((left, DELTA), r"L_\delta", pos="above", size="footnotesize", gap=4)
    c.label((right, BETA), r"L_\beta", pos="above", size="footnotesize", gap=4)
    c.label((5.0, 2.45), r"\pi", pos="center", size="footnotesize")
