"""C4, Chapter 8, fig:qnwt-quadratic. The error 1 - x_k of Newton's method and of gradient descent on
f(x) = x - log x from x_0 = 0.5, on a logarithmic scale.

Newton's step for f is x - f'(x)/f''(x) = x - (1 - 1/x) x^2 = 2x - x^2, so 1 - x_{k+1} = (1 - x_k)^2 and the error
is 0.5^(2^k): its logarithm doubles at each step (TestXMinusLog). Gradient descent uses the fixed step 1/4 = 1/L,
where L = 4 is the largest value of f''(x) = 1/x^2 on [0.5, infinity); its error shrinks by a factor that tends to
1 - f''(1)/4 = 3/4, so its logarithm falls on a line. The program runs both methods in floating
point, checks the Newton errors against 0.5^(2^k) and the values log10 = -0.6, -1.2, -2.4, -4.8, -9.6 for k = 1 to 5,
and checks that the ratios of the gradient descent errors grow from 1/2 toward 3/4, the last one
above 0.747 at k = 12, where the error is about 0.0076."""

import math

from mhb.figlib import WIDE, figure

K = 5
NT = [0.5]
for _ in range(K):
    x = NT[-1]
    NT.append(x - (1 - 1 / x) * x * x)
ERR = [1 - x for x in NT]
for k, e in enumerate(ERR):
    assert abs(e - 0.5 ** (2**k)) <= 1e-15
assert [round(math.log10(e), 1) for e in ERR[1:]] == [-0.6, -1.2, -2.4, -4.8, -9.6]
assert NT[1:5] == [0.75, 0.9375, 0.99609375, 0.9999847412109375]

KG = 12
GD = [0.5]
for _ in range(KG):
    x = GD[-1]
    GD.append(x - 0.25 * (1 - 1 / x))
GERR = [1 - x for x in GD]
RATIO = [GERR[k + 1] / GERR[k] for k in range(KG)]
assert all(e > 0 for e in GERR) and RATIO[0] == 0.5 and all(0.66 < r < 0.75 for r in RATIO[1:]) and RATIO[-1] > 0.747
assert RATIO == sorted(RATIO) and abs(GERR[KG] - 0.00756) < 1e-5

Y0, Y1 = -10.0, 0.0

ALT = ("A plot of the error 1 - x_k on a logarithmic scale against k from 0 to 12. The Newton points fall faster and "
       "faster: about 10^-0.3, 10^-0.6, 10^-1.2, 10^-2.4, 10^-4.8 and 10^-9.6 at k = 0 to 5, so each drop is twice "
       "the one before. The gradient descent points lie close to a straight line that falls slowly, to about 10^-2.1 "
       "at k = 12.")


@figure("c4-qnwt-quadratic", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def quadratic(c):
    c.view(-1.2, 13.4, Y0 - 1.3, Y1 + 0.9)
    c.axes(0, 12.4, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=0.5,
           xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[-10, -8, -6, -4, -2, 0],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"])
    for y in (-8, -6, -4, -2, 0):
        c.segment((0, y), (12.4, y), color="light", width=0.3)
    c.polyline([(k, math.log10(e)) for k, e in enumerate(GERR)], color="series1", width=0.8)
    c.polyline([(k, math.log10(e)) for k, e in enumerate(ERR)], color="series2", width=0.8)
    for k, e in enumerate(GERR):
        c.point((k, math.log10(e)), color="series1", r=1.3)
    for k, e in enumerate(ERR):
        c.point((k, math.log10(e)), color="series2", r=1.5)
    c.label((5, math.log10(ERR[5])), r"\text{Newton}", pos="right", color="series2", size="footnotesize")
    c.label((8, math.log10(GERR[8])), r"\text{gradient descent}", pos="above right", color="series1",
            size="footnotesize")
