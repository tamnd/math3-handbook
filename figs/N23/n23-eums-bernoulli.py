"""N23, Chapter 2, fig:eums-bernoulli. The Bernoulli polynomials B_1, B_2, B_3, B_4 on [0, 1].

B_1 = x - 1/2, B_2 = x^2 - x + 1/6, B_3 = x^3 - 3x^2/2 + x/2, B_4 = x^4 - 2x^3 + x^2 - 1/30. The program checks the rule
B_n' = n B_{n-1} with difference quotients, the integral 0 over [0, 1], the symmetry B_n(1-x) = (-1)^n B_n(x), and the
values at 0 and 1 that the caption gives.
"""

from mhb.figlib import FULL, figure

B = [lambda x: 1.0, lambda x: x - 1 / 2, lambda x: x * x - x + 1 / 6, lambda x: x * (x - 1) * (x - 1 / 2),
     lambda x: x ** 4 - 2 * x ** 3 + x * x - 1 / 30]

for n in range(1, 5):
    for x in (0.1, 0.35, 0.8):
        assert abs((B[n](x + 1e-5) - B[n](x - 1e-5)) / 2e-5 - n * B[n - 1](x)) < 1e-8
        assert abs(B[n](1 - x) - (-1) ** n * B[n](x)) < 1e-14
    # The mean over the midpoints of 2000 intervals is the integral up to 1e-7.
    assert abs(sum(B[n]((i + 0.5) / 2000) for i in range(2000)) / 2000) < 1e-7
for n, left, right in ((1, -1 / 2, 1 / 2), (2, 1 / 6, 1 / 6), (3, 0, 0), (4, -1 / 30, -1 / 30)):
    assert abs(B[n](0) - left) < 1e-14 and abs(B[n](1) - right) < 1e-14

ALT = ("Four curves on the interval from 0 to 1. B_1 is a straight line from -1/2 to 1/2. B_2 is a parabola with the "
       "value 1/6 at both ends and its lowest point -1/12 in the middle. B_3 is a small wave that is 0 at 0, 1/2 and "
       "1. B_4 is a flat arch with the value -1/30 at both ends and 7/240 in the middle.")


@figure("n23-eums-bernoulli", size=(FULL * 0.68, 2.7), aspect="auto", alt=ALT)
def bernoulli(c):
    c.segment((0, 0), (1.05, 0), color="muted", width=0.5)
    c.axes(0, 1.08, -0.6, 0.57, xlabel="x", ylabel="", xticks=[0, 0.5, 1], xticklabels=["0", r"\tfrac12", "1"],
           yticks=[-0.5, 0, 1 / 6, 0.5], yticklabels=[r"-\tfrac12", "0", r"\tfrac16", r"\tfrac12"], over=0.03, zero="",
           origin=(0, -0.6))
    for n, dash in ((1, "solid"), (2, "dashed"), (3, "dotted"), (4, "dash dot")):
        c.function(B[n], 0, 1, color=f"series{n}", width=1.0, dash=dash)
    for n, x, pos in ((1, 0.8, "above left"), (2, 0.1, "above right"), (3, 0.27, "above"), (4, 0.7, "above")):
        c.label((x, B[n](x)), f"B_{n}", pos=pos, size="scriptsize", color=f"series{n}", gap=3)
