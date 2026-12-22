"""A9, Chapter 2, fig:sltw-char-three. The polynomials of degree 3 in characteristic 3."""

from mhb.figlib import FULL, figure, tint

M, P = 3, 3
F = [(M - i) % P for i in range(M + 1)]     # f(x^(3-i) y^i) = (3-i) x^(2-i) y^(i+1)
E = [i % P for i in range(M + 1)]           # e(x^(3-i) y^i) = i x^(4-i) y^(i-1)
H = [(M - 2 * i) % P for i in range(M + 1)]
assert F == [0, 2, 1, 0] and E == [0, 1, 2, 0] and H == [0, 1, 2, 0]
DEAD = [i for i in range(M + 1) if F[i] == E[i] == H[i] == 0]
assert DEAD == [0, 3]                       # e, f and h kill x^3 and y^3

NAMES = ["x^3", "x^2 y", "x y^2", "y^3"]
STEP = 2.0
ALT = ("The monomials x^3, x^2 y, x y^2, y^3 in characteristic 3. x^3 and y^3 are shaded and no arrow leaves them. e sends "
       "x^2 y to x^3 and x y^2 to 2 x^2 y; f sends x^2 y to 2 x y^2 and x y^2 to y^3. The h-eigenvalues are 0, 1, -1, 0.")


def arc(x0, x1, y, bend):
    return [(x0 + (x1 - x0) * t / 12, y + bend * 4 * (t / 12) * (1 - t / 12)) for t in range(13)]


@figure("a9-sltw-char-three", size=(FULL, 1.6), alt=ALT)
def char_three(c):
    for i, name in enumerate(NAMES):
        x = i * STEP
        if i in DEAD:
            c.rounded_rect(x - 0.42, -0.24, x + 0.42, 0.24, 0.1, fill=tint("accent", 0.75), color="accent", width=0.6)
        c.label((x, 0), name, pos="center")
        c.label((x, -1.1), str(H[i] if H[i] < 2 else H[i] - P), pos="center", size="footnotesize", color="muted")
        if F[i]:
            c.path(arc(x + 0.25, x + STEP - 0.25, 0.3, 0.26), color="accent", width=0.8, arrow="->", smooth=True)
            c.label((x + STEP / 2, 0.8), str(F[i]), pos="center", size="footnotesize", color="accent")
        if E[i]:
            c.path(arc(x - 0.25, x - STEP + 0.25, -0.3, -0.26), color="ink", width=0.8, arrow="->", smooth=True)
            c.label((x - STEP / 2, -0.8), str(E[i]), pos="center", size="footnotesize")
    c.label((-0.9, 0.55), "f", pos="center", color="accent")
    c.label((-0.9, -0.55), "e", pos="center")
    c.label((-0.9, -1.1), "h", pos="center", color="muted")
