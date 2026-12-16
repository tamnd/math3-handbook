"""P2, Chapter 7, fig:conj-grid (01-conj-posterior.md). Bayes' rule on a grid of eleven values of p.

The prior gives 1/11 to each of p = 0, 0.1, ..., 1. After 14 germinations in 20 seeds the posterior is the prior
times p^14 (1 - p)^6, divided by the sum. The program asserts the posterior values of ex:conj-grid (0.0776 at 0.5,
0.4026 at 0.7) and P(p >= 0.6) = 0.912, and draws the Beta(15, 7) density times the step 0.1 as a curve.
"""

from conjkit import beta_pdf, graph

from mhb.figlib import FULL, figure, style

GRID = [i / 10 for i in range(11)]
W = [p ** 14 * (1 - p) ** 6 / 11 for p in GRID]
POST = [w / sum(W) for w in W]
assert [round(v, 4) for v in POST[3:10]] == [0.0005, 0.0102, 0.0776, 0.2613, 0.4026, 0.2292, 0.0186]
assert round(sum(POST[6:]), 3) == 0.912

ALT = ("Bars at p equal to 0, 0.1 and so on up to 1. Light bars of equal height 1 over 11 for the prior. Dark bars "
       "for the posterior, near zero up to 0.4, then rising to a peak of 0.40 at 0.7 and falling to near zero at 0.9. "
       "A smooth curve follows the tops of the dark bars.")


@figure("p2-conj-grid", size=(FULL, 2.0), aspect="auto", alt=ALT)
def grid(a):
    a.axes(-0.05, 1.05, 0, 0.45, xlabel="p", ylabel="", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1],
           yticks=[0.1, 0.2, 0.3, 0.4], origin=(-0.05, 0), zero="", over=0.02)
    for p, q in zip(GRID, POST):
        a.region([(p - 0.035, 0), (p - 0.005, 0), (p - 0.005, 1 / 11), (p - 0.035, 1 / 11)], color="light",
                 k=style.REGION, edge="muted", width=style.CONSTR)
        if q > 1e-4:
            a.region([(p + 0.005, 0), (p + 0.035, 0), (p + 0.035, q), (p + 0.005, q)], color="accent",
                     k=style.REGION_STRONG, edge="accent", width=style.CTRL)
    a.curve(graph(lambda p: 0.1 * beta_pdf(p, 15, 7), 0, 1), color="ink", width=style.VECTOR)
