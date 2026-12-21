"""Shared code of the F5 Chapter 14 figures: Python mirrors of examples/F5/time. Each figure program asserts the
numbers that it draws, and time_test.go asserts the same numbers in Go."""

from f5kit import BLANK, tm


# ---------------------------------------------------------------------------------------------- register programs
def ell(x):
    """The binary length of x, with ell(0) = 0."""
    return x.bit_length()


# Square of ram.go: inc(2), inc(2), dec(1, 6), mul(2, 2, 2), dec(3, 3), add(0, 2, 3), halt.
SQUARE = [("inc", 2), ("inc", 2), ("dec", 1, 6), ("mul", 2, 2, 2), ("dec", 3, 3), ("add", 0, 2, 3), ("halt",)]


def run_ram(prog, *xs, limit=10 ** 6):
    """Run a register program with arithmetic on xs in R_1, R_2, ... (Run in ram.go). Returns R_0, the unit cost
    and the logarithmic cost: each instruction other than halt costs 1 plus the binary length of each register
    that it names, with repetition, before the instruction."""
    r = {i + 1: x for i, x in enumerate(xs)}
    pc, unit, log = 1, 0, 0
    while 1 <= pc <= len(prog) and prog[pc - 1][0] != "halt":
        assert unit < limit
        op, *a = prog[pc - 1]
        names = a[:1] if op in ("inc", "dec") else a
        unit += 1
        log += 1 + sum(ell(r.get(i, 0)) for i in names)
        pc += 1
        if op == "inc":
            r[a[0]] = r.get(a[0], 0) + 1
        elif op == "dec":
            if r.get(a[0], 0) > 0:
                r[a[0]] -= 1
            else:
                pc = a[1]
        elif op == "add":
            r[a[0]] = r.get(a[1], 0) + r.get(a[2], 0)
        elif op == "mul":
            r[a[0]] = r.get(a[1], 0) * r.get(a[2], 0)
    return r.get(0, 0), unit, log


# ---------------------------------------------------------------------------------------------- the bounded tableau
# Parity of tableau.go, a one-way machine: E and O count the 1s modulo 2; at a blank, E moves on and O halts in H.
PARITY = tm("E 0 0 R E", "E 1 1 R O", "O 0 0 R O", "O 1 1 R E", "E _ _ R E", "O _ _ L H")
PARITY_STATES = ("E", "O", "H")
PARITY_SYMBOLS = ("0", "1", BLANK)


def rows(delta, start, w, T):
    """The rows R_0, ..., R_T of cell symbols on the cells 0, ..., T: a cell symbol is (None, a) without the head
    and (p, a) with the head in the state p. After a halt the rows repeat."""
    tape, q, h = dict(enumerate(w)), start, 0
    out = []
    for t in range(T + 1):
        out.append([(q if x == h else None, tape.get(x, BLANK)) for x in range(T + 1)])
        a = tape.get(h, BLANK)
        if (q, a) in delta:
            b, d, q = delta[(q, a)]
            tape[h] = b
            h = max(h + d, 0)
    return out


def local_rule(delta, l, c, r, at_zero):
    """The local rule f of Section 14.5 for a window with at most one head; l is None at cell 0, r None at T."""
    p, a = c
    if p is not None:
        if (p, a) not in delta:
            return c
        b, d, p2 = delta[(p, a)]
        return (p2, b) if (d < 0 and at_zero) else (None, b)
    if l is not None and l[0] is not None and (l[0], l[1]) in delta:
        b, d, p2 = delta[(l[0], l[1])]
        if d > 0:
            return (p2, a)
    if r is not None and r[0] is not None and (r[0], r[1]) in delta:
        b, d, p2 = delta[(r[0], r[1])]
        if d < 0:
            return (p2, a)
    return c


def next_row(delta, row):
    T = len(row) - 1
    return [local_rule(delta, row[x - 1] if x > 0 else None, row[x], row[x + 1] if x < T else None, x == 0)
            for x in range(T + 1)]


def cell_symbols(states, symbols):
    return [(None, a) for a in symbols] + [(p, a) for p in states for a in symbols]


def window_counts(states, symbols):
    """The clauses (a) of one cell, (c) of an inner cell and (c) of the cell 0 or T for one step, counted by
    listing the windows with at most one head."""
    cs = cell_symbols(states, symbols)
    s = len(cs)
    heads = lambda *w: sum(x[0] is not None for x in w)
    a = 1 + s * (s - 1) // 2
    inner = sum(1 for l in cs for c in cs for r in cs if heads(l, c, r) <= 1)
    edge = sum(1 for c in cs for r in cs if heads(c, r) <= 1)
    return a, inner, edge


def clause_count(g, q, T):
    """N of eq:pnp-tableau-count (Count in tableau.go)."""
    s = g * (q + 1)
    return ((T + 1) ** 2 * (1 + s * (s - 1) // 2) + (T + 1)
            + T * (2 * g * g * (1 + 2 * q) + (T - 1) * g ** 3 * (1 + 3 * q)) + 1)
