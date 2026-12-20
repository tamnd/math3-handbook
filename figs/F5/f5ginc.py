"""Shared code for the figures of F5, Chapter 9 (no figure here): the atoms B of the Sigma_1 formula of a register
program (alg:ginc-sigma-one), the run as one sequence with its beta code (alg:ginc-witness), and the race of
alg:ginc-rosser on the toy theory. Each follows the Go package examples/F5/arith, and the figures assert the numbers
that the text and the tests state.
"""

import math
import sys

from f5kit import halted, max_reg, program_of, start, step, trace


def halting(prog):
    """The halting numbers: the halts, n + 1 and the jump targets that are not instructions (Halting in Go)."""
    hs = [j + 1 for j, ins in enumerate(prog) if ins[0] == "halt"]
    for h in [len(prog) + 1] + [ins[2] for ins in prog if ins[0] == "dec"]:
        if not 1 <= h <= len(prog) and h not in hs:
            hs.append(h)
    return hs


def atoms(prog):
    """The number of atoms B in Init, in each step (None for a halt) and in Fin."""
    regs = max_reg(prog) + 1
    init = 1 + regs
    steps = []
    for ins in prog:
        if ins[0] == "halt":
            steps.append(None)
        else:
            effect = 3 if ins[0] == "inc" else 5
            steps.append(1 + effect + 2 * (regs - 1))
    fin = len(halting(prog)) + 1
    return init, steps, fin


def sequence(prog, *xs):
    """The run as one sequence: label, then registers, for each configuration."""
    return [v for l, regs in trace(prog, *xs) for v in (l, *regs)]


def find_beta(a):
    """c and d with beta(c, d, i) = a[i], by alg:inc-beta, as FindBeta of examples/F2/godel."""
    d = math.factorial(max(len(a) - 1, *a))
    c, m = 0, 1
    for i, x in enumerate(a):
        mod = (i + 1) * d + 1
        c += ((x - c) * pow(m, -1, mod) % mod) * m
        m *= mod
    assert all(c % ((i + 1) * d + 1) == x for i, x in enumerate(a))
    return c, d


def digits(n):
    """The number of decimal digits of n."""
    sys.set_int_max_str_digits(0)
    return len(str(n))


def toy(e, s):
    """The toy theory at the stage s: 1 if the run of P_e on e halts within s steps with output 0 (a proof), 0 if it
    halts with another output (a refutation), None otherwise."""
    prog, conf = program_of(e), start(program_of(e), e)
    for _ in range(s):
        if halted(prog, conf):
            break
        conf = step(prog, conf)
    if not halted(prog, conf):
        return None
    return 1 if conf[1][0] == 0 else 0


def race(e, limit):
    """(winner, stage) as Race in Go: 1 for a proof, 0 for a refutation, -1 when nothing comes before limit."""
    for s in range(limit):
        r = toy(e, s)
        if r is not None:
            return r, s
    return -1, limit
