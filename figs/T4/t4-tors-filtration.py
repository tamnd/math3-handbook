"""T4, Chapter 3, fig:tors-filtration.

The levels of the multiples nP of P = (3, 5) on y^2 = x^3 - 2, for n = 1, ..., 12. The point nP lies in E(p^k)
exactly when p^{2k} divides the denominator of x(nP); the bar shows the largest such k, for p = 2 (top) and p = 5
(bottom). For p = 2 the level is 0 for odd n and rises by 1 at each doubling: 2P, 4P, 8P have levels 1, 2, 3. For
p = 5 every even n has level at least 1, and doubling keeps the level; the multiple 10P = 5(2P) has level 2.

The method: the program computes the multiples with exact fractions and reads off the valuations of x(nP).
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def add(p, q):
    if p is None:
        return q
    (x1, y1), (x2, y2) = p, q
    if x1 == x2 and y1 == -y2:
        return None
    lam = (3 * x1 * x1) / (2 * y1) if (x1, y1) == (x2, y2) else (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)


def val(q, p):
    d, k = q.denominator, 0
    while d % p == 0:
        d //= p
        k += 1
    return k


R, X = None, []
for n in range(1, 13):
    R = add(R, (Fr(3), Fr(5)))
    assert R[1] ** 2 == R[0] ** 3 - 2
    X.append(R[0])
LEV = {p: [val(x, p) // 2 for x in X] for p in (2, 5)}
assert all(val(x, p) % 2 == 0 for x in X for p in (2, 5))
assert LEV[2] == [0, 1, 0, 2, 0, 1, 0, 3, 0, 1, 0, 2]
assert LEV[5] == [0, 1, 0, 1, 0, 1, 0, 1, 0, 2, 0, 1]

ALT = ("Two bar charts, one above the other, with n = 1 to 12 on the horizontal axis. Top, for p = 2: bars of height "
       "1, 2, 1, 3, 1, 2 at n = 2, 4, 6, 8, 10, 12 and nothing at odd n. Bottom, for p = 5: bars of height 1 at the "
       "even n, except height 2 at n = 10.")


@figure("t4-tors-filtration", size=(FULL, 3.2), panels=2, cols=1, share=False, alt=ALT)
def filt(a, b):
    for c, p, col in ((a, 2, "series1"), (b, 5, "series2")):
        c.view(-0.3, 13.6, -0.9, 3.6)
        c.axes(0, 12.8, 0, 3.2, xlabel="n", ylabel="k", xticks=range(1, 13), yticks=(1, 2, 3), over=0.3,
               zero="")
        for n, k in enumerate(LEV[p], start=1):
            if k:
                c.polygon([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, k), (n - 0.3, k)], fill=col, color=col, width=0.4)
        c.caption = f"$p = {p}$"
