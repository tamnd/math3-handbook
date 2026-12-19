"""N1, Chapter 7, fig:der-corner. Two continuous functions with no derivative at 0.

(a) |x| with the extensions of its two halves dashed: the right secants have the slope 1, the left ones -1.
(b) The cube root with the secants through the origin and (h, h^(1/3)) for h = 0.5, 0.1, 0.02; their slopes
h^(-2/3) grow without bound, and the vertical tangent x = 0 is dashed in the accent colour. The program checks the
slopes.
"""

from mhb.figlib import FULL, figure, style


def cbrt(x):
    return x ** (1 / 3) if x >= 0 else -((-x) ** (1 / 3))


HS = (0.5, 0.1, 0.02)
SL = [cbrt(h) / h for h in HS]
assert all(abs(s - h ** (-2 / 3)) < 1e-9 for s, h in zip(SL, HS))
assert SL[0] < SL[1] < SL[2] and SL[2] > 13
assert all(abs(abs(h) / h - (1 if h > 0 else -1)) == 0 for h in (0.3, -0.3))


@figure("n1-corner", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt="Left: a V-shaped graph with its corner at the origin; each arm continued past the corner as a dashed line. Right: an S-shaped curve that is vertical at the origin, with three lines through the origin that get steeper and steeper, and a dashed vertical line.")
def corner(a, b):
    a.axes(-1.3, 1.3, -0.7, 1.3, xticks=[-1, 1], yticks=[1])
    a.function(lambda x: x, -0.65, 0, color="muted", width=style.CONSTR, dash="dashed")
    a.function(lambda x: -x, 0, 0.65, color="muted", width=style.CONSTR, dash="dashed")
    a.function(abs, -1.2, 1.2, color="ink", width=style.CURVE)
    a.caption = r"$|x|$"
    b.axes(-1.3, 1.3, -1.3, 1.3, xticks=[-1, 1], yticks=[-1, 1], origin=(-1.3, 0))
    for h, s in zip(HS, SL):
        b.function(lambda x, s=s: s * x, -1.25 / s, 1.25 / s, color="muted", width=style.CONSTR)
        b.point((h, cbrt(h)), r=1.2)
    b.segment((0, -1.3), (0, 1.3), color="accent", width=style.VECTOR, dash="dashed")
    b.function(cbrt, -1.25, 1.25, n=400, color="ink", width=style.CURVE)
    b.caption = r"$\sqrt[3]{x}$"
