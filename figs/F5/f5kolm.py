"""Shared code of the F5 Chapter 12 figures: Python mirrors of examples/F5/kolm. Each figure program asserts the
numbers that it draws, and kolm_test.go asserts the same numbers in Go."""
import hashlib
import zlib

from f5kit import PAL, BLANK, halted, program_of, start, step


# ---------------------------------------------------------------------------------------------- strings and codes
def str_of(n):
    """The binary string with the number n: the binary digits of n + 1 without the leading 1 (Str in kolm.go)."""
    return bin(n + 1)[3:]


def num(x):
    """The number of the binary string x, the inverse of str_of (Num in kolm.go)."""
    return int("1" + x, 2) - 1


def code(s):
    """The self-delimiting code 1^|s| 0 s of a string s (Code in kolm.go)."""
    return "1" * len(s) + "0" + s


def decode_code(p):
    """(s, rest) when p starts with a code of s, else None."""
    k = 0
    while k < len(p) and p[k] == "1":
        k += 1
    if k == len(p) or len(p) < 2 * k + 1:
        return None
    return p[k + 1:2 * k + 1], p[2 * k + 1:]


# ---------------------------------------------------------------------------------------------- the language D
def run_d(p):
    """The machine D of the text: 1u prints u, and 0 code(s) u prints u repeated num(s) times. None if undefined."""
    if p == "":
        return None
    if p[0] == "1":
        return p[1:]
    r = decode_code(p[1:])
    if r is None:
        return None
    s, u = r
    return u * num(s)


def describe_d(x):
    """The shortest D-program for x, with the first one found on a tie (DescribeD in kolm.go)."""
    best = "1" + x
    n = len(x)
    for d in range(1, n + 1):
        if n % d == 0 and x[:d] * (n // d) == x:
            p = "0" + code(str_of(n // d)) + x[:d]
            if len(p) < len(best):
                best = p
    return best


def c_d(x):
    return len(describe_d(x))


# ---------------------------------------------------------------------------------------------- three strings
def pattern(n):
    return ("01" * n)[:n]


def pi_bits(n):
    """The first n binary digits of pi, from the 11 of the integer part on (PiBits in kolm.go), by Machin's formula."""
    g = 64
    one = 1 << (n + g)

    def arctan_inv(x):
        s, t, k, sign = 0, one // x, 1, 1
        while t:
            s += sign * (t // k)
            t //= x * x
            k += 2
            sign = -sign
        return s

    p = 16 * arctan_inv(5) - 4 * arctan_inv(239)
    v = p >> (g + 2)
    b = bin(v)[2:]
    assert len(b) == n
    return b


def flips(n):
    """n bits that stand in for coin flips: the bits of SHA-256 of "coin0", "coin1", ... in turn (Flips in kolm.go)."""
    bits, i = "", 0
    while len(bits) < n:
        h = hashlib.sha256(f"coin{i}".encode()).digest()
        bits += "".join(f"{b:08b}" for b in h)
        i += 1
    return bits[:n]


# ---------------------------------------------------------------------------------------------- Omega of V
def weight_exp(e):
    """The length of the program code(str_of(e)) of V for P_e, so its weight is 2 to minus this."""
    return 2 * len(str_of(e)) + 1


def halt_time(e, limit):
    """The number of steps after which P_e halts on the empty input, or None if it runs past limit steps."""
    prog = program_of(e)
    c = start(prog)
    for t in range(limit + 1):
        if halted(prog, c):
            return t
        c = step(prog, c)
    return None


def omega_stages(stages):
    """The lower approximations Omega_{V, s} for s = 0, ..., stages: the sum of 2^-(2|str(e)| + 1) over the e < s whose
    program P_e halts within s steps on the empty input (OmegaStages in omega.go), as exact fractions."""
    from fractions import Fraction
    enter = {}
    for e in range(stages):
        t = halt_time(e, stages)
        if t is not None:
            enter[e] = max(e + 1, t)
    out, total = [], Fraction(0)
    for s in range(stages + 1):
        total += sum((Fraction(1, 2 ** weight_exp(e)) for e, t in enter.items() if t == s), Fraction(0))
        out.append(total)
    return out


# ---------------------------------------------------------------------------------------------- crossing sequences
def crossings(delta, w, start_state="q0", limit=10 ** 6):
    """The crossing sequences of the run on w: for each boundary b, between the cells b - 1 and b, the states that the
    machine enters as its head crosses b, in order; also the number of steps and the head positions (Crossings in
    crossing.go)."""
    tape = {i: ch for i, ch in enumerate(w)}
    q, h, t = start_state, 0, 0
    seqs, heads = {}, [0]
    while (q, tape.get(h, BLANK)) in delta and t < limit:
        b, d, q = delta[(q, tape.get(h, BLANK))]
        tape[h] = b
        bnd = h + 1 if d == 1 else h
        seqs.setdefault(bnd, []).append(q)
        h += d
        t += 1
        heads.append(h)
    return seqs, t, heads


def pal_word(x, n):
    """The palindrome x 0^(2n) x reversed, of length 4n when |x| = n."""
    return x + "0" * (2 * len(x)) + x[::-1]
