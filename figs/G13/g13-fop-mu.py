"""G13, Chapter 12, fig:fop-mu. The scheme of the third roots of unity over the primes 2, 3, 5 and 7."""

from mhb.figlib import FULL, figure

PRIMES = [2, 3, 5, 7]


def fibre(p):
    """The factors of x^3 - 1 over F_p as pairs (degree, multiplicity), with the factor x - 1 first."""
    cof = [1, 1, 1]                                # x^2 + x + 1 = (x^3 - 1)/(x - 1)
    roots = [a for a in range(p) if (cof[0] + cof[1] * a + cof[2] * a * a) % p == 0]
    if not roots:
        return [(1, 1), (2, 1)]
    if roots == [1]:
        assert all((x - y) % p == 0 for x, y in zip(cof, (1, -2, 1), strict=True))       # x^2 + x + 1 = (x - 1)^2
        return [(1, 3)]
    assert len(roots) == 2 and 1 not in roots
    return [(1, 1), (1, 1), (1, 1)]


FIBRES = {p: fibre(p) for p in PRIMES}
assert FIBRES == {2: [(1, 1), (2, 1)], 3: [(1, 3)], 5: [(1, 1), (2, 1)], 7: [(1, 1)] * 3}
assert all(sum(d * m for d, m in f) == 3 for f in FIBRES.values())
HEIGHT = {1: [0.9], 2: [0.9, 2.3], 3: [0.9, 1.9, 2.7]}
STEP = 2.6
ALT = ("Four columns over the primes 2, 3, 5 and 7. Over 2 and 5 there is a dot of degree 1 and a ringed dot of degree 2. "
       "Over 3 there is one dot with two rings, of degree 1 and multiplicity 3. Over 7 there are three dots of "
       "degree 1. A horizontal line x = 1 goes through the lowest dot of each column.")


@figure("g13-fop-mu", size=(FULL, 2.2), alt=ALT)
def mu(c):
    c.segment((-0.8, 0), (3 * STEP + 1.4, 0), color="ink", width=1.2)
    c.label((3 * STEP + 1.4, 0), r"\operatorname{Spec}\mathbb{Z}", pos="right", gap=5)
    c.segment((-0.8, 0.9), (3 * STEP + 1.4, 0.9), color="accent", width=0.8)
    c.label((3 * STEP + 1.4, 0.9), "x = 1", pos="right", gap=5, color="accent", size="footnotesize")
    for k, p in enumerate(PRIMES):
        x = k * STEP
        c.point((x, 0), color="ink")
        c.label((x, 0), str(p), pos="below", gap=4)
        c.segment((x, 0.15), (x, 3.0), color="muted", width=0.4, dash="dashed")
        for (d, m), y in zip(FIBRES[p], HEIGHT[len(FIBRES[p])], strict=True):
            c.point((x, y), color="accent", r=2.6)
            for j in range(1, m if m > 1 else d):
                c.circle((x, y), 0.1 + 0.09 * j, color="accent", width=0.8)
            c.label((x + (0.18 if m * d > 1 else 0.05), y + 0.12), f"{d}" if m == 1 else rf"{d} \times {m}", pos="right",
                    gap=5, size="footnotesize")
