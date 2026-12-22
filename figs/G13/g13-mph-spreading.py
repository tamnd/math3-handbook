"""G13, Chapter 5, fig:mph-spreading. The fibres of Spec Z[x]/(x^3 - 2) over some primes and over the generic point.

The program finds the roots of x^3 - 2 modulo p with their multiplicities. A part of degree 2 or 3 without a root is irreducible.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = (2, 3, 5, 7, 11, 13, 31)


def fibre(p):
    """The list of the pairs (degree of the residue field, multiplicity)."""
    roots = [r for r in range(p) if (r**3 - 2) % p == 0]
    out = []
    for r in roots:                                  # x^3 - 2 = (x - r)^3 + 3r(x - r)^2 + 3r^2(x - r) modulo p
        out.append((1, 3 if 3 * r % p == 0 else 1 if 3 * r * r % p else 2))
    left = 3 - sum(m for _, m in out)
    return out + ([(left, 1)] if left else [])


FIBRES = {p: fibre(p) for p in PRIMES}
assert FIBRES == {2: [(1, 3)], 3: [(1, 3)], 5: [(1, 1), (2, 1)], 7: [(3, 1)], 11: [(1, 1), (2, 1)], 13: [(3, 1)], 31: [(1, 1)] * 3}

D, PAD, LOW, W = 0.6, 0.26, -0.95, 1.25
ALT = ("A horizontal line with the primes 2, 3, 5, 7, 11, 13 and 31, and at the right end, after a gap, the generic point. Above 2 and "
       "3 there is one point with a disc and the number 3. Above 5 and 11 there is one dot and a frame with two dots. Above 7 and "
       "13 there is a frame with three dots. Above 31 there are three dots. Above the generic point there is a frame with three dots.")


def column(c, x, parts, bad=False):
    c.segment((x, LOW), (x, 2 * D + 0.35), color="light", width=0.5, dash="dashed", layer=0)
    y = 0.0
    for e, m in parts:
        if m > 1:
            c.circle((x, D), 0.36, color="accent", width=0.6, fill=tint("accent", 0.7))
            c.point((x, D), color="ink", r=2.0)
            c.label((x + 0.3, D + 0.3), str(m), pos="above right", size="scriptsize", gap=1, color="accent")
            return
        if e > 1:
            y1 = y + (e - 1) * D
            c.path([(x - PAD, y - PAD), (x + PAD, y - PAD), (x + PAD, y1 + PAD), (x - PAD, y1 + PAD)], color="muted", width=0.7,
                   closed=True, fill=tint("accent", 0.88), layer=1)
        for j in range(e):
            c.point((x, y + D * j), color="ink", r=2.0)
        y += e * D


@figure("g13-mph-spreading", size=(FULL, 1.9), alt=ALT)
def spreading(c):
    end = W * len(PRIMES)
    c.segment((-0.6, LOW), (end - 0.55, LOW), color="ink", width=1.0)
    c.segment((end - 0.55, LOW), (end + 1.0, LOW), color="ink", width=1.0, dash="dotted")
    for i, p in enumerate(PRIMES):
        column(c, W * i, FIBRES[p])
        c.point((W * i, LOW), color="ink", r=1.8)
        c.label((W * i, LOW), str(p), pos="below", size="footnotesize", gap=6)
    column(c, end + 1.0, [(3, 1)])
    c.point((end + 1.0, LOW), color="ink", hollow=True, r=2.6)
    c.label((end + 1.0, LOW), r"\eta", pos="below", size="footnotesize", gap=6)
    c.label((-0.6, LOW), r"\operatorname{Spec}\mathbb{Z}", pos="left", size="footnotesize", gap=5)
    c.label((-0.6, D), "X", pos="left", gap=16)
