"""N10, Chapter 7, fig:logi-cobwebs. Cobwebs of the logistic map f(x) = mu x (1 - x) from x_0 = 0.2 at
mu = 2.5, 3.2, 3.5 and 3.9.

The first 30 steps are drawn thin and grey, and the cycle that the orbit settles on in the accent: the fixed
point 1 - 1/mu = 0.6 at mu = 2.5, a square (a 2-cycle) at 3.2, a cycle of period 4 at 3.5. At 3.9 there is no
cycle, and the first 40 steps are drawn thin in the accent. The program checks these periods on the orbit from 0.2 after 2000 steps (and that at
3.9 no period up to 64 shows).
"""

from n10kit import cobweb_points, draw_graph, graph_square, logistic, orbit

from mhb.figlib import FULL, figure, style

X0, HEAD, LATE = 0.2, 30, 2000
CASES = [(2.5, 1), (3.2, 2), (3.5, 4), (3.9, 0)]


def seen_period(mu, maxp=64):
    xs = orbit(logistic(mu), X0, 2000 + 2 * maxp)[2000:]
    for p in range(1, maxp + 1):
        if all(abs(xs[k + p] - xs[k]) < 1e-7 for k in range(maxp)):
            return p
    return 0


for mu, p in CASES:
    assert seen_period(mu) == p, (mu, seen_period(mu))
WEBS = {}
for mu, p in CASES:
    f = logistic(mu)
    if p == 0:
        WEBS[mu] = ([], cobweb_points(f, X0, 40))
    else:
        late = orbit(f, X0, LATE)[-1]
        cyc = cobweb_points(f, late, p, y0=late)
        assert abs(cyc[-1][0] - late) < 1e-9
        WEBS[mu] = (cobweb_points(f, X0, HEAD), cyc)
FIXED = 1 - 1 / 2.5

ALT = ("Four small square graphs of the logistic hump with the dashed diagonal, each with a cobweb from x = 0.2. "
       "At mu = 2.5 the cobweb closes in on the marked point where the hump meets the diagonal. At 3.2 it settles on a "
       "square. At 3.5 it settles on a loop with four corners on the hump. At 3.9 it wanders over most of the "
       "square.")


@figure("n10-logi-cobwebs", size=(FULL, 1.75), panels=4, share=False, alt=ALT)
def cobwebs(*panels):
    for c, (mu, p) in zip(panels, CASES):
        graph_square(c, 0, 1, ticks=[1])
        draw_graph(c, logistic(mu), 0, 1)
        head, tail = WEBS[mu]
        if head:
            c.path(head, color="muted", width=style.CTRL)
        if p == 1:
            c.point((FIXED, FIXED), color="accent", r=1.8)
        else:
            c.path(tail, color="accent", width=style.CTRL if p == 0 else style.VECTOR)
        c.caption = rf"$\mu = {mu}$"
