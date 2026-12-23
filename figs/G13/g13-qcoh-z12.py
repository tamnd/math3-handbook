"""G13, Chapter 8, fig:qcoh-z12. The stalks and the fibres of the sheaf of Z/12 on Spec Z."""

from mhb.figlib import FULL, figure, tint

PRIMES = [2, 3, 5, 7, 11, 13]


def length(p, n=12):
    k = 0
    while n % p == 0:
        n, k = n // p, k + 1
    return k


STALKS = [length(p) for p in PRIMES]
FIBRES = [min(k, 1) for k in STALKS]      # Z/12 tensor F_p is cyclic
assert STALKS == [2, 1, 0, 0, 0, 0] and FIBRES == [1, 1, 0, 0, 0, 0]
assert all(sum(1 for a in range(12) if p * a % 12 == 0) == p ** f for p, f in zip(PRIMES, FIBRES))

ALT = ("A horizontal line with the points (2), (3), (5), (7), (11), (13), dots, and an open circle for (0). Over (2) are two boxes, "
       "the upper one dark, over (3) one dark box, and over the other points nothing. A row below has the dimensions of the fibres "
       "1, 1, 0, 0, 0, 0 and 0.")


@figure("g13-qcoh-z12", size=(FULL, 1.85), alt=ALT)
def z12(c):
    step, w, h = 1.15, 0.32, 0.5
    end = step * (len(PRIMES) + 1)
    c.segment((-0.6, 0), (step * (len(PRIMES) - 0.35), 0), color="ink", width=1.0, layer=0)
    c.label((step * (len(PRIMES) - 0.02), 0), r"\cdots", pos="center")
    for i, (p, n, d) in enumerate(zip(PRIMES, STALKS, FIBRES)):
        x = step * i
        c.point((x, 0), color="ink", r=2.2)
        c.label((x, -0.42), rf"({p})", pos="center", size="footnotesize")
        for k in range(n):
            top = k == n - 1
            lo = 0.22 + (h + 0.06) * k
            c.path([(x - w, lo), (x + w, lo), (x + w, lo + h), (x - w, lo + h)], color="accent", width=0.8, closed=True,
                   fill=tint("accent", 0.35 if top else 0.88), layer=1)
        c.label((x, -1.0), str(d), pos="center", size="footnotesize")
    c.label((step * 0, 1.5), r"\mathbb{Z}/4", pos="center", size="footnotesize")
    c.label((step * 1, 0.95), r"\mathbb{Z}/3", pos="center", size="footnotesize")
    c.point((end, 0), color="ink", r=2.6, hollow=True)
    c.label((end, -0.42), "(0)", pos="center", size="footnotesize")
    c.label((end, -1.0), "0", pos="center", size="footnotesize")
    c.label((-0.85, 0), r"\operatorname{Spec}\mathbb{Z}", pos="left", size="footnotesize")
    c.label((-0.85, -1.0), r"\operatorname{rk}_x", pos="left", size="footnotesize")
