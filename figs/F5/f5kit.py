"""Shared code for the figures of F5 (no figure here): the register machine of Chapter 1, the programs of the chapter
as the text prints them, the pairing of F1 and the numbering of programs, and a table drawn cell by cell.

The machine follows alg:rgm-run of the Go package examples/F5/regm, and the programs are those of the package. The
figures check the numbers they show (steps, values, codes) against the numbers the text states.
"""

import re

from mhb.figlib import style, tint


# ---------------------------------------------------------------------------------------------- register machines
def parse(src):
    """A program from lines "inc(r)", "dec(r, k)" or "halt", each with its number first."""
    prog = []
    for line in src.strip().splitlines():
        f = re.findall(r"[a-z]+|\d+", line)
        assert int(f[0]) == len(prog) + 1, line
        op, args = f[1], [int(a) for a in f[2:]]
        assert (op, len(args)) in (("inc", 1), ("dec", 2), ("halt", 0)), line
        prog.append((op, *args))
    return prog


def show(ins):
    """The text of an instruction, as in the book: inc(1), dec(2, 7), halt."""
    op, *a = ins
    return f"{op}({', '.join(map(str, a))})" if a else op


def max_reg(prog):
    return max((i[1] for i in prog if i[0] != "halt"), default=-1)


def start(prog, *xs):
    regs = [0] * (max(max_reg(prog), len(xs)) + 1)
    regs[1:len(xs) + 1] = xs
    return (1, tuple(regs))


def halted(prog, conf):
    l = conf[0]
    return not 1 <= l <= len(prog) or prog[l - 1][0] == "halt"


def step(prog, conf):
    """One step from a configuration (l, registers) that is not halting."""
    l, regs = conf
    op, r, *k = prog[l - 1]
    regs = list(regs)
    if op == "inc":
        regs[r] += 1
        return (l + 1, tuple(regs))
    if regs[r] > 0:
        regs[r] -= 1
        return (l + 1, tuple(regs))
    return (k[0], tuple(regs))


def trace(prog, *xs, limit=10 ** 6):
    """The configurations c_0, c_1, ... of the run, up to a halting configuration or `limit` steps."""
    c = start(prog, *xs)
    out = [c]
    while not halted(prog, c) and len(out) <= limit:
        c = step(prog, c)
        out.append(c)
    return out


def run(prog, *xs, limit=10 ** 6):
    """(halted, steps, R0) of the run."""
    tr = trace(prog, *xs, limit=limit)
    return halted(prog, tr[-1]), len(tr) - 1, tr[-1][1][0]


ADD = parse("""
1 dec(1, 4)
2 inc(0)
3 dec(3, 1)
4 dec(2, 7)
5 inc(0)
6 dec(3, 4)
7 halt
""")

MULT = parse("""
1 dec(1, 9)
2 dec(2, 6)
3 inc(0)
4 inc(3)
5 dec(4, 2)
6 dec(3, 1)
7 inc(2)
8 dec(4, 6)
9 halt
""")

DIV = parse("""
1 dec(2, 5)
2 dec(1, 9)
3 inc(3)
4 dec(4, 1)
5 inc(0)
6 dec(3, 1)
7 inc(2)
8 dec(4, 6)
9 halt
""")

PING_PONG = parse("""
1 dec(1, 4)
2 inc(2)
3 dec(3, 1)
4 dec(2, 1)
5 inc(1)
6 dec(3, 4)
""")

UNPAIR = parse("""
1 dec(1, 9)
2 dec(0, 5)
3 inc(2)
4 dec(3, 1)
5 inc(2)
6 dec(2, 1)
7 inc(0)
8 dec(3, 6)
9 halt
""")


# ---------------------------------------------------------------------------------------------- codes
def T(d):
    return d * (d + 1) // 2


def pair(m, n):
    """The pairing of F1: pi(m, n) = T(m + n) + n."""
    return T(m + n) + n


def unpair(z):
    d = 0
    while T(d + 1) <= z:
        d += 1
    n = z - T(d)
    return d - n, n


def seq_code(*a):
    """The code by iterated pairing: 0 for the empty sequence, 1 + pi(a1, code(a2, ...)) otherwise."""
    c = 0
    for x in reversed(a):
        c = 1 + pair(x, c)
    return c


def seq_decode(z):
    a = []
    while z > 0:
        h, z = unpair(z - 1)
        a.append(h)
    return a


def instr_of(c):
    """The instruction with the number c: halt is 0, inc(r) is 2r + 1, dec(r, k) is 2 pi(r, k) + 2."""
    if c == 0:
        return ("halt",)
    if c % 2 == 1:
        return ("inc", (c - 1) // 2)
    return ("dec", *unpair((c - 2) // 2))


def program_of(e):
    """The program P_e with the number e."""
    return [instr_of(c) for c in seq_decode(e)]


# ---------------------------------------------------------------------------------------------- drawing
def table(c, x0, y_top, col_w, row_h, rows, shade=None, bold_first_col=True, size="footnotesize"):
    """A table drawn cell by cell from the top left corner (x0, y_top). rows is a list of lists of strings (math).
    shade(i, j) gives a fill for the cell in row i and column j, or None. Returns the right and bottom edges."""
    ncols = max(len(r) for r in rows)
    widths = col_w if isinstance(col_w, (list, tuple)) else [col_w] * ncols
    xs = [x0]
    for w in widths:
        xs.append(xs[-1] + w)
    y_bot = y_top - row_h * len(rows)
    for i, row in enumerate(rows):
        y1 = y_top - row_h * i
        for j, cell in enumerate(row):
            fill = shade(i, j) if shade else None
            if fill:
                c.path([(xs[j], y1), (xs[j + 1], y1), (xs[j + 1], y1 - row_h), (xs[j], y1 - row_h)], closed=True,
                       color=None, fill=fill)
            if cell != "":
                c.label(((xs[j] + xs[j + 1]) / 2, y1 - row_h / 2), cell, pos="center", size=size,
                        color="accent" if (j == 0 and bold_first_col) else "ink")
    for i in range(len(rows) + 1):
        c.path([(xs[0], y_top - row_h * i), (xs[-1], y_top - row_h * i)], color="light", width=style.CTRL)
    c.path([(xs[1], y_top), (xs[1], y_bot)], color="muted", width=style.CTRL)
    return xs[-1], y_bot


def box(c, x0, y0, x1, y1, text, accent=False, size="small", math=False):
    """A rounded box with words (or math) in the middle."""
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else "white")
    c.label(((x0 + x1) / 2, (y0 + y1) / 2), text, pos="center", size=size, math=math)
