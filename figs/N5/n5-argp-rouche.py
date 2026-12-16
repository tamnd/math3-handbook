"""N5, Chapter 7, fig:argp-rouche.

Rouche's theorem as a dog on a leash. On the unit circle let f(z) = z^3 - 3z/10 and g(z) = f(z) + h(z) with
h(z) = 7/20 + z/4. Then |f(z)| >= 1 - 3/10 = 7/10 and |h(z)| <= 7/20 + 1/4 = 3/5 < 7/10, so |g - f| < |f| on the
circle. The owner f(z) and the dog g(z) walk around the circle of z together, joined by the leash from f(z) to g(z);
the leash is shorter than the distance of the owner from the post at 0, so the two curves wind the same number of
times about 0, here 3. So g has three zeros in the unit disc, as f has.

The method: the program samples both curves, checks |h| < |f| at each sample, and adds the changes of argument.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def f(z):
    return z ** 3 - 0.3 * z


def h(z):
    return 0.35 + 0.25 * z


N = 1200
ZS = [cmath.exp(2j * math.pi * k / N) for k in range(N + 1)]
F = [f(z) for z in ZS]
G = [f(z) + h(z) for z in ZS]
assert all(abs(h(z)) < abs(f(z)) for z in ZS)


def turns(ws):
    return sum(cmath.phase(ws[k + 1] / ws[k]) for k in range(len(ws) - 1)) / (2 * math.pi)


assert abs(turns(F) - 3) < 1e-9 and abs(turns(G) - 3) < 1e-9
ALT = ("One panel. Two closed curves that wind three times around the origin: the image of the unit circle under f "
       "and under g. Thin grey segments, the leashes, join matching points of the two curves; none of them passes "
       "through the origin, which is marked by a dot.")


@figure("n5-argp-rouche", size=(FULL * 0.5, 2.6), alt=ALT)
def rouche(c):
    c.view(-1.75, 1.85, -1.75, 1.75)
    c.axes(-1.6, 1.6, -1.6, 1.6, xlabel="u", ylabel="v", xticks=[-1, 1], yticks=[-1, 1], over=0.15)
    for k in range(0, N, 30):
        c.segment((F[k].real, F[k].imag), (G[k].real, G[k].imag), color="muted", width=0.4)
    c.curve([(w.real, w.imag) for w in F], color="series1", width=0.9)
    c.curve([(w.real, w.imag) for w in G], color="series2", width=0.9)
    c.point((0, 0), color="ink", r=1.6)
    c.label((F[N // 8].real, F[N // 8].imag), "f(\\gamma)", pos="left", size="scriptsize", color="series1")
    c.label((G[N // 8].real, G[N // 8].imag), "g(\\gamma)", pos="above right", size="scriptsize", color="series2")
