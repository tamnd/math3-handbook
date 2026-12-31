"""G27, Chapter 3, fig:stch-half-line. The closures of [n, infinity) in beta H shrink to the remainder H*.

The program draws the half-line H = [0, infinity) with the marks 0, 1, 2, 3 (the number n at x = 1.5 n), an oval for
H* at its right end, and for n = 1, 2, 3 a frame around [n, infinity) and the oval. It checks that each frame lies
inside the frame before it, that each frame contains the oval, and that the mark n is inside frame n but the mark
n - 1 is not.
"""

from mhb.figlib import FULL, figure

S = 1.5                 # the number n is at x = S n
OX, RX, RY = 8.0, 0.35, 0.45   # the oval of H*


def frame(n):
    k = 4 - n
    return (S * n - 0.2, -(0.62 + 0.2 * k), OX + RX + 0.12 + 0.12 * k, 0.62 + 0.2 * k)


FRAMES = [frame(n) for n in (1, 2, 3)]
for a, b in zip(FRAMES, FRAMES[1:]):
    assert a[0] < b[0] and a[1] < b[1] and a[2] > b[2] and a[3] > b[3]
for n, (x0, y0, x1, y1) in zip((1, 2, 3), FRAMES):
    assert x0 < OX - RX and x1 > OX + RX and y0 < -RY and y1 > RY
    assert x0 < S * n < x1 and not x0 < S * (n - 1) < x1

ALT = ("A horizontal ray starting at 0 with marks at 1, 2 and 3, ending in a shaded oval labelled H star. Three nested "
       "rounded frames start at 1, 2 and 3 and all reach to the right around the oval; each is labelled as the "
       "closure of the ray from n to infinity.")


@figure("g27-stch-half-line", size=(FULL * 0.9, 1.5), panels=1, alt=ALT)
def plot(c):
    c.segment((0.0, 0.0), (OX - RX - 0.15, 0.0), color="ink", width=1.0)
    c.segment((OX - RX - 0.15, 0.0), (OX - RX, 0.0), color="ink", width=1.0, dash="dotted")
    c.point((0.0, 0.0), r=1.8, color="ink")
    for n in range(4):
        c.segment((S * n, -0.08), (S * n, 0.08), color="ink", width=0.8)
        c.label((S * n, -0.08), str(n), pos="below", size="footnotesize")
    import math
    oval = [(OX + RX * math.cos(t), RY * math.sin(t)) for t in [2 * math.pi * k / 48 for k in range(48)]]
    c.region(oval, color="accent", edge="accent")
    c.label((OX, 0.0), "H^*", pos="center", size="footnotesize")
    for n, (x0, y0, x1, y1) in zip((1, 2, 3), FRAMES):
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="muted", width=0.6)
        c.label((x0 + 0.05, y1), r"\overline{[%d, \infty)}" % n, pos="below right", size="footnotesize", gap=1.5)
    c.view(-0.3, 9.4, -1.25, 1.55)
