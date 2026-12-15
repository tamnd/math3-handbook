"""P1, Chapter 7, fig:jd-convolution-uniforms. Convolutions of the uniform density on [0, 1].

Panel (a): the box f on [0, 1] and the shifted box x -> f(s - x) on [s - 1, s] for s = 1.4; the overlap [0.4, 1]
has the length 0.6 = (f * f)(1.4). Panel (b): the density of U1 (a step), of U1 + U2 (a triangle) and of
U1 + U2 + U3 (three pieces of parabolas). The program checks that each density integrates to 1 and that the
triangle is the numerical convolution of two boxes.
"""

from mhb.figlib import FULL, figure, style, tint

S = 1.4


def f1(s):
    return 1.0 if 0 <= s <= 1 else 0.0


def f2(s):
    return s if 0 <= s <= 1 else (2 - s if 1 < s <= 2 else 0.0)


def f3(s):
    if 0 <= s <= 1:
        return s * s / 2
    if 1 < s <= 2:
        return (-2 * s * s + 6 * s - 3) / 2
    if 2 < s <= 3:
        return (3 - s) ** 2 / 2
    return 0.0


def integral(g, a, b, n=3000):
    h = (b - a) / n
    return sum(g(a + (i + 0.5) * h) for i in range(n)) * h


for g in (f1, f2, f3):
    assert abs(integral(g, -0.5, 3.5) - 1) < 1e-3
for s in (0.3, 1.0, 1.4, 1.8):
    assert abs(integral(lambda x: f1(x) * f1(s - x), 0, 1) - f2(s)) < 2e-3
    assert abs(integral(lambda x: f2(x) * f1(s + 0.6 - x), 0, 2) - f3(s + 0.6)) < 2e-3

ALT = ("Two panels. (a) A box of height 1 over 0 to 1, and a dashed box of the same size over 0.4 to 1.4; their "
       "overlap from 0.4 to 1 is dark and has the length 0.6. (b) Three densities: a flat step of height 1 over 0 to "
       "1, a triangle with its top 1 at 1 over 0 to 2, and a lower and wider bell of three parabola pieces over 0 to 3 "
       "with its top 0.75 at 1.5.")


@figure("p1-convolution-uniforms", size=(FULL, 2.1), panels=2, share=False, ratios=(1, 1.4), aspect="auto", alt=ALT)
def unif(a, b):
    a.region([(S - 1, 0), (1, 0), (1, 1), (S - 1, 1)], color="accent", k=0.35)
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.CURVE)
    a.polygon([(S - 1, 0), (S, 0), (S, 1), (S - 1, 1)], color="accent", width=style.CURVE, dash="dashed")
    a.axes(-0.3, 1.7, 0, 1.25, xlabel="x", ylabel="", xticks=[0, S - 1, 1, S], xticklabels=["0", "0.4", "1", "1.4"],
           yticks=[1], origin=(-0.3, 0), zero="")
    a.label((0.3, 1), "f(x)", pos="above", size="footnotesize")
    a.label((1.2, 1), "f(s - x)", pos="above", size="footnotesize", color="accent")
    a.brace((1, -0.32), (S - 1, -0.32), "0.6", size="footnotesize")
    a.caption = r"$(f * f)(1.4) = 0.6$"
    b.path([(-0.3, 0), (0, 0), (0, 1), (1, 1), (1, 0), (3.3, 0)], color="muted", width=style.CURVE)
    b.function(f2, -0.3, 3.3, n=331, color="accent", width=style.CURVE)
    b.function(f3, -0.3, 3.3, n=331, color="ink", width=style.CURVE)
    b.label((0.5, 1), "U_1", pos="above", size="footnotesize", color="muted")
    b.label((1.2, f2(1.2)), "U_1 + U_2", pos="above right", size="footnotesize", color="accent")
    b.label((2.4, f3(2.4)), "U_1 + U_2 + U_3", pos="above right", size="footnotesize")
    b.axes(-0.3, 3.3, 0, 1.25, xlabel="s", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1], origin=(-0.3, 0), zero="")
    b.caption = "densities of sums"
