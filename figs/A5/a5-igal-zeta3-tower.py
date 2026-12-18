"""A5, Chapter 12, fig:igal-zeta3-tower. The tower of 3-power cyclotomic fields and its real subfields.

The right column holds Q(zeta_3), Q(zeta_9), Q(zeta_27), of degrees phi(3^k) = 2 * 3^(k-1) over Q, with the union
Q(zeta_(3^infinity)) on top after a dotted gap. The left column holds the real subfields Q, Q(cos 2 pi/9),
Q(cos 2 pi/27), of degrees 3^(k-1), with their union F on top. Vertical steps have degree 3 and horizontal steps
degree 2. The program checks these degrees from Euler's phi.
"""

from mhb.figlib import figure


def phi(n):
    return sum(1 for k in range(1, n + 1) if __import__("math").gcd(k, n) == 1)


for k in (1, 2, 3):
    assert phi(3 ** k) == 2 * 3 ** (k - 1)
    assert phi(3 ** k) // 2 == 3 ** (k - 1)
for k in (1, 2):
    assert phi(3 ** (k + 1)) // phi(3 ** k) == 3

LEFT = [r"\mathbb{Q}", r"\mathbb{Q}(\cos\tfrac{2\pi}{9})", r"\mathbb{Q}(\cos\tfrac{2\pi}{27})"]
RIGHT = [r"\mathbb{Q}(\zeta_{3})", r"\mathbb{Q}(\zeta_{9})", r"\mathbb{Q}(\zeta_{27})"]
XL, XR, W, H = -1.5, 1.5, 0.85, 0.22
YS = [0.0, 0.9, 1.8]
YTOP = 2.55

ALT = ("Two columns of fields joined by horizontal edges of degree 2. Left column, bottom to top: Q, Q of cos 2 pi "
       "over 9, Q of cos 2 pi over 27, then after a dotted line the union F. Right column: Q of zeta 3, Q of zeta 9, "
       "Q of zeta 27, then after a dotted line Q of zeta 3 to the infinity. Vertical edges have degree 3.")


@figure("a5-igal-zeta3-tower", size=(4.6, 2.6), alt=ALT)
def tower(c):
    for x, names, top in ((XL, LEFT, r"F"), (XR, RIGHT, r"\mathbb{Q}(\zeta_{3^\infty})")):
        for i in range(2):
            c.segment((x, YS[i] + H), (x, YS[i + 1] - H), color="ink", width=0.6)
            c.label((x + 0.08, (YS[i] + YS[i + 1]) / 2), "3", pos="right", size="footnotesize", color="accent")
        c.segment((x, YS[2] + H), (x, YTOP - 0.2), color="muted", width=0.6, dash="dotted")
        c.label((x, YTOP), top, pos="center", size="footnotesize")
        for y, name in zip(YS, names):
            c.rounded_rect(x - W, y - H, x + W, y + H, 0.07, color="ink", width=0.6, fill="white")
            c.label((x, y), name, pos="center", size="footnotesize")
    for y in YS:
        c.segment((XL + W, y), (XR - W, y), color="ink", width=0.6)
        c.label((0.0, y), "2", pos="above", size="footnotesize", color="accent")
    c.segment((XL + 0.5, YTOP), (XR - 0.9, YTOP), color="muted", width=0.6, dash="dotted")
    c.label((0.0, YTOP), "2", pos="above", size="footnotesize", color="accent")
    c.view(-2.6, 2.6, -0.4, YTOP + 0.3)
