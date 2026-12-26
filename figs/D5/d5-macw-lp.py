"""D5, Chapter 10, fig:macw-lp. The second bound of McEliece, Rodemich, Rumsey and Welch.

Left: four bounds for long binary codes of Chapter 4 with the second bound, the least value of
1 + g(u^2) - g(u^2 + 2 delta u + 2 delta) for 0 <= u <= 1 - 2 delta, where g(s) = h((1 - sqrt(1 - s))/2). Right: the
difference to the Elias-Bassalygo bound. The program checks the ends of the interval, u = 0 (Elias and Bassalygo) and
u = 1 - 2 delta (the first bound), and that the second bound is less than the first one exactly for delta below 0.273.
"""

from math import log2, sqrt

from mhb.figlib import FULL, figure


def h(x):
    return 0.0 if x <= 0 or x >= 1 else -x * log2(x) - (1 - x) * log2(1 - x)


def g(s):
    return h((1 - sqrt(max(0.0, 1 - s))) / 2)


def bracket(d, u):
    return 1 + g(u * u) - g(min(1.0, u * u + 2 * d * u + 2 * d))


def elias(d):
    return 1 - g(2 * d)


def first(d):
    return h(max(0.0, 0.5 - sqrt(d * (1 - d))))


def second(d, m=2000):
    e = 1 - 2 * d
    k = min(range(m + 1), key=lambda i: bracket(d, e * i / m))
    a, b = e * max(k - 1, 0) / m, e * min(k + 1, m) / m
    for _ in range(40):
        c1, c2 = a + (b - a) / 3, b - (b - a) / 3
        a, b = (a, c2) if bracket(d, c1) < bracket(d, c2) else (c1, b)
    return min(bracket(d, (a + b) / 2), bracket(d, 0), bracket(d, e))


XS = [k / 200 for k in range(1, 100)]
SECOND = {d: second(d) for d in XS}
for d in XS:
    assert abs(bracket(d, 0) - elias(d)) < 1e-9 and abs(bracket(d, 1 - 2 * d) - first(d)) < 1e-6
    assert 1 - h(d) < SECOND[d] <= min(elias(d), first(d)) + 1e-6
assert first(0.272) - second(0.272) > 1e-7 and abs(first(0.274) - second(0.274)) < 1e-9
assert abs(SECOND[0.1] - 0.693) < 5e-4 and abs(elias(0.1) - 0.702) < 5e-4 and abs(first(0.1) - 0.722) < 5e-4
FINE = [0.0] + [k / 10000 for k in range(1, 100)] + [k / 1000 for k in range(10, 501)]
XX = [0.0] + XS + [0.5]
SEC = {**SECOND, 0.0: 1.0, 0.5: 0.0}
LOW = min(SEC[d] - elias(d) for d in XX)
assert abs(LOW + 0.071) < 5e-4 and abs(max(first(d) - elias(d) for d in FINE) - 0.030) < 5e-4

ALT = ("Two plots over the relative distance from 0 to 0.5. Left: falling curves from (0, 1), from the top at 0.4 "
       "Hamming, the straight line of Plotkin, Elias-Bassalygo, the second bound, and the Gilbert-Varshamov curve "
       "below all. The Hamming curve ends at 0.19 and the others end at 0. Right: the difference to the "
       "Elias-Bassalygo bound. The first bound rises to 0.030, is above 0 up to 0.15 and then below 0. The second "
       "bound is never above 0, and it joins the first at 0.273. Both have the lowest value -0.071 near 0.37 and go "
       "back to 0 at 0.5.")


@figure("d5-macw-lp", size=(FULL, 2.7), aspect="auto", panels=2, share=False, alt=ALT)
def lp(a, b):
    xt, xl = [0, 0.1, 0.2, 0.3, 0.4, 0.5], ["0", "0.1", "0.2", "0.3", "0.4", "0.5"]
    a.axes(0, 0.5, 0, 1, xlabel=r"\delta", ylabel="R", xticks=xt, xticklabels=xl, yticks=[0, 0.5, 1],
           yticklabels=["0", "0.5", "1"], over=0.03)
    a.curve([(d, 1 - h(d / 2)) for d in FINE], color="series2", width=0.9)
    a.curve([(0, 1), (0.5, 0)], color="series3", width=0.9)
    a.curve([(d, 1 - h(d)) for d in FINE], color="series1", width=1.4)
    a.curve([(d, elias(d)) for d in FINE], color="series4", width=0.9, dash="dashed")
    a.curve([(d, SEC[d]) for d in XX], color="ink", width=1.1)
    rows = [("Hamming", "series2", "solid"), ("Plotkin", "series3", "solid"),
            ("Elias-Bassalygo", "series4", "dashed"), ("second bound", "ink", "solid"),
            ("Gilbert-Varshamov", "series1", "solid")]
    for k, (name, col, dash) in enumerate(rows):
        y = 1.0 - 0.085 * k
        a.segment((0.225, y), (0.27, y), color=col, width=1.4 if col == "series1" else 1.0, dash=dash)
        a.text((0.28, y), name, pos="right", size="scriptsize")
    b.axes(0, 0.5, -0.075, 0.03, xlabel="", ylabel="", xticks=xt[1:], xticklabels=["", "", "", "", ""], yticks=[-0.05, 0, 0.025],
           yticklabels=["-0.05", "0", "0.025"], over=0.004)
    b.label((0.505, 0.0), r"\delta", pos="right", size="footnotesize")
    for x, s in zip(xt[1:], xl[1:]):
        b.label((x, -0.077), s, pos="below", size="footnotesize")
    b.curve([(d, first(d) - elias(d)) for d in FINE], color="series3", width=1.0, dash="dash dot")
    b.curve([(d, SEC[d] - elias(d)) for d in XX], color="ink", width=1.1)
    b.text((0.12, 0.018), "first bound", pos="right", size="scriptsize")
    b.text((0.17, -0.028), "second bound", pos="left", size="scriptsize")
