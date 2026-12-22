"""C1, Chapter 1, fig:flp-horner. Horner's method on (x - 2)^9 in expanded form, near x = 2.

The coefficients of (x - 2)^9 = x^9 - 18 x^8 + ... - 512 are integers, stored exactly. At 8,000 points of
[1.92, 2.08] the program evaluates the polynomial by Horner's method in double precision with the running error bound
of the chapter, and compares with (x - 2)^9, which is exact to a few u because x - 2 is exact. It checks that every
computed value lies within its running bound of the true value, and that the noise is larger than the true value for
|x - 2| < 0.03. The plot shows the computed values (dots), the true curve (accent) and the true value plus and minus the
running bound (thin lines), in units of 10^-10.
"""

import math

from mhb.figlib import FULL, figure, style

U = 2.0 ** -53
A = [math.comb(9, k) * (-2.0) ** (9 - k) for k in range(10)]


def horner(x):
    p = A[9]
    mu = abs(p) / 2
    for i in range(8, -1, -1):
        p = p * x + A[i]
        mu = mu * abs(x) + abs(p)
    return p, U * (2 * mu - abs(p))


XS = [1.92 + 0.16 * k / 7999 for k in range(8000)]
VAL = [horner(x) for x in XS]
TRUE = [(x - 2) ** 9 for x in XS]
assert all(abs(p - t) <= b for (p, b), t in zip(VAL, TRUE))
assert max(abs(p - t) for (p, _), t, x in zip(VAL, TRUE, XS) if abs(x - 2) < 0.03) > max(
    abs(t) for t, x in zip(TRUE, XS) if abs(x - 2) < 0.03)
S = 1e10

ALT = ("A plot over x from 1.92 to 2.08 with heights from about -1.4 to 1.4 in units of 10^-10. An accent curve, the "
       "true (x - 2)^9, is flat near x = 2 and bends up to the right and down to the left. The computed values form a "
       "band of noise around it of height about 0.1 near the middle, so that near 2 the dots do not even have the "
       "right sign. Two thin lines bound the band.")


@figure("c1-flp-horner", size=(FULL, 2.2), aspect="auto", alt=ALT)
def horner_fig(c):
    c.axes(1.92, 2.081, -1.45, 1.45, xlabel="x", ylabel="", xticks=[1.92, 1.96, 2.0, 2.04, 2.08],
           yticks=[-1, -0.5, 0, 0.5, 1], yticklabels=["-10^{-10}", "", "0", "", "10^{-10}"], origin=(1.92, -1.45), zero="",
           grid=True, over=0.004, halo=True)
    c.segment((1.92, 0), (2.08, 0), color="muted", width=style.CONSTR)
    seen = set()
    for x, (p, _) in zip(XS, VAL):
        k = (round(x / 1e-4), round(p * S / 5e-3))  # one dot in each cell about a quarter of a point wide
        if k not in seen:
            seen.add(k)
            c.point((x, p * S), r=0.35, color="ink")
    c.polyline([(x, (t + b) * S) for x, t, (_, b) in zip(XS[::20], TRUE[::20], VAL[::20])], color="muted",
               width=style.CONSTR)
    c.polyline([(x, (t - b) * S) for x, t, (_, b) in zip(XS[::20], TRUE[::20], VAL[::20])], color="muted",
               width=style.CONSTR)
    c.curve([(x, t * S) for x, t in zip(XS[::20], TRUE[::20])], color="accent", width=style.CURVE)
