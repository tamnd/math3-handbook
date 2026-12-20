"""Shared code of the F5 Chapter 13 figures: Python mirrors of examples/F5/dioph. Each figure program asserts the
numbers that it draws, and dioph_test.go asserts the same numbers in Go."""

# The papers of the time line, with the year of each result: hilbert1902b prints the address of 1900, and the year
# of every other result is the year in its key in refs.
EVENTS = [
    (1900, "hilbert1902b", r"\text{Hilbert's tenth problem}"),
    (1952, "robinson1952", r"\text{Robinson's hypothesis}"),
    (1953, "davis1953", r"\text{Davis: normal form}"),
    (1961, "davisputnamrobinson1961", r"\text{Davis, Putnam, Robinson}"),
    (1970, "matiyasevich1970", r"\text{Matiyasevich: } m = n^k"),
    (1976, "jones1976", r"\text{prime polynomial}"),
    (1984, "jonesmatiyasevich1984", r"\text{register proof}"),
]
assert all(y == int(key[-4:]) for y, key, _ in EVENTS[1:])
assert [y for y, _, _ in EVENTS] == sorted(y for y, _, _ in EVENTS)


def year(key):
    return next(y for y, k, _ in EVENTS if k == key)


# ---------------------------------------------------------------------------------------------- Pell sequences
def pell(a, n):
    """x_0(a), ..., x_n(a) and y_0(a), ..., y_n(a) for a >= 2, by the recurrences (PellBig in pell.go)."""
    x, y = [1, a], [0, 1]
    while len(x) <= n:
        x.append(2 * a * x[-1] - x[-2])
        y.append(2 * a * y[-1] - y[-2])
    return x[:n + 1], y[:n + 1]


def residues(a, q, k):
    """x_0(a), ..., x_{k-1}(a) modulo q (Residues in pell.go)."""
    x, _ = pell(a, k - 1)
    return [v % q for v in x]


def step_down(x, n, i):
    """The j with 0 <= j < 4n and x_j = x_i modulo x_n (StepDown in pell.go)."""
    return [j for j in range(4 * n) if (x[j] - x[i]) % x[n] == 0]


# ---------------------------------------------------------------------------------------------- bounded quantifier
def pack(t, w):
    """The moduli 1 + k t, the number c with 1 + c t their product, and the least e = w_k modulo 1 + k t, for
    k = 1, ..., len(w) (Pack in bounded.go)."""
    mods = [1 + k * t for k in range(1, len(w) + 1)]
    prod = 1
    for m in mods:
        prod *= m
    assert (prod - 1) % t == 0
    c = (prod - 1) // t
    e = next(e for e in range(prod) if all(e % m == v % m for m, v in zip(mods, w)))
    return mods, c, e


# ---------------------------------------------------------------------------------------------- register machines
# EvenNormal of dioph: 1 dec(1, 4), 2 dec(1, 2), 3 dec(2, 1), as (register, jump) pairs.
EVEN_NORMAL = [(1, 4), (1, 2), (2, 1)]


def trace(prog, x, limit):
    """The configurations (line, registers) of a run of a program of dec instructions on the input x in R_1, until
    the line n + 1 or the step limit. dec(r, k) takes 1 from R_r and goes on when R_r > 0, else jumps to k."""
    regs = [0, x, 0]
    line, out = 1, []
    while True:
        out.append((line, list(regs)))
        if line == len(prog) + 1 or len(out) > limit:
            return out
        r, k = prog[line - 1]
        if regs[r] > 0:
            regs[r] -= 1
            line += 1
        else:
            line = k


def base_k(n, x, s):
    """The least K with B/2 > n + 1 and B/2 > x + s for B = 2^K (Arithmetize in register.go)."""
    K = 1
    while 2 ** (K - 1) <= max(n + 1, x + s):
        K += 1
    return K


def number(digits, B):
    """The number with the digit digits[t] at the place B^t."""
    return sum(d * B ** t for t, d in enumerate(digits))
