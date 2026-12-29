"""P6, Chapter 11, fig:bsm-call. The price of a call against the stock price.

The price of the call with the strike 100, the rate 0.05 and the volatility 0.2, by the formula of Black and Scholes,
for the stock prices from 60 to 140 and the times 1, 0.5 and 0.1 to maturity, with the payoff (S - 100)^+ (dashed).
The program checks the prices 10.4506, 6.8887 and 2.7737 at S = 100 of the Go package examples/P6/blackscholes.
"""

from mhb.figlib import WIDE, figure

from _bsm import K, R, SIGMA, call, curve

TAUS = (1.0, 0.5, 0.1)
AT = [float(call(100.0, K, tau, R, SIGMA)) for tau in TAUS]

for got, want in zip(AT, (10.4506, 6.8887, 2.7737)):
    assert abs(got - want) < 5e-5
assert 44 < float(call(140.0, K, 1.0, R, SIGMA)) < 46

ALT = ("A plot of three increasing convex curves over the stock price from 60 to 140, with a dashed broken line that "
       "is 0 up to 100 and then rises with slope 1 to 40. The highest curve starts near 0 at 60 and ends near 45 at "
       "140; the two lower curves lie between it and the dashed line, and the lowest one hugs the dashed line except "
       "near 100. Dots on the vertical through 100 mark the heights of about 10.5, 6.9 and 2.8.")


@figure("p6-bsm-call", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def price(c):
    c.axes(60, 140, 0, 48, xlabel="S", ylabel="", xticks=[60, 80, 100, 120, 140], yticks=[0, 10, 20, 30, 40],
           over=2, origin=(60, 0), zero="")
    c.path([(60, 0), (100, 0), (140, 40)], color="ink", width=0.6, dash="dashed")
    for i, tau in enumerate(TAUS):
        c.curve(curve(lambda s, tau=tau: call(s, K, tau, R, SIGMA), 60, 140, 160), color=f"series{i + 1}",
                width=1.0)
        c.point((100, round(AT[i], 4)), color=f"series{i + 1}", r=1.5)
