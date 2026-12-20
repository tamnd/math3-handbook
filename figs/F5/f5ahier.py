"""Shared code for the figures of F5 Chapter 10 (no figure here): the level of a prefix, oracle programs, and the
guesses of the limit lemma.

The code follows the Go package examples/F5/hier: Classify in classify.go, Run and NextIn in oracle.go, GuessK,
Length and GuessTot in limit.go. The register machine is the one of f5kit.
"""

from f5kit import halted, run, start, step


# ---------------------------------------------------------------------------------------------- levels
def classify(prefix):
    """The level of a prefix written with E for an unbounded exists and A for an unbounded for all, as alg:ahier-
    classify reads it: ("Sigma", n) or ("Pi", n) with n the number of blocks, or ("Delta", 0) for no quantifier."""
    if not prefix:
        return ("Delta", 0)
    n = 1 + sum(1 for a, b in zip(prefix, prefix[1:]) if a != b)
    return ("Sigma" if prefix[0] == "E" else "Pi", n)


def blocks(prefix):
    """The blocks of like quantifiers of a prefix, as lists of positions."""
    out = []
    for i, q in enumerate(prefix):
        if i and q == prefix[i - 1]:
            out[-1].append(i)
        else:
            out.append([i])
    return out


# ---------------------------------------------------------------------------------------------- oracle programs
def run_oracle(prog, oracle, *xs, limit=10 ** 6):
    """(halted, steps, R0, questions) of the run of an oracle program; an ask counts as one step, as in Run of
    oracle.go. The questions are pairs (x, answer)."""
    regs = [0] * (max([i[1] for i in prog if i[0] != "halt"] + [len(xs)]) + 1)
    regs[1:len(xs) + 1] = xs
    l, t, qs = 1, 0, []
    while True:
        if not 1 <= l <= len(prog) or prog[l - 1][0] == "halt":
            return True, t, regs[0], qs
        if t == limit:
            return False, t, regs[0], qs
        op, r, *k = prog[l - 1]
        if op == "ask":
            ans = oracle(regs[r])
            qs.append((regs[r], ans))
            l = l + 1 if ans else k[0]
        elif op == "inc":
            regs[r] += 1
            l += 1
        elif regs[r] > 0:
            regs[r] -= 1
            l += 1
        else:
            l = k[0]
        t += 1


NEXT_IN = [("ask", 1, 5), ("dec", 1, 7), ("inc", 0), ("dec", 2, 2), ("inc", 1), ("dec", 2, 1)]


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


# ---------------------------------------------------------------------------------------------- guesses
def guess_k(prog, e, s):
    """GuessK: 1 if the program halts on e within s steps."""
    return 1 if run(prog, e, limit=s)[0] else 0


def length(prog, s):
    """Length: the largest n <= s such that the program halts within s steps on each input below n."""
    n = 0
    while n < s and run(prog, n, limit=s)[0]:
        n += 1
    return n


def guess_tot(prog, s):
    """GuessTot: 1 at an expansionary stage s >= 1, where the length grows."""
    return 1 if s > 0 and length(prog, s) > length(prog, s - 1) else 0


def changes(g, s):
    """The number of t in 1..s with g(t) != g(t - 1)."""
    return sum(1 for t in range(1, s + 1) if g(t) != g(t - 1))


def loops(prog, *xs, limit=1000):
    """The run comes back to a configuration it had, so it never halts."""
    c, seen = start(prog, *xs), set()
    for _ in range(limit):
        if halted(prog, c):
            return False
        if c in seen:
            return True
        seen.add(c)
        c = step(prog, c)
    return False
