"""A9, Chapter 2, fig:sltw-ladder. V(4) on its standard basis, with the coefficients of e and f."""

from mhb.figlib import FULL, figure

M = 4
E = [M - i + 1 if i > 0 else 0 for i in range(M + 1)]   # e v_i = (M - i + 1) v_(i-1)
F = [i + 1 if i < M else 0 for i in range(M + 1)]       # f v_i = (i + 1) v_(i+1)
H = [M - 2 * i for i in range(M + 1)]
for i in range(M + 1):
    ef = F[i] * E[i + 1] if i < M else 0
    fe = E[i] * F[i - 1] if i > 0 else 0
    assert ef - fe == H[i]
assert (E[1:], F[:-1], H) == ([4, 3, 2, 1], [1, 2, 3, 4], [4, 2, 0, -2, -4])

STEP = 1.7
ALT = ("The basis v_0 to v_4 of V(4) in a row, with the weights 4, 2, 0, -2, -4 below. The arrows of f to the right "
       "have the coefficients 1, 2, 3, 4, and the arrows of e to the left have 4, 3, 2, 1.")


def arc(x0, x1, y, bend):
    return [(x0 + (x1 - x0) * t / 12, y + bend * 4 * (t / 12) * (1 - t / 12)) for t in range(13)]


@figure("a9-sltw-ladder", size=(FULL, 1.7), alt=ALT)
def ladder(c):
    for i in range(M + 1):
        x = i * STEP
        c.circle((x, 0), 0.3, color="muted", width=0.6)
        c.label((x, 0), f"v_{i}", pos="center", size="footnotesize")
        c.label((x, -1.1), str(H[i]), pos="center", size="footnotesize", color="muted")
        if i < M:
            c.path(arc(x + 0.3, x + STEP - 0.3, 0.22, 0.28), color="accent", width=0.8, arrow="->", smooth=True)
            c.label((x + STEP / 2, 0.76), str(F[i]), pos="center", size="footnotesize", color="accent")
            c.path(arc(x + STEP - 0.3, x + 0.3, -0.22, -0.28), color="ink", width=0.8, arrow="->", smooth=True)
            c.label((x + STEP / 2, -0.76), str(E[i + 1]), pos="center", size="footnotesize")
    c.label((-0.85, 0.5), "f", pos="center", color="accent")
    c.label((-0.85, -0.5), "e", pos="center")
    c.label((-0.85, -1.1), "h", pos="center", color="muted")
