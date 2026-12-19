"""A4, Chapter 6, fig:irrt-opening. A chart of the irreducibility tests, and where three polynomials get their answer.

Left: the four tests in order, a search for roots in degree 2 and 3, the reduction modulo small primes, Eisenstein's
criterion after a shift, and a complete search for factors. Right: the polynomials x^4 + 4, x^4 + 1 and x^5 - x - 1,
with a filled dot at the test that decides each one. The program checks each answer: x^4 + 4 has no rational root and
no irreducible reduction modulo the primes below 50, and it is the product (x^2 + 2x + 2)(x^2 - 2x + 2); x^4 + 1 has no
irreducible reduction, and (x + 1)^4 + 1 is an Eisenstein polynomial at 2; x^5 - x - 1 is irreducible modulo 5.
"""

from mhb.figlib import FULL, figure, tint


def mulz(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] += a * b
    return out


def trim(f):
    while len(f) > 1 and f[-1] == 0:
        f = f[:-1]
    return f


def modp(f, g, p):
    """The remainder of f by a monic g over F_p; polynomials are lists of coefficients from the constant up."""
    f = [a % p for a in f]
    while len(f) >= len(g):
        c = f[-1]
        s = len(f) - len(g)
        for i, b in enumerate(g):
            f[s + i] = (f[s + i] - c * b) % p
        f = f[:-1]
    return trim(f) if f else [0]


def all_monics(p, d):
    out = []
    for k in range(p ** d):
        f, x = [], k
        for _ in range(d):
            f.append(x % p)
            x //= p
        out.append(f + [1])
    return out


def irreducible_mod(f, p):
    n = len(f) - 1
    return all(modp(f, g, p) != [0] for d in range(1, n // 2 + 1) for g in all_monics(p, d))


def shift(f, a):
    out = [0]
    for c in reversed(f):
        out = mulz(out, [a, 1])
        out[0] += c
    return trim(out)


def eisenstein(f, p):
    return f[-1] % p != 0 and all(c % p == 0 for c in f[:-1]) and f[0] % (p * p) != 0


PRIMES = [p for p in range(2, 50) if all(p % q for q in range(2, p))]
X4P4, X4P1, X5 = [4, 0, 0, 0, 1], [1, 0, 0, 0, 1], [-1, -1, 0, 0, 0, 1]
assert all(sum(c * r ** i for i, c in enumerate(X4P4)) != 0 for r in (1, -1, 2, -2, 4, -4))
assert not any(irreducible_mod(X4P4, p) for p in PRIMES)
assert mulz([2, 2, 1], [2, -2, 1]) == X4P4
assert not any(irreducible_mod(X4P1, p) for p in PRIMES)
assert shift(X4P1, 1) == [2, 4, 6, 4, 1] and eisenstein(shift(X4P1, 1), 2)
assert irreducible_mod(X5, 5)

STEPS = ["roots, if $\\deg f \\leq 3$", "irreducible modulo a small $p$?", "Eisenstein after a shift?",
         "search for factors"]
SAMPLES = [("x^4 + 4", 3, "reducible"), ("x^4 + 1", 2, "irreducible"), ("x^5 - x - 1", 1, "irreducible")]

ALT = ("Two panels. Left: four rounded boxes from top to bottom, joined by arrows: roots if the degree is at most 3; "
       "irreducible modulo a small p; Eisenstein after a shift; search for factors. Right: three columns headed "
       "x^4 + 4, x^4 + 1 and x^5 - x - 1, with one row for each test. Each column has hollow dots for the tests that "
       "give no answer and a filled dot with the answer at the deciding test: x^4 + 4 at the search, reducible; "
       "x^4 + 1 at Eisenstein, irreducible; x^5 - x - 1 at the reduction modulo 5, irreducible.")

GAP = 0.9


@figure("a4-irrt-opening", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.25), share=True, alt=ALT)
def opening(a, b):
    for i, s in enumerate(STEPS):
        y = -i * GAP
        a.rounded_rect(0, y - 0.3, 3.5, y + 0.3, 0.12, color="ink", width=0.6, fill=tint("accent", 0.88))
        a.text((1.75, y), s, size="footnotesize")
        if i < 3:
            a.arrow((1.75, y - 0.3), (1.75, y - GAP + 0.3), width=0.6)
    for j, (name, k, answer) in enumerate(SAMPLES):
        x = 1.3 * j
        b.label((x, 0.6), name, size="footnotesize")
        for i in range(len(STEPS)):
            y = -i * GAP
            if i < k:
                b.point((x, y), hollow=True, color="muted", r=1.8)
            if i + 1 <= k:
                b.segment((x, y - 0.08), (x, y - GAP + 0.08), color="muted", width=0.5)
            if i == k:
                b.point((x, y), color="accent", r=2.6)
                b.text((x, y - 0.3), answer, size="scriptsize")
