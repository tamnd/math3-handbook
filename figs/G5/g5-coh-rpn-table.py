"""G5, Chapter 9, fig:coh-rpn-table. The cohomology of RP^n with coefficients in Z and in Z/2.

Two grids with the rows n = 1, ..., 6 (n = 1 at the top) and the columns k = 0, ..., 6. The program computes each
group twice. First from the cellular cochain complex: C^k = Z for 0 <= k <= n, and the coboundary C^k -> C^(k+1) is
the dual of d_(k+1) = 1 + (-1)^(k+1), so it is 0 or 2. Second from the universal coefficient theorem, with the
homology H_0 = Z, H_k = Z/2 for odd k < n, H_n = Z for odd n, and 0 otherwise. Mod 2 every coboundary is 0. A cell
with a nonzero group is shaded; a cell with k > n is left empty.
"""

from mhb.figlib import FULL, figure, tint

N = 6


def d(k):
    """The cellular boundary C_k -> C_(k-1) of RP^n, a multiplication."""
    return 1 + (-1) ** k


def cohomology(n, k, p=0):
    """H^k of the cochain complex Z -> Z -> ... (mod p when p > 0), as 'Z', 'Z/m' or '0'."""
    if k > n:
        return None
    out = d(k + 1) if k < n else 0          # the coboundary C^k -> C^(k+1)
    inc = d(k) if k > 0 else 0              # the coboundary C^(k-1) -> C^k
    if p:
        out, inc = out % p, inc % p
        return "0" if out else ("Z/2" if inc == 0 else "0")
    if out != 0:
        return "0"
    return "Z" if inc == 0 else f"Z/{abs(inc)}"


def homology(n, k):
    if k == 0:
        return "Z"
    if k == n and n % 2 == 1:
        return "Z"
    if 0 < k < n and k % 2 == 1:
        return "Z/2"
    return "0"


def uct(n, k):
    if k > n:
        return None
    hom = "Z" if homology(n, k) == "Z" else "0"
    ext = "Z/2" if k >= 1 and homology(n, k - 1) == "Z/2" else "0"
    assert hom == "0" or ext == "0"
    return hom if hom != "0" else ext


for n in range(1, N + 1):
    for k in range(N + 1):
        assert cohomology(n, k) == uct(n, k), (n, k)
        assert cohomology(n, k, 2) == (None if k > n else "Z/2"), (n, k)
assert [cohomology(5, k) for k in range(6)] == ["Z", "0", "Z/2", "0", "Z/2", "Z"]
assert [cohomology(4, k) for k in range(5)] == ["Z", "0", "Z/2", "0", "Z/2"]

TEX = {"Z": "\\mathbb{Z}", "Z/2": "\\mathbb{Z}/2", "0": "0"}

ALT = ("Two tables with the rows n from 1 to 6 and the columns k from 0 to 6, the cells above the diagonal k > n "
       "left empty. In the first, for integer coefficients, column 0 holds Z, the even columns from 2 hold Z/2 up "
       "to the row n, the odd columns hold 0, and the last cell of an odd row holds Z. In the second, for Z/2 "
       "coefficients, every cell with k at most n holds Z/2.")


def table(c, p):
    for n in range(1, N + 1):
        y = N - n
        c.label((-0.55, y + 0.5), str(n), pos="center", size="footnotesize")
        for k in range(N + 1):
            g = cohomology(n, k, p)
            if g is None:
                continue
            fill = tint("accent", 0.6 if g == "Z" else 0.82) if g != "0" else None
            c.polygon([(k, y), (k + 1, y), (k + 1, y + 1), (k, y + 1)], fill=fill, color="muted", width=0.4)
            c.label((k + 0.5, y + 0.5), TEX[g], pos="center", size="scriptsize",
                    color="muted" if g == "0" else "ink")
    for k in range(N + 1):
        c.label((k + 0.5, N + 0.1), str(k), pos="above", size="footnotesize", gap=1)
    c.label((-0.55, N + 0.1), "n \\backslash k", pos="above", size="scriptsize", gap=1)
    c.view(-1.0, N + 1.05, -0.1, N + 0.75)


@figure("g5-coh-rpn-table", size=(FULL, 2.55), panels=2, alt=ALT)
def plot(a, b):
    table(a, 0)
    table(b, 2)
