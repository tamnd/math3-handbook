"""N6, Chapter 3, fig:omeas-quantile. The quantile transform carries the uniform law to a given law.

The distribution function F is 0 for x < 0, x/2 on [0, 1), 3/4 on [1, 2), 3/4 + (x - 2)/4 on [2, 3) and 1 for
x >= 3. So the law of F has the density 1/2 on [0, 1), the point mass 1/4 at 1 and the density 1/4 on [2, 3). Its
quantile function G(u) = inf{x : F(x) >= u} is 2u for u <= 1/2, 1 for 1/2 < u <= 3/4 and 2 + 4(u - 3/4) for
u > 3/4. The arrows start at u = 0.1, 0.3, 0.6, 0.7, 0.85 and 0.95 on the vertical axis, go across to the graph of
F, and down to G(u) = 0.2, 0.6, 1, 1, 2.4 and 2.8. All u in (1/2, 3/4] land at the jump x = 1, which so gets the
mass 1/4; no u lands in the flat part (1, 2).

The program checks G against the definition on a fine grid of x, and checks that G(u) <= x exactly when u <= F(x).
"""

from mhb.figlib import FULL, figure


def F(x):
    if x < 0:
        return 0.0
    if x < 1:
        return x / 2
    if x < 2:
        return 0.75
    if x < 3:
        return 0.75 + (x - 2) / 4
    return 1.0


def G(u):
    if u <= 0.5:
        return 2 * u
    if u <= 0.75:
        return 1.0
    return 2 + 4 * (u - 0.75)


XS = [-1 + 5 * j / 20000 for j in range(20001)]
US = [0.1, 0.3, 0.6, 0.7, 0.85, 0.95]
for u in US + [k / 100 for k in range(1, 100)]:
    inf = min(x for x in XS if F(x) >= u)
    assert abs(inf - G(u)) < 5e-4, (u, inf, G(u))
    assert all((G(u) <= x) == (u <= F(x)) for x in XS[::7])
assert [round(G(u), 6) for u in US] == [0.2, 0.6, 1.0, 1.0, 2.4, 2.8]

ALT = ("The graph of an increasing distribution function from 0 to 1 over the interval from 0 to 3: a ramp to "
       "1/2, a jump to 3/4 at x = 1, a flat part up to 2 and a second ramp to 1 at 3. Six horizontal arrows start "
       "at heights on the vertical axis, meet the graph, and turn down to the x-axis at 0.2, 0.6, 1, 1, 2.4 and 2.8.")


@figure("n6-omeas-quantile", size=(FULL * 0.75, 2.2), aspect="auto", alt=ALT)
def quantile(p):
    p.axes(-0.4, 3.5, 0, 1.05, xlabel="x", ylabel="u", xticks=[1, 2, 3], yticks=[0.5, 0.75, 1],
           yticklabels=[r"\tfrac12", r"\tfrac34", "1"], over=0.2)
    for lo, hi in [(-0.4, 1), (1, 3.5)]:
        p.function(F, lo, hi - 1e-9, n=300, color="accent", width=1.2)
    p.segment((1, 0.5), (1, 0.75), color="muted", width=0.5, dash="dashed")
    p.point((1, 0.5), color="accent", hollow=True, r=1.6)
    p.point((1, 0.75), color="accent", r=1.6)
    for u in US:
        x = G(u)
        p.segment((0, u), (x, u), color="ink", width=0.5, arrow="->")
        p.segment((x, u), (x, 0), color="ink", width=0.5, dash="dashed", arrow="->")
        p.point((0, u), color="ink", r=1.2)
