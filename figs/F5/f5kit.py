"""Shared code for the figures of F5 (no figure here): the register machine of Chapter 1, the programs of the chapter
as the text prints them, the pairing of F1 and the numbering of programs, and a table drawn cell by cell.

The machine follows alg:rgm-run of the Go package examples/F5/regm, and the programs are those of the package. The
figures check the numbers they show (steps, values, codes) against the numbers the text states.
"""

import math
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
    d = (math.isqrt(8 * z + 1) - 1) // 2          # the largest d with T(d) <= z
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


# ---------------------------------------------------------------------------------------------- Turing machines
BLANK = "_"


def tm(*rows):
    """A Turing machine from rows "q a b D p" (in state q reading a: write b, move D, go to p), as in the Go package
    examples/F5/tm. The machine halts where it has no row."""
    delta = {}
    for row in rows:
        q, a, b, d, p = row.split()
        assert (q, a) not in delta and d in "LR", row
        delta[(q, a)] = (b, 1 if d == "R" else -1, p)
    return delta


def tm_run(delta, start, w, limit=10 ** 5):
    """The configurations of the run on w: (state, tape as a dict position -> symbol, head), the first included."""
    tape = {i: ch for i, ch in enumerate(w)}
    q, h = start, 0
    out = [(q, dict(tape), h)]
    while (q, tape.get(h, BLANK)) in delta and len(out) <= limit:
        b, d, q = delta[(q, tape.get(h, BLANK))]
        tape[h] = b
        h += d
        out.append((q, dict(tape), h))
    return out


def tm_halted(delta, conf):
    q, tape, h = conf
    return (q, tape.get(h, BLANK)) not in delta


def tm_span(confs):
    """The least and the greatest position that a run visits or writes."""
    lo = min(min([h for _, _, h in confs]), min((p for _, t, _ in confs for p in t), default=0))
    hi = max(max([h for _, _, h in confs]), max((p for _, t, _ in confs for p in t), default=0))
    return lo, hi


def tm_uqv(conf):
    """The configuration as u q v, with the blanks at both ends dropped, as in the Go package."""
    q, tape, h = conf
    filled = [p for p, ch in tape.items() if ch != BLANK]
    lo = min(filled + [h])
    hi = max(filled + [h])
    u = "".join(tape.get(p, BLANK) for p in range(lo, h))
    v = "".join(tape.get(p, BLANK) for p in range(h, hi + 1))
    return (u + " " if u else "") + q + " " + v


def tm_output(conf):
    """The word from the head to the first blank, and whether every other cell is blank."""
    q, tape, h = conf
    p = h
    while tape.get(p, BLANK) != BLANK:
        p += 1
    out = "".join(tape[i] for i in range(h, p))
    clean = all(ch == BLANK or h <= i < p for i, ch in tape.items())
    return out, clean


SUCC = tm(
    "right 0 0 R right", "right 1 1 R right", "right _ _ L carry",
    "carry 1 0 L carry", "carry 0 1 L back", "carry _ 1 L back",
    "back 0 0 L back", "back 1 1 L back", "back _ _ R h",
)

COPY = tm(
    "q0 0 X R c0", "q0 1 Y R c1", "q0 _ _ L e",
    "c0 0 0 R c0", "c0 1 1 R c0", "c0 _ _ R d0", "d0 0 0 R d0", "d0 1 1 R d0", "d0 _ 0 L b",
    "c1 0 0 R c1", "c1 1 1 R c1", "c1 _ _ R d1", "d1 0 0 R d1", "d1 1 1 R d1", "d1 _ 1 L b",
    "b 0 0 L b", "b 1 1 L b", "b _ _ L a", "a 0 0 L a", "a 1 1 L a", "a X 0 R q0", "a Y 1 R q0",
    "e 0 0 L e", "e 1 1 L e", "e _ _ R h",
)

PAL = tm(
    "q0 0 _ R r0", "q0 1 _ R r1", "q0 _ 1 L f",
    "r0 0 0 R r0", "r0 1 1 R r0", "r0 _ _ L t0",
    "r1 0 0 R r1", "r1 1 1 R r1", "r1 _ _ L t1",
    "t0 0 _ L b", "t0 1 _ L x", "t0 _ 1 L f",
    "t1 1 _ L b", "t1 0 _ L x", "t1 _ 1 L f",
    "b 0 0 L b", "b 1 1 L b", "b _ _ R q0",
    "x 0 _ L x", "x 1 _ L x", "x _ 0 L f",
    "f _ _ R h",
)

BB3 = tm(  # the champion with three states for Σ(3) = 6 found by alg:turm-busy-beaver; it halts after 14 steps
    "A _ 1 R B", "A 1 1 L H", "B _ _ R C", "B 1 1 R B", "C _ 1 L C", "C 1 1 L A",
)

BB3S = tm(  # the champion with three states for S(3) = 21 found by alg:turm-busy-beaver
    "A _ 1 R B", "A 1 _ L H", "B _ 1 L B", "B 1 _ R C", "C _ 1 L C", "C 1 1 L A",
)


def tape_row(c, x0, y, cells, cw, rh, head=None, size="footnotesize", fill_ones=False, blank_text=""):
    """One row of tape cells from the left edge x0, the top y: cells is a string of symbols, the cell with the
    index `head` is shaded and framed in the accent colour. With fill_ones, a cell holding 1 is filled grey."""
    for i, ch in enumerate(cells):
        x = x0 + i * cw
        fill = None
        if fill_ones and ch == "1":
            fill = tint("ink", 0.55)
        if i == head:
            fill = tint("accent", 0.6) if not (fill_ones and ch == "1") else tint("accent", 0.2)
        if fill:
            c.path([(x, y), (x + cw, y), (x + cw, y - rh), (x, y - rh)], closed=True, color=None, fill=fill)
        if not fill_ones:
            t = blank_text if ch == BLANK else ch
            if t:
                c.label((x + cw / 2, y - rh / 2), rf"\mathtt{{{t}}}", pos="center", size=size)
    for i in range(len(cells) + 1):
        c.path([(x0 + i * cw, y), (x0 + i * cw, y - rh)], color="light", width=style.CTRL)
    c.path([(x0, y), (x0 + len(cells) * cw, y)], color="light", width=style.CTRL)
    c.path([(x0, y - rh), (x0 + len(cells) * cw, y - rh)], color="light", width=style.CTRL)
    if head is not None:
        x = x0 + head * cw
        c.path([(x, y), (x + cw, y), (x + cw, y - rh), (x, y - rh)], closed=True, color="accent", width=0.6)


def spacetime(c, confs, x0, y_top, cw, rh, lo, hi, states=True, size="footnotesize", fill_ones=False, every=1,
              first=0):
    """The space-time diagram of a run: row t is the tape after t steps over the positions lo..hi, time going down,
    the cell under the head framed; the state is written on the right of each row. The rows are numbered from
    `first`."""
    for t, (q, tape, h) in enumerate(confs):
        if t % every and t != len(confs) - 1:
            continue
        r = t // every if every > 1 else t
        y = y_top - r * rh
        cells = "".join(tape.get(p, BLANK) for p in range(lo, hi + 1))
        tape_row(c, x0, y, cells, cw, rh, head=h - lo, size=size, fill_ones=fill_ones)
        c.label((x0 - 0.08, y - rh / 2), str(first + t), pos="left", size="scriptsize", color="muted")
        if states:
            c.label((x0 + (hi - lo + 1) * cw + 0.08, y - rh / 2), rf"\mathit{{{q}}}", pos="right", size="scriptsize")


# Machines with K tapes (thm:turm-multitape), after examples/F5/tm/multitape.go. A transition maps (q, the K
# symbols read) to (the K symbols written, the K moves in -1, 0, 1, the next state).

def pal_two_tapes():
    """Pal2 of multitape.go: copy the input to tape 2, rewind tape 1, compare forward with backward."""
    d = {}
    mv = {"L": -1, "R": 1, "S": 0}

    def add(q, r, w, m, p):
        d[(q, r)] = (w, tuple(mv[x] for x in m), p)
    allsym = "01" + BLANK
    for x in "01":
        add("copy", x + BLANK, x + x, "RR", "copy")
    add("copy", BLANK * 2, BLANK * 2, "LL", "rewind")
    for y in allsym:
        for x in "01":
            add("rewind", x + y, x + y, "LS", "rewind")
        add("rewind", BLANK + y, BLANK + y, "RS", "cmp")
    for x in "01":
        for y in allsym:
            add("cmp", x + y, BLANK + y, "RL" if x == y else "RS", "cmp" if x == y else "rej")
            add("rej", x + y, BLANK + y, "RS", "rej")
    for y in allsym:
        add("cmp", BLANK + y, "1" + y, "LS", "fin")
        add("rej", BLANK + y, "0" + y, "LS", "fin")
        add("fin", BLANK + y, BLANK + y, "RS", "h")
    return d


PAL2 = pal_two_tapes()


def multi_run(delta, k, start, w, limit=10 ** 6):
    """The run of a machine with k tapes on w (input on tape 1): (the last state, the tapes, the heads, steps)."""
    tapes = [dict(enumerate(w))] + [{} for _ in range(k - 1)]
    heads, q, t = [0] * k, start, 0
    while t < limit:
        r = "".join(tapes[i].get(heads[i], BLANK) for i in range(k))
        if (q, r) not in delta:
            break
        w2, m, q = delta[(q, r)]
        for i in range(k):
            tapes[i][heads[i]] = w2[i]
            heads[i] += m[i]
        t += 1
    return q, tapes, heads, t


def simulate_one_tape(delta, k, start, w, limit=10 ** 6):
    """The one-tape simulation of thm:turm-multitape, step for step as SimulateOneTape of multitape.go: the
    number of steps of the k tapes and of the one tape."""
    n = len(w)
    syms, marks = {}, {}

    def cell(p):
        if p not in syms:
            syms[p], marks[p] = [BLANK] * k, [False] * k
        return p
    pos, one = 0, 0

    def move(to):
        nonlocal pos, one
        one += abs(to - pos)
        pos = to
    a, b = -1, max(n, 1)
    move(a)
    for p in range(b):
        cell(p)
        if p < n:
            syms[p][0] = w[p]
    for i in range(k):
        marks[cell(0)][i] = True
    move(b)
    move(a)
    q, steps = start, 0
    while steps < limit:
        read = [BLANK] * k
        while pos < b:
            move(pos + 1)
            if pos < b:
                for i in range(k):
                    if marks[cell(pos)][i]:
                        read[i] = syms[pos][i]
        key = (q, "".join(read))
        if key not in delta:
            break
        w2, m, nq = delta[key]
        done, grow = [False] * k, False
        while pos > a:
            move(pos - 1)
            if pos == a:
                break
            here = cell(pos)
            for i in range(k):
                if not marks[here][i] or done[i]:
                    continue
                done[i] = True
                syms[here][i] = w2[i]
                if m[i] == -1:
                    marks[here][i] = False
                    marks[cell(here - 1)][i] = True
                    grow = grow or here - 1 == a
                elif m[i] == 1:
                    marks[here][i] = False
                    move(here + 1)
                    if pos == b:
                        move(b + 1)
                        b += 1
                        move(b - 1)
                    marks[cell(pos)][i] = True
                    move(here)
        if grow:
            move(a - 1)
            a -= 1
        q, steps = nq, steps + 1
    return steps, one


# ---------------------------------------------------------------------------------------------- primitive recursion
# Terms of Chapter 3 as tuples, after examples/F5/prec: ("zero",), ("succ",), ("proj", k, i), ("comp", g, f1, ...),
# ("rec", f, g) and ("rec0", a, g).

def p_arity(t):
    kind = t[0]
    if kind in ("zero", "succ"):
        return 1
    if kind == "proj":
        return t[1] if 1 <= t[2] <= t[1] else -1
    if kind == "comp":
        k = p_arity(t[2]) if len(t) > 2 else -1
        ok = p_arity(t[1]) == len(t) - 2 and k >= 1 and all(p_arity(f) == k for f in t[2:])
        return k if ok else -1
    if kind == "rec":
        k = p_arity(t[1])
        return k + 1 if k >= 1 and p_arity(t[2]) == k + 2 else -1
    return 1 if p_arity(t[2]) == 2 else -1


def p_eval(t, *x, calls=None):
    """t(x), with calls[0] counting one call for each node visited, as Eval of the Go package."""
    if calls is not None:
        calls[0] += 1
    kind = t[0]
    if kind == "zero":
        return 0
    if kind == "succ":
        return x[0] + 1
    if kind == "proj":
        return x[t[2] - 1]
    if kind == "comp":
        return p_eval(t[1], *[p_eval(f, *x, calls=calls) for f in t[2:]], calls=calls)
    if kind == "rec":
        h = p_eval(t[1], *x[:-1], calls=calls)
        for y in range(x[-1]):
            h = p_eval(t[2], *x[:-1], y, h, calls=calls)
        return h
    h = t[1]
    for y in range(x[0]):
        h = p_eval(t[2], y, h, calls=calls)
    return h


def p_code(t):
    kind = t[0]
    if kind == "zero":
        return seq_code(0)
    if kind == "succ":
        return seq_code(1)
    if kind == "proj":
        return seq_code(2, t[1], t[2])
    if kind == "comp":
        return seq_code(3, *[p_code(f) for f in t[1:]])
    if kind == "rec":
        return seq_code(4, p_code(t[1]), p_code(t[2]))
    return seq_code(5, t[1], p_code(t[2]))


def p_decode(e):
    s = seq_decode(e)
    t = None
    if s == [0]:
        t = ("zero",)
    elif s == [1]:
        t = ("succ",)
    elif len(s) == 3 and s[0] == 2:
        t = ("proj", s[1], s[2])
    elif len(s) >= 3 and s[0] == 3:
        parts = [p_decode(c) for c in s[1:]]
        t = None if None in parts else ("comp", *parts)
    elif len(s) == 3 and s[0] == 4:
        f, g = p_decode(s[1]), p_decode(s[2])
        t = None if f is None or g is None else ("rec", f, g)
    elif len(s) == 3 and s[0] == 5:
        g = p_decode(s[2])
        t = None if g is None else ("rec0", s[1], g)
    return t if t is not None and p_arity(t) >= 0 else None


def p_unary(n):
    """The first n terms of arity 1 in the order of their codes, with the codes."""
    out, e = [], 0
    while len(out) < n:
        t = p_decode(e)
        if t is not None and p_arity(t) == 1:
            out.append((e, t))
        e += 1
    return out


P_ADD = ("rec", ("proj", 1, 1), ("comp", ("succ",), ("proj", 3, 3)))
P_MULT = ("rec", ("zero",), ("comp", P_ADD, ("proj", 3, 3), ("proj", 3, 1)))
P_FACT = ("rec0", 1, ("comp", P_MULT, ("comp", ("succ",), ("proj", 2, 1)), ("proj", 2, 2)))


def ack(m, n):
    """A(m, n), with the rows m <= 3 in closed form."""
    if m <= 3:
        return [n + 1, n + 2, 2 * n + 3, 2 ** (n + 3) - 3][m]
    if n == 0:
        return ack(m - 1, 1)
    return ack(m - 1, ack(m, n - 1))


def ack_stack(m, n):
    """The stacks of alg:prec-ackermann, from (m, n) to the single value, bottom first."""
    s, out = [m, n], []
    while len(s) > 1:
        out.append(list(s))
        b, a = s.pop(), s.pop()
        if a == 0:
            s.append(b + 1)
        elif b == 0:
            s += [a - 1, 1]
        else:
            s += [a - 1, a, b - 1]
    out.append(list(s))
    return out


# ---------------------------------------------------------------------------------------------- partial recursion
# Terms of Chapter 4 as tuples, after examples/F5/mu: the terms of Chapter 3 without "rec0", and ("mu", f). The
# macro programs and their expansion follow examples/F5/regm/macro.go: a line is ("plain", instruction),
# ("goto", k), ("clear", r), ("copy", r, s) or ("call", s, program, args).

def m_arity(t):
    if t[0] == "mu":
        k = m_arity(t[1])
        return k - 1 if k >= 2 else -1
    if t[0] == "comp":
        k = m_arity(t[2]) if len(t) > 2 else -1
        ok = m_arity(t[1]) == len(t) - 2 and k >= 1 and all(m_arity(f) == k for f in t[2:])
        return k if ok else -1
    if t[0] == "rec":
        k = m_arity(t[1])
        return k + 1 if k >= 1 and m_arity(t[2]) == k + 2 else -1
    return p_arity(t)


class OutOfBudget(Exception):
    pass


def m_eval(t, x, budget):
    """t(x) by alg:murec-eval, with budget a one-element list of the calls left; raises OutOfBudget."""
    if budget[0] == 0:
        raise OutOfBudget
    budget[0] -= 1
    kind = t[0]
    if kind == "zero":
        return 0
    if kind == "succ":
        return x[0] + 1
    if kind == "proj":
        return x[t[2] - 1]
    if kind == "comp":
        return m_eval(t[1], [m_eval(f, x, budget) for f in t[2:]], budget)
    if kind == "rec":
        h = m_eval(t[1], x[:-1], budget)
        for y in range(x[-1]):
            h = m_eval(t[2], list(x[:-1]) + [y, h], budget)
        return h
    y = 0
    while m_eval(t[1], list(x) + [y], budget) != 0:
        y += 1
    return y


def least_budget(t, x):
    """The least budget with which m_eval returns a value (the value must be defined)."""
    b = [10 ** 9]
    v = m_eval(t, x, b)
    need = 10 ** 9 - b[0]
    return v, need


def macro_max_reg(m):
    r = -1
    for line in m:
        if line[0] == "plain":
            if line[1][0] != "halt":
                r = max(r, line[1][1])
        elif line[0] == "clear":
            r = max(r, line[1])
        elif line[0] == "copy":
            r = max(r, line[1], line[2])
        elif line[0] == "call":
            r = max(r, line[1], *line[3])
    return r


def _clear_block(r, z, o):
    return [("dec", r, ("local", o + 2)), ("dec", z, ("local", o))]


def _copy_block(r, s, t, z, o):
    if r == s:
        return []
    return [("dec", s, ("local", o + 2)), ("dec", z, ("local", o)), ("dec", r, ("local", o + 6)), ("inc", s),
            ("inc", t), ("dec", z, ("local", o + 2)), ("dec", t, ("local", o + 9)), ("inc", r),
            ("dec", z, ("local", o + 6))]


def _call_block(s, sub, args, z, t, nxt):
    q = max(max_reg(sub), len(args), 0)
    b = []
    for r in range(q + 1):
        b += _clear_block(nxt + r, z, len(b))
    for i, a in enumerate(args):
        b += _copy_block(a, nxt + i + 1, t, z, len(b))
    start = len(b)
    end = start + len(sub)
    for ins in sub:
        if ins[0] == "inc":
            b.append(("inc", nxt + ins[1]))
        elif ins[0] == "dec":
            k = start + ins[2] - 1 if 1 <= ins[2] <= len(sub) else end
            b.append(("dec", nxt + ins[1], ("local", k)))
        else:
            b.append(("dec", z, ("local", end)))
    b += _copy_block(nxt, s, t, z, len(b))
    return b, nxt + q + 1


def expand_blocks(m, k=0):
    """The blocks of the expansion of the macro program m run on k arguments (alg:rgm-expand, ExpandK)."""
    z = max(macro_max_reg(m), k) + 1
    t, nxt = z + 1, z + 2
    blocks = []
    for line in m:
        if line[0] == "plain":
            ins = line[1]
            blocks.append([(ins[0], ins[1], ("line", ins[2]))] if ins[0] == "dec" else [ins])
        elif line[0] == "goto":
            blocks.append([("dec", z, ("line", line[1]))])
        elif line[0] == "clear":
            blocks.append(_clear_block(line[1], z, 0))
        elif line[0] == "copy":
            blocks.append(_copy_block(line[1], line[2], t, z, 0))
        else:
            b, nxt = _call_block(line[1], line[2], line[3], z, t, nxt)
            blocks.append(b)
    addr = [1]
    for b in blocks:
        addr.append(addr[-1] + len(b))
    out = []
    for j, b in enumerate(blocks):
        block = []
        for ins in b:
            if ins[0] == "dec":
                kind, n = ins[2]
                if kind == "line":
                    tgt = addr[n - 1] if 1 <= n <= len(m) else addr[len(m)]
                else:
                    tgt = addr[j] + n
                block.append(("dec", ins[1], tgt))
            else:
                block.append(ins)
        out.append(block)
    return out


def expand(m, k=0):
    return [ins for b in expand_blocks(m, k) for ins in b]


def m_macro(t):
    """The macro program of alg:murec-compile for the term t."""
    k = m_arity(t)
    args = list(range(1, k + 1))
    kind = t[0]
    if kind == "zero":
        return [("plain", ("halt",))]
    if kind == "succ":
        return [("copy", 1, 0), ("plain", ("inc", 0)), ("plain", ("halt",))]
    if kind == "proj":
        return [("copy", t[2], 0), ("plain", ("halt",))]
    if kind == "comp":
        m = [("call", k + 1 + j, m_compile(f), args) for j, f in enumerate(t[2:])]
        return m + [("call", 0, m_compile(t[1]), [k + 1 + j for j in range(len(t) - 2)]), ("plain", ("halt",))]
    if kind == "rec":
        c, h = k + 1, k + 2
        return [("call", h, m_compile(t[1]), args[:-1]), ("plain", ("dec", k, 6)),
                ("call", h, m_compile(t[2]), args[:-1] + [c, h]), ("plain", ("inc", c)), ("goto", 2),
                ("copy", h, 0), ("plain", ("halt",))]
    y, v = k + 1, k + 2
    return [("call", v, m_compile(t[1]), args + [y]), ("plain", ("dec", v, 5)), ("plain", ("inc", y)), ("goto", 1),
            ("copy", y, 0), ("plain", ("halt",))]


_COMPILED = {}


def m_compile(t):
    if t not in _COMPILED:
        _COMPILED[t] = expand(m_macro(t), m_arity(t))
    return _COMPILED[t]


M_ADD = ("rec", ("proj", 1, 1), ("comp", ("succ",), ("proj", 3, 3)))
M_MULT = ("rec", ("zero",), ("comp", M_ADD, ("proj", 3, 1), ("proj", 3, 3)))
M_PRED = ("comp", ("rec", ("zero",), ("proj", 3, 2)), ("proj", 1, 1), ("proj", 1, 1))
M_MONUS = ("rec", ("proj", 1, 1), ("comp", M_PRED, ("proj", 3, 3)))
M_SQ = ("comp", M_MONUS, ("comp", ("succ",), ("proj", 2, 1)),
        ("comp", M_MULT, ("comp", ("succ",), ("proj", 2, 2)), ("comp", ("succ",), ("proj", 2, 2))))
M_ISQRT = ("mu", M_SQ)


# ---------------------------------------------------------------------------------------------- Mathlib's codes
def nat_pair(a, b):
    """Mathlib's Nat.pair: b * b + a if a < b, else a * a + a + b."""
    return b * b + a if a < b else a * a + a + b


def nat_unpair(n):
    s = int(n ** 0.5)
    while s * s > n:
        s -= 1
    while (s + 1) * (s + 1) <= n:
        s += 1
    return (n - s * s, s) if n - s * s < s else (s, n - s * s - s)


def encode_code(c):
    """Nat.Partrec.Code.encodeCode on codes written as tuples ("zero",), ("succ",), ("left",), ("right",),
    ("pair", a, b), ("comp", a, b), ("prec", a, b) and ("rfind'", a)."""
    kind = c[0]
    base = {"zero": 0, "succ": 1, "left": 2, "right": 3}
    if kind in base:
        return base[kind]
    if kind == "rfind'":
        return 2 * (2 * encode_code(c[1]) + 1) + 1 + 4
    p = nat_pair(encode_code(c[1]), encode_code(c[2]))
    return {"pair": 2 * (2 * p) + 4, "comp": 2 * (2 * p + 1) + 4, "prec": 2 * (2 * p) + 1 + 4}[kind]


def code_eval(c, n, calls=None):
    """Code.eval for codes without rfind' (all such codes are total), with calls recording the inputs of prec steps."""
    kind = c[0]
    if kind == "zero":
        return 0
    if kind == "succ":
        return n + 1
    if kind == "left":
        return nat_unpair(n)[0]
    if kind == "right":
        return nat_unpair(n)[1]
    if kind == "pair":
        return nat_pair(code_eval(c[1], n, calls), code_eval(c[2], n, calls))
    if kind == "comp":
        return code_eval(c[1], code_eval(c[2], n, calls), calls)
    a, m = nat_unpair(n)
    h = code_eval(c[1], a, calls)
    for y in range(m):
        arg = nat_pair(a, nat_pair(y, h))
        if calls is not None:
            calls.append(arg)
        h = code_eval(c[2], arg, calls)
    return h


# ---------------------------------------------------------------------------------------------- lambda calculus
# Terms of Chapter 5 as tuples, after examples/F5/lambda: ("v", i, None, loose) a bound variable by its de Bruijn
# index, ("f", name, uid, 0) a free variable (uid is None, or a number for the fresh variables of l_normalize),
# ("l", name, body, loose) and ("a", fun, arg, loose). loose is 1 + the largest index bound outside the term.
_FRESH = [0]


def l_var(i):
    return ("v", i, None, i + 1)


def l_free(name, uid=None):
    return ("f", name, uid, 0)


def l_lam(name, body):
    return ("l", name, body, max(body[3] - 1, 0))


def l_app(f, *args):
    for a in args:
        f = ("a", f, a, max(f[3], a[3]))
    return f


def l_equal(s, t):
    """α-equivalence: equality of the de Bruijn trees, whatever the names of the bound variables."""
    if s[0] != t[0]:
        return False
    if s[0] == "v":
        return s[1] == t[1]
    if s[0] == "f":
        return s[1:3] == t[1:3]
    if s[0] == "l":
        return l_equal(s[2], t[2])
    return l_equal(s[1], t[1]) and l_equal(s[2], t[2])


def l_size(t):
    return 1 + (l_size(t[2]) if t[0] == "l" else l_size(t[1]) + l_size(t[2]) if t[0] == "a" else 0)


def l_shift(t, d, c):
    if d == 0 or t[3] <= c:
        return t
    if t[0] == "v":
        return l_var(t[1] + d)
    if t[0] == "l":
        return l_lam(t[1], l_shift(t[2], d, c + 1))
    return l_app(l_shift(t[1], d, c), l_shift(t[2], d, c))


def l_inst(t, d, a):
    """The body t of a redex after the step: the variable of the removed λ (index d) becomes a, raised by d."""
    if t[3] <= d:
        return t
    if t[0] == "v":
        return l_shift(a, d, 0) if t[1] == d else l_var(t[1] - 1)
    if t[0] == "l":
        return l_lam(t[1], l_inst(t[2], d + 1, a))
    return l_app(l_inst(t[1], d, a), l_inst(t[2], d, a))


def l_step(t, applicative=False):
    """One step of normal order (the leftmost outermost redex) or applicative order (the leftmost innermost), and the
    path to the redex, a string of "b" (body), "f" (function) and "x" (argument); None in normal form."""
    if t[0] == "l":
        r = l_step(t[2], applicative)
        return r and (l_lam(t[1], r[0]), "b" + r[1])
    if t[0] == "a":
        if not applicative and t[1][0] == "l":
            return l_inst(t[1][2], 0, t[2]), ""
        r = l_step(t[1], applicative)
        if r:
            return l_app(r[0], t[2]), "f" + r[1]
        r = l_step(t[2], applicative)
        if r:
            return l_app(t[1], r[0]), "x" + r[1]
        if t[1][0] == "l":
            return l_inst(t[1][2], 0, t[2]), ""
    return None


def l_trace(t, limit, applicative=False):
    """The terms of the reduction and the paths of the redexes: [(t0, p0), (t1, p1), ...], with p = None at the end."""
    out = []
    for _ in range(limit):
        r = l_step(t, applicative)
        out.append((t, r and r[1]))
        if not r:
            return out
        t = r[0]
    return out + [(t, None)]


def l_reducts(t):
    """The terms one step from t, one for each redex, from left to right."""
    out = []
    if t[0] == "l":
        out = [l_lam(t[1], b) for b in l_reducts(t[2])]
    elif t[0] == "a":
        if t[1][0] == "l":
            out.append(l_inst(t[1][2], 0, t[2]))
        out += [l_app(f, t[2]) for f in l_reducts(t[1])]
        out += [l_app(t[1], a) for a in l_reducts(t[2])]
    return out


def _l_abstract(t, uid, d):
    if t[0] == "f" and t[2] == uid:
        return l_var(d)
    if t[0] == "l":
        return l_lam(t[1], _l_abstract(t[2], uid, d + 1))
    if t[0] == "a":
        return l_app(_l_abstract(t[1], uid, d), _l_abstract(t[2], uid, d))
    return t


def _l_normal(t, n, limit):
    while True:
        if t[0] == "l":
            _FRESH[0] += 1
            uid = _FRESH[0]
            b = _l_normal(l_inst(t[2], 0, l_free(t[1], uid)), n, limit)
            return l_lam(t[1], _l_abstract(b, uid, 0))
        args, h = [], t
        while h[0] == "a":
            args.append(h[2])
            h = h[1]
        args.reverse()
        if h[0] != "l" or not args:
            return l_app(h, *[_l_normal(a, n, limit) for a in args])
        if n[0] >= limit:
            raise OverflowError("no normal form within the limit")
        n[0] += 1
        t = l_app(l_inst(h[2], 0, args[0]), *args[1:])


def l_normalize(t, limit=10 ** 6, applicative=False):
    """(normal form, steps), or None when the limit runs out. Normal order goes by head steps, as the Go package."""
    if not applicative:
        n = [0]
        try:
            return _l_normal(t, n, limit), n[0]
        except OverflowError:
            return None
    for k in range(limit + 1):
        r = l_step(t, True)
        if not r:
            return t, k
        t = r[0]
    return None


def l_parse(src, env=None):
    """A named term: λx y. M (or \\x y. M), application by juxtaposition; unbound names come from env, or are free."""
    toks = re.findall(r"λ|\\|\.|\(|\)|[A-Za-z_][A-Za-z0-9_']*", src)
    assert "".join(toks) == re.sub(r"\s", "", src), src
    pos, bound, env = [0], [], env or {}

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else ""

    def term():
        t = None
        while True:
            tok = peek()
            if tok in ("λ", "\\"):
                pos[0] += 1
                xs = []
                while peek() not in (".", ""):
                    xs.append(peek())
                    pos[0] += 1
                pos[0] += 1
                bound.extend(xs)
                u = term()
                del bound[len(bound) - len(xs):]
                for x in reversed(xs):
                    u = l_lam(x, u)
            elif tok == "(":
                pos[0] += 1
                u = term()
                assert peek() == ")", src
                pos[0] += 1
            elif tok and tok not in (")", "."):
                pos[0] += 1
                if tok in bound:
                    u = l_var(len(bound) - 1 - max(j for j, x in enumerate(bound) if x == tok))
                else:
                    u = env.get(tok, l_free(tok))
            else:
                assert t is not None, src
                return t
            t = u if t is None else l_app(t, u)

    t = term()
    assert pos[0] == len(toks), src
    return t


def l_free_names(t, out=None):
    out = [] if out is None else out
    if t[0] == "f" and t[1] not in out:
        out.append(t[1])
    elif t[0] == "l":
        l_free_names(t[2], out)
    elif t[0] == "a":
        l_free_names(t[1], out)
        l_free_names(t[2], out)
    return out


def l_str(t, tex=False, mark=None):
    """The term with names, as the Go package prints it: λ binders get primes when their name is taken, and nested
    abstractions merge (λf x. f (f x)). With tex=True it is TeX for a label, and the subterm at the path mark (a
    redex of l_step) is underlined and coloured."""
    lam, sp, dot = (r"\lambda ", r"\,", r".\,") if tex else ("λ", " ", ". ")
    used = set(l_free_names(t))

    def name(x):
        if not tex:
            return x
        base, primes = x.rstrip("'"), len(x) - len(x.rstrip("'"))
        return base + ("'" * primes)

    def go(t, names, pos, path):
        if tex and mark is not None and path == mark:
            s = r"\underline{\color{accent}" + go_(t, names, 0, path) + "}"
            return f"({s})" if pos == 2 or (pos and t[0] == "l") else s
        return go_(t, names, pos, path)

    def go_(t, names, pos, path):
        if t[0] == "v":
            return name(names[-1 - t[1]])
        if t[0] == "f":
            return name(t[1])
        if t[0] == "l":
            fresh, u = [], t
            while u[0] == "l":
                x = u[1] or "x"
                while x in used:
                    x += "'"
                used.add(x)
                fresh.append(x)
                u = u[2]
            body = go(u, names + fresh, 0, path + "b" * len(fresh))
            for x in fresh:
                used.discard(x)
            s = lam + sp.join(name(x) for x in fresh) + dot + body
            return f"({s})" if pos else s
        s = go(t[1], names, 1, path + "f") + sp + go(t[2], names, 2, path + "x")
        return f"({s})" if pos == 2 else s

    return go(t, [], 0, "")


def l_numeral(n):
    body = l_var(0)
    for _ in range(n):
        body = l_app(l_var(1), body)
    return l_lam("f", l_lam("x", body))


def l_int(t):
    """n when t is the numeral c_n up to α-equivalence, else None."""
    if t[0] != "l" or t[2][0] != "l":
        return None
    n, u = 0, t[2][2]
    while u[0] == "a" and u[1][0] == "v" and u[1][1] == 1:
        n, u = n + 1, u[2]
    return n if u[0] == "v" and u[1] == 0 else None


L_DEFS = [
    ("I", "λx. x"), ("K", "λx y. x"), ("S", "λx y z. x z (y z)"), ("omega", "λx. x x"), ("Omega", "omega omega"),
    ("succ", "λn f x. f (n f x)"), ("add", "λm n f x. m f (n f x)"), ("mult", "λm n f. m (n f)"),
    ("exp", "λm n. n m"), ("true", "λx y. x"), ("false", "λx y. y"), ("if", "λb x y. b x y"),
    ("and", "λp q. p q p"), ("iszero", "λn. n (λz. false) true"), ("pair", "λx y p. p x y"),
    ("fst", "λp. p true"), ("snd", "λp. p false"), ("next", "λp. pair (snd p) (succ (snd p))"),
    ("pred", "λn. fst (n next (pair c0 c0))"), ("Y", "λf. (λx. f (x x)) (λx. f (x x))"),
    ("Theta", "(λx f. f (x x f)) (λx f. f (x x f))"), ("F", "λf n. if (iszero n) c1 (mult n (f (pred n)))"),
    ("fact", "Y F"), ("ack", "λm. m (λf n. n f (f c1)) succ"),
]
L_STD = {f"c{n}": l_numeral(n) for n in range(10)}
for _name, _src in L_DEFS:
    L_STD[_name] = l_parse(_src, L_STD)
# The steps of fact c_n under normal order for n <= 6, as TestFactorial of examples/F5/lambda pins them.
L_FACT_STEPS = [12, 45, 248, 1525, 10384, 78831, 666652]


def l_std(src):
    return l_parse(src, L_STD)


# Combinatory terms: ("S",), ("K",), ("v", name), ("@", f, a), after ski.go.
CL_S, CL_K = ("S",), ("K",)


def cl_app(f, *args):
    for a in args:
        f = ("@", f, a)
    return f


def cl_occurs(c, x):
    return c == ("v", x) or (c[0] == "@" and (cl_occurs(c[1], x) or cl_occurs(c[2], x)))


def cl_bracket(x, c):
    """[x] c: [x] x = S K K, [x] c = K c when x is not in c, [x] (c d) = S ([x] c) ([x] d)."""
    if c == ("v", x):
        return cl_app(CL_S, CL_K, CL_K)
    if not cl_occurs(c, x):
        return cl_app(CL_K, c)
    return cl_app(CL_S, cl_bracket(x, c[1]), cl_bracket(x, c[2]))


def l_to_cl(t, depth=0):
    if t[0] == "v":
        return ("v", f"#{depth - 1 - t[1]}")
    if t[0] == "f":
        return ("v", t[1])
    if t[0] == "l":
        return cl_bracket(f"#{depth}", l_to_cl(t[2], depth + 1))
    return cl_app(l_to_cl(t[1], depth), l_to_cl(t[2], depth))


def cl_step(c):
    """The leftmost outermost step K a b -> a or S a b c -> a c (b c), or None."""
    args, h = [], c
    while h[0] == "@":
        args.insert(0, h[2])
        h = h[1]
    if h == CL_K and len(args) >= 2:
        return cl_app(args[0], *args[2:])
    if h == CL_S and len(args) >= 3:
        x, y, z = args[:3]
        return cl_app(cl_app(x, z, cl_app(y, z)), *args[3:])
    for i, a in enumerate(args):
        b = cl_step(a)
        if b:
            return cl_app(h, *args[:i], b, *args[i + 1:])
    return None


def cl_normalize(c, limit=10 ** 5):
    for k in range(limit + 1):
        d = cl_step(c)
        if d is None:
            return c, k
        c = d
    return None


def cl_size(c):
    return cl_size(c[1]) + cl_size(c[2]) if c[0] == "@" else 1


def cl_str(c, arg=False):
    if c[0] == "v":
        return c[1]
    if c[0] == "@":
        s = cl_str(c[1]) + " " + cl_str(c[2], True)
        return f"({s})" if arg else s
    return c[0]


def l_layout(t, dx=1.0, dy=1.0):
    """A tree of t for drawing: nodes [(x, y, kind, text)], edges [(i, j)] and bindings [(var node, λ node)]. Leaves
    are dx apart, levels dy apart, the root at y = 0; a λ node shows λx, an application @."""
    nodes, edges, binds, leaf = [], [], [], [0]

    def go(t, lams, depth):
        i = len(nodes)
        nodes.append(None)
        if t[0] in "vf":
            x = leaf[0] * dx
            leaf[0] += 1
            name = nodes[lams[-1 - t[1]]][3][len(r"\lambda "):] if t[0] == "v" else t[1]
            nodes[i] = (x, -depth * dy, t[0], name)
            if t[0] == "v":
                binds.append((i, lams[-1 - t[1]]))
            return i
        if t[0] == "l":
            nodes[i] = (0, -depth * dy, "l", r"\lambda " + t[1])
            j = go(t[2], lams + [i], depth + 1)
            edges.append((i, j))
            nodes[i] = (nodes[j][0], nodes[i][1], "l", nodes[i][3])
            return i
        j, k = go(t[1], lams, depth + 1), go(t[2], lams, depth + 1)
        edges.extend([(i, j), (i, k)])
        nodes[i] = ((nodes[j][0] + nodes[k][0]) / 2, -depth * dy, "a", "@")
        return i

    go(t, [], 0)
    return nodes, edges, binds
