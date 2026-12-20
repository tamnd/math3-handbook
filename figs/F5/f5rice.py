"""Shared code for the figures of F5, Chapter 7 (no figure here): the search for matches of the Post correspondence
problem (alg:rice-pcp-search), the instance of a Turing machine and the removal of its fixed first domino
(alg:rice-tm-to-pcp), the semi-Thue system of a machine (def:rice-thue-system) and the Wang tiles that count in binary
(alg:rice-wang).

Each function follows the Go package examples/F5/reduce, so that the figures and the tests of the package show the
same numbers. Words are strings: '_' is the blank, '#' separates configurations, '*' and '$' are the new letters of
the step from the modified problem to the problem itself.
"""

from f5kit import BLANK, tm

# The busy beaver with two states, Champion2 of the Go package tm.
BB2 = tm("A _ 1 R B", "A 1 1 L B", "B _ 1 L A", "B 1 1 R H")
BB2_STATES = ["A", "B", "H"]

# The instance of fig:rice-pcp.
SMALL = [("a", "ab"), ("b", "ca"), ("ca", "a"), ("abc", "c")]


def extend(rest, top, d):
    """Put the domino d after the state (rest, top); None when the words disagree."""
    t, b = d
    if top:
        t = rest + t
    else:
        b = rest + b
    k = min(len(t), len(b))
    if t[:k] != b[:k]:
        return None
    return (t[k:], True) if len(t) > len(b) else (b[k:], False)


def search(inst, first=-1, max_len=200, max_rest=80):
    """A shortest match (a list of indices) within the bounds, by breadth-first search over the states, or None."""
    seen, level = set(), []
    for i, d in enumerate(inst):
        if first >= 0 and i != first:
            continue
        s = extend("", True, d)
        if s is None:
            continue
        if s[0] == "":
            return [i]
        if s not in seen and len(s[0]) <= max_rest:
            seen.add(s)
            level.append((s, [i]))
    for _ in range(1, max_len):
        nxt = []
        for (rest, top), path in level:
            for i, d in enumerate(inst):
                s = extend(rest, top, d)
                if s is None:
                    continue
                if s[0] == "":
                    return path + [i]
                if s not in seen and len(s[0]) <= max_rest:
                    seen.add(s)
                    nxt.append((s, path + [i]))
        level = nxt
        if not level:
            return None
    return None


def spell(inst, sol):
    return "".join(inst[i][0] for i in sol), "".join(inst[i][1] for i in sol)


def alphabet(delta, w=""):
    g = {BLANK} | set(w)
    for (q, a), (b, d, p) in delta.items():
        g |= {a, b}
    return sorted(g)


def from_tm(delta, start, halt, w=""):
    """The instance of the modified problem for the machine and the input w, first domino at index 0, in the order
    of the Go function FromTM."""
    g = alphabet(delta, w)
    w = w or BLANK
    inst = [("#", "#" + start + w + "#")]
    inst += [(a, a) for a in g]
    inst += [("#", "#"), ("#", BLANK + "#")]
    for (q, a) in sorted(delta):
        b, d, p = delta[(q, a)]
        if d == 1:
            inst.append((q + a, b + p))
            continue
        inst += [(c + q + a, p + c + b) for c in g]
        inst.append(("#" + q + a, "#" + p + BLANK + b))
    for a in g:
        inst += [(a + halt, halt), (halt + a, halt)]
    inst.append((halt + "##", "#"))
    return inst


def to_pcp(mpcp):
    def before(w):
        return "".join("*" + ch for ch in w)

    def after(w):
        return "".join(ch + "*" for ch in w)

    out = [(before(mpcp[0][0]), "*" + after(mpcp[0][1]))]
    out += [(before(t), after(b)) for t, b in mpcp]
    return out + [("*$", "$")]


def thue_from_tm(delta, states, halt):
    """The semi-Thue system of the machine, in the order of the Go function ThueFromTM."""
    g = alphabet(delta)
    sys = [(q + "]", q + BLANK + "]") for q in states if q != halt]
    for (q, a) in sorted(delta):
        b, d, p = delta[(q, a)]
        if d == 1:
            sys.append((q + a, b + p))
            continue
        sys += [(c + q + a, p + c + b) for c in g]
        sys.append(("[" + q + a, "[" + p + BLANK + b))
    sys += [(halt + a, halt) for a in g]
    sys += [(a + halt + "]", halt + "]") for a in g]
    return sys


def rewrites(sys, x):
    """The words that one rule makes from x, with the rule used, in the order of the rules and the positions."""
    out = []
    for r in sys:
        u, v = r
        for i in range(len(x) - len(u) + 1):
            if x[i:i + len(u)] == u:
                out.append((x[:i] + v + x[i + len(u):], r, i))
    return out


def derive(sys, x, limit=100):
    """The words met by applying the first rewrite each time, x first, with the rule that leads to each."""
    out = [(x, None)]
    for _ in range(limit):
        n = rewrites(sys, x)
        if not n:
            break
        assert len(n) == 1, (x, n)
        x, r, _ = n[0]
        out.append((x, r))
    return out


def counter_tiles():
    """The four Wang tiles (N, E, S, W) that add the carry from the east to the digit from the south."""
    return [(str(b ^ c), str(c), str(b), str(b & c)) for b in (0, 1) for c in (0, 1)]


def counter_tiling(rows, cols):
    """The tiling of the rectangle with the south edge 0...0 and the carry 1 on every east edge, row 0 at the bottom:
    the tile indices, filled row by row as the Go function Tiling forces them."""
    ts = counter_tiles()
    grid, below = [], "0" * cols
    for _ in range(rows):
        row, carry = [None] * cols, "1"
        for c in range(cols - 1, -1, -1):
            row[c] = next(i for i, t in enumerate(ts) if t[2] == below[c] and t[1] == carry)
            carry = ts[row[c]][3]
        grid.append(row)
        below = "".join(ts[i][0] for i in row)
    return grid
