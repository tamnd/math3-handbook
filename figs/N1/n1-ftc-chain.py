"""N1, Chapter 11, fig:ftc-chain. A function f, its integral function F, and the derivative of F, side by side.

The function f(t) = 0.5 + 0.5 t for t < 2 and f(t) = 0.5 for t >= 2 on [0, 4] jumps down at 2. Its integral function
from 0 is F(x) = 0.5 x + 0.25 x^2 for x <= 2 and F(x) = 2 + 0.5 (x - 2) for x >= 2. F is continuous, with a corner
at 2. Its derivative is f at each point except 2, where the left slope is 1.5 and the right slope is 0.5. The program
checks F(2) = 2 and the one-sided difference quotients at 2 with fractions.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

J = 2.0


def F(x):
    return 0.5 * x + 0.25 * x * x if x <= J else 2 + 0.5 * (x - J)


def Ffr(x):
    return Fr(1, 2) * x + Fr(1, 4) * x * x if x <= 2 else 2 + Fr(1, 2) * (x - 2)


assert Ffr(Fr(2)) == 2
for k in range(1, 30):
    h = Fr(1, 10 * k)
    assert (Ffr(Fr(2)) - Ffr(2 - h)) / h == Fr(3, 2) - h / 4
    assert (Ffr(2 + h) - Ffr(Fr(2))) / h == Fr(1, 2)


def step(c, ymax, label):
    c.axes(0, 4.3, 0, ymax, xlabel="x", ylabel="y", xticks=[J], xticklabels=[r"$2$"], yticks=[0.5, 1.5] if ymax < 2 else [1, 2, 3], origin=(0, 0))
    c.label((3.3, 0.5 if ymax < 2 else F(3.3)), label, pos="above" if ymax < 2 else "above left", size="footnotesize")


@figure("n1-ftc-chain", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt="Three graphs side by side. Left: a function that rises along a line and then jumps down at 2 to a constant. Middle: its integral function, a smooth curve that turns into a line at 2 with a corner. Right: the slopes of the middle graph, which repeat the left graph except at the point 2.")
def chain(top, mid, bot):
    for c, lab in ((top, r"y = f(t)"), (bot, r"y = F'(x)")):
        step(c, 1.8, lab)
        c.function(lambda t: 0.5 + 0.5 * t, 0, J)
        c.function(lambda t: 0.5, J, 4.1)
        c.segment((J, 0), (J, 1.5), color="muted", width=style.CONSTR, dash="dotted")
    top.point((J, 1.5), hollow=True, r=1.6)
    top.point((J, 0.5), r=1.6)
    bot.point((J, 1.5), hollow=True, r=1.6)
    bot.point((J, 0.5), hollow=True, r=1.6)
    top.caption = r"$f$, with a jump at 2"
    step(mid, 3.3, r"y = F(x)")
    mid.function(F, 0, 4.1)
    mid.point((J, F(J)), r=1.6)
    mid.segment((J, 0), (J, F(J)), color="muted", width=style.CONSTR, dash="dotted")
    mid.caption = r"$F(x) = \int_0^x f$, with a corner at 2"
    bot.caption = r"$F' = f$ except at 2"
