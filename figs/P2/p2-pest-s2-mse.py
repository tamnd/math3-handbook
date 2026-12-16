"""P2, Chapter 3, fig:pest-s2-mse (02-pest-estimators.md). The MSE of three estimators of a normal variance against n.

With SS the sum of squared deviations from the sample mean, SS/d has the MSE (2(n - 1) + (n - 1 - d)^2) sigma^4/d^2,
because SS/sigma^2 has mean n - 1 and variance 2(n - 1). The curves are the MSE over sigma^4 for d = n - 1, n and
n + 1, drawn as dots at n = 2, ..., 20. The program checks the closed forms 2/(n - 1), (2n - 1)/n^2 and 2/(n + 1), the
order d = n + 1 < d = n < d = n - 1 at every n >= 2, and the values 8/16 and 5.76/16 of the Go test at n = 5.
"""

from mhb.figlib import FULL, figure, style


def mse(n, d):
    return (2 * (n - 1) + (n - 1 - d) ** 2) / d ** 2


NS = range(2, 21)
for n in NS:
    assert abs(mse(n, n - 1) - 2 / (n - 1)) < 1e-12
    assert abs(mse(n, n) - (2 * n - 1) / n ** 2) < 1e-12
    assert abs(mse(n, n + 1) - 2 / (n + 1)) < 1e-12
    assert mse(n, n + 1) < mse(n, n) < mse(n, n - 1)
assert abs(16 * mse(5, 4) - 8) < 1e-12 and abs(16 * mse(5, 5) - 5.76) < 1e-12

ALT = ("Three rows of dots against n from 2 to 20, all falling toward 0. The top row, for S squared with the divisor "
       "n minus 1, starts at 2. The middle row, for the divisor n, starts at 0.75. The bottom row, for the divisor n "
       "plus 1, starts at about 0.67. The rows come together as n grows.")

STY = [(-1, "accent", r"d = n-1\ (S^2)"), (0, "ink", r"d = n\ (\hat\sigma^2)"), (1, "muted", r"d = n+1")]


@figure("p2-pest-s2-mse", size=(FULL, 2.1), aspect="auto", alt=ALT)
def s2_mse(a):
    a.axes(0, 20, 0, 2.1, xlabel="n", ylabel=r"\mathrm{MSE}/\sigma^4", xticks=[5, 10, 15, 20], yticks=[0.5, 1, 1.5, 2],
           over=0.6, zero="0")
    for k, col, lab in STY:
        pts = [(n, mse(n, n + k)) for n in NS]
        a.curve(pts, color=col, width=style.GRID)
        for p in pts:
            a.point(p, color=col, r=1.2)
    a.label((3, mse(3, 2)), STY[0][2], pos="right", color="accent", size="scriptsize")
    a.label((7, mse(7, 7)), STY[1][2], pos="above right", size="scriptsize")
    a.label((4, mse(4, 5)), STY[2][2], pos="below left", color="muted", size="scriptsize")
