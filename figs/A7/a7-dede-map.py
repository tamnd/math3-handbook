"""A7, Chapter 10, fig:dede-map. How the results of the chapter depend on one another.

Top row: valuation ring, DVR, Dedekind domain. Below: invertible ideals, unique factorization of ideals, class group,
torsion-free modules. The program tests the chain on Z, a Dedekind domain: the exponents at the primes below 50 of the
integers below 200 determine them (unique factorization), and m divides n exactly when no exponent of m is larger.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(2, 200) if all(p % q for q in range(2, p))]


def exponents(n):
    out = []
    for p in PRIMES:
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        out.append(k)
    return tuple(out)


TABLE = {n: exponents(n) for n in range(1, 200)}
assert len(set(TABLE.values())) == len(TABLE)
assert all((n % m == 0) == all(a <= b for a, b in zip(TABLE[m], TABLE[n])) for m in range(1, 60) for n in range(1, 60))

ALT = ("Seven rounded boxes. Top row, with arrows from left to right: valuation ring, DVR, Dedekind domain. The first "
       "arrow is marked Noetherian, not a field, the second marked Noetherian, at every nonzero prime. An arrow both ways runs "
       "from Dedekind domain down to: nonzero ideals are invertible. In the lower row arrows run from right to left: "
       "invertible ideals, unique factorization, class group, torsion-free modules.")

COL = "accent"
TOP, LOW, H = 1.55, 0.0, 0.56
BOX = {"val": (0.9, TOP, 1.75, ["valuation ring"]), "dvr": (4.0, TOP, 1.2, ["DVR"]),
       "ded": (7.9, TOP, 1.9, ["Dedekind domain"]), "inv": (7.9, LOW, 1.9, ["nonzero ideals", "are invertible"]),
       "fac": (5.4, LOW, 1.9, ["unique factorization", "of ideals"]), "cl": (3.05, LOW, 1.5, ["class group"]),
       "mod": (0.9, LOW, 1.75, ["torsion-free", "modules"])}


@figure("a7-dede-map", size=(FULL, 1.6), alt=ALT)
def chapter_map(c):
    for x, y, w, lines in BOX.values():
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.1, color=tint(COL, 0.35), width=0.7)
        for k, words in enumerate(lines):
            c.text((x, y + (0.11 - 0.22 * k if len(lines) == 2 else 0)), words, pos="center", size="footnotesize")

    def across(a, b, words=None):
        (x, y, w, _), (u, _, z, _) = BOX[a], BOX[b]
        s = 1 if u > x else -1
        p, q = x + s * (w / 2 + 0.05), u - s * (z / 2 + 0.05)
        c.arrow((p, y), (q, y), color=COL, width=0.8)
        for k, line in enumerate(words or []):
            c.text(((p + q) / 2, y + 0.16 - 0.32 * k), line, pos="center", size="scriptsize", color="muted")

    across("val", "dvr", ["Noetherian,", "not a field"])
    across("dvr", "ded", ["Noetherian, at", "every nonzero prime"])
    c.arrow((7.9, TOP - H / 2 - 0.05), (7.9, LOW + H / 2 + 0.05), color=COL, width=0.8, both=True)
    across("inv", "fac")
    across("fac", "cl")
    across("cl", "mod")
