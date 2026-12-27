"""N23, Chapter 4, fig:taub-two-ways. Convergence, summability by arithmetic means and Abel summability.

The solid arrows to the right are the implications that hold for each series. The dashed arrows to the left hold for
real a_n with n a_n >= -C. The program checks two series that show why the condition is needed: for a_n = (-1)^n the
arithmetic means tend to 1/2 and the partial sums do not converge; for a_n = (-1)^n (n + 1) the Abel means tend to 1/4
and the arithmetic means do not converge.
"""

from mhb.figlib import FULL, figure


def means(a, n):
    s = t = 0
    out = []
    for k in range(n):
        s += a(k)
        t += s
        out.append(t / (k + 1))
    return out


_m = means(lambda k: (-1) ** k, 2001)
assert abs(_m[-1] - 0.5) < 1e-3 and abs(_m[-2] - 0.5) < 1e-3
_m = means(lambda k: (-1) ** k * (k + 1), 2001)
assert abs(_m[-1] - 0.5) < 1e-2 and abs(_m[-2]) < 1e-2
assert abs(sum((-1) ** k * (k + 1) * 0.99 ** k for k in range(5000)) - 1 / 1.99 ** 2) < 1e-9

BOXES = ((0.0, "convergence", r"s_n \to s"), (5.0, "arithmetic means", r"\sigma_n \to s"),
         (10.0, "Abel means", r"\sum a_n x^n \to s"))
W, H = 1.5, 0.62

ALT = ("Three boxes in a row: convergence, arithmetic means, Abel means. A solid arrow goes from each box to the next "
       "one on the right. A dashed arrow goes back from each box to the one on its left, and below it is the condition "
       "n times a_n is at least -C.")


@figure("n23-taub-two-ways", size=(FULL * 0.85, 1.25), aspect="auto", alt=ALT)
def two_ways(c):
    c.view(-1.7, 11.7, -1.15, 0.95)
    for x, name, formula in BOXES:
        c.polygon([(x - W, -H), (x + W, -H), (x + W, H), (x - W, H)], color="ink", width=0.8)
        c.text((x, 0.3), name + r"\strut", size="scriptsize")
        c.label((x, -0.25), formula + r"\strut", pos="center", size="scriptsize")
    for x in (0.0, 5.0):
        c.arrow((x + W + 0.12, 0.28), (x + 5 - W - 0.12, 0.28), color="series1", width=1.1)
        c.arrow((x + 5 - W - 0.12, -0.28), (x + W + 0.12, -0.28), color="series2", width=1.1, dash="dashed")
        c.label((x + 2.5, -0.28), "n a_n \\ge -C", pos="below", size="scriptsize", color="series2", gap=4)
