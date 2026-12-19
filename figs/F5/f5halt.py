"""Shared code for the figures of F5, Chapter 6 (no figure here): halting with a certificate, the universal program
of alg:halt-universal, the transformer of alg:halt-smn, the dovetailing of alg:halt-dovetail and the Collatz map.

Each function follows the Go package examples/F5/univ, so that the figures and the tests of the package show the same
numbers.
"""

from f5kit import halted, parse, program_of, seq_code, start, step, unpair

HALTS_IF_EVEN = parse("""
1 dec(1, 4)
2 dec(1, 5)
3 dec(2, 1)
4 halt
5 dec(2, 5)
""")


def halts(prog, *xs, limit=10 ** 5):
    """True if the run halts, False if it meets a configuration twice (so it never halts). Fails on neither."""
    c, seen = start(prog, *xs), set()
    for _ in range(limit):
        if halted(prog, c):
            return True
        if c in seen:
            return False
        seen.add(c)
        c = step(prog, c)
    raise AssertionError(f"no answer within {limit} steps")


def steps(prog, *xs, limit=10 ** 6):
    """The number of steps of a run that halts within `limit` steps, else None."""
    c = start(prog, *xs)
    for t in range(limit + 1):
        if halted(prog, c):
            return t
        c = step(prog, c)
    return None


def number(ins):
    """The number of an instruction: halt is 0, inc(r) is 2r + 1, dec(r, k) is 2 pi(r, k) + 2."""
    from f5kit import pair
    op, *a = ins
    return 0 if op == "halt" else 2 * a[0] + 1 if op == "inc" else 2 * pair(*a) + 2


def code(prog):
    return seq_code(*(number(i) for i in prog))


PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]


def exponent(g, p):
    k = 0
    while g % p == 0:
        g, k = g // p, k + 1
    return k


def entry(e, l):
    """The l-th entry of the sequence with the code e, 0 when l = 0 or l is past the end."""
    a, z = [], e
    while z > 0:
        h, z = unpair(z - 1)
        a.append(h)
    return a[l - 1] if 1 <= l <= len(a) else 0


def universal_trace(e, *xs, limit=1000):
    """The rounds (l, c, G) of alg:halt-universal: G is taken before the instruction runs."""
    g = 1
    for i, x in enumerate(xs):
        g *= PRIMES[i + 1] ** x
    rows, l = [], 1
    while len(rows) < limit:
        c = entry(e, l)
        rows.append((l, c, g))
        if c == 0:
            return rows
        if c % 2 == 1:
            g, l = g * PRIMES[(c - 1) // 2], l + 1
            continue
        r, j = unpair((c - 2) // 2)
        if g % PRIMES[r] == 0:
            g, l = g // PRIMES[r], l + 1
        else:
            l = j
    return rows


def smn(prog, n, a):
    """The program of alg:halt-smn: prog with its first len(a) inputs fixed to a."""
    m = len(a)
    z = max(max((i[1] for i in prog if i[0] != "halt"), default=-1), m + n) + 1
    q = []
    for i in range(n, 0, -1):
        s = len(q) + 1
        q += [("dec", i, s + 3), ("inc", i + m), ("dec", z, s)]
    for j, aj in enumerate(a):
        q += [("inc", j + 1)] * aj
    h = len(q)
    for ins in prog:
        if ins[0] == "dec" and ins[2] >= 1:
            ins = ("dec", ins[1], ins[2] + h)
        q.append(ins)
    return q


def dovetail(run, stages):
    """alg:halt-dovetail: run(x, b) gives the steps if the run on x halts within b steps, else None.
    Returns the finds (x, steps, stage) and the visited cells (x, budget)."""
    out, seen, cells = [], set(), []
    for s in range(stages + 1):
        for x in range(s + 1):
            if x in seen:
                continue
            cells.append((x, s - x))
            t = run(x, s - x)
            if t is not None:
                seen.add(x)
                out.append((x, t, s))
    return out, cells


def collatz(n):
    """(steps, peak) of the Collatz map from n down to 1."""
    t, peak = 0, n
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        peak, t = max(peak, n), t + 1
    return t, peak


__all__ = ["HALTS_IF_EVEN", "halts", "steps", "number", "code", "PRIMES", "exponent", "entry", "universal_trace",
           "smn", "dovetail", "collatz", "program_of"]
