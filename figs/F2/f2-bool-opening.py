"""F2, Chapter 2, fig:bool-opening. The search tree of the DPLL algorithm on six clauses in p, q, r and s, with the
literals that unit propagation forces on each branch.

The program runs DPLL as in Section 2.8 (unit clauses first, then a split on the first literal of the first clause) and
draws the trace it records. It checks that the run has 3 nodes, that the branch p = 1 closes and that the branch p = 0
ends with p = 0 and q = r = s = 1, which satisfies the six clauses.
"""

from mhb.figlib import FULL, figure

CLAUSES = [{"p", "q"}, {"-p", "r"}, {"-p", "-r"}, {"-q", "s"}, {"-q", "-s", "r"}, {"q", "-r", "s"}]


def neg(l):
    return l[1:] if l.startswith("-") else "-" + l


def assign(cs, l):
    """The clauses left when the literal l is made true."""
    return [c - {neg(l)} for c in cs if l not in c]


def dpll(cs, trace, path):
    """DPLL with unit propagation; each node appends (path, forced literals, outcome) to trace."""
    forced = []
    while True:
        if not cs:
            trace.append((path, forced, "sat"))
            return True
        if any(not c for c in cs):
            trace.append((path, forced, "closed"))
            return False
        units = [next(iter(c)) for c in cs if len(c) == 1]
        if not units:
            break
        if neg(units[0]) in units:   # two complementary units: the next step makes an empty clause
            forced.append(units[0])
            cs = assign(cs, units[0])
            continue
        forced.append(units[0])
        cs = assign(cs, units[0])
    trace.append((path, forced, "split"))
    l = sorted(cs[0], key=lambda x: x.lstrip("-"))[0]
    return dpll(assign(cs, l), trace, path + [l]) or dpll(assign(cs, neg(l)), trace, path + [neg(l)])


TRACE = []
assert dpll([set(c) for c in CLAUSES], TRACE, []) is True
assert len(TRACE) == 3
assert TRACE[0] == ([], [], "split")
assert TRACE[1][0] == ["p"] and TRACE[1][2] == "closed"
assert TRACE[2] == (["-p"], ["q", "s", "r"], "sat")
MODEL = {"p": 0, "q": 1, "r": 1, "s": 1}
assert all(any((MODEL[l.lstrip("-")] == 1) != l.startswith("-") for l in c) for c in CLAUSES)

TEX = {"p": "p", "q": "q", "r": "r", "s": "s"}


def lit(l):
    return r"\neg " + l[1:] if l.startswith("-") else l


def clause(c):
    order = sorted(c, key=lambda x: "pqrs".index(x.lstrip("-")))
    return r" \vee ".join(lit(l) for l in order)


ALT = ("A search tree of the DPLL algorithm. At the top, the six clauses p or q; not p or r; not p or not r; not q or "
       "s; not q or not s or r; q or not r or s. The root splits on p. On the left branch, p = 1, unit propagation "
       "forces r = 1 and r = 0, and the branch is closed with a cross. On the right branch, p = 0, unit propagation "
       "forces q = 1, then s = 1, then r = 1, and the branch ends with a check mark: all clauses are satisfied.")


@figure("f2-bool-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    order = [CLAUSES[0], CLAUSES[1], CLAUSES[2], CLAUSES[3], CLAUSES[4], CLAUSES[5]]
    c.label((6.0, 2.2), r", \quad ".join(clause(x) for x in order), pos="center")
    root = (6.0, 1.2)
    left, right = (3.2, 0.0), (8.8, 0.0)
    c.circle(root, 0.22, color="ink", width=0.5, fill="white")
    c.label(root, "S", pos="center")
    for child, l in ((left, "p = 1"), (right, "p = 0")):
        c.segment((root[0], root[1] - 0.22), (child[0], child[1] + 0.22), width=0.5)
        mid = ((root[0] + child[0]) / 2, (root[1] + child[1]) / 2 + 0.12)
        c.label(mid, l, pos="above left" if child is left else "above right", color="accent")
    # the left branch: units r and not r, then the empty clause
    c.circle(left, 0.22, color="ink", width=0.5, fill="white")
    x, y = left
    c.segment((x - 0.09, y - 0.09), (x + 0.09, y + 0.09), color="accent", width=0.8)
    c.segment((x - 0.09, y + 0.09), (x + 0.09, y - 0.09), color="accent", width=0.8)
    c.label((left[0], -0.55), r"\text{unit clauses } r \text{ and } \neg r\text{: closed}", pos="center")
    # the right branch: a chain of forced literals
    c.circle(right, 0.22, color="ink", width=0.5, fill="white")
    x, y = right
    c.polyline([(x - 0.1, y), (x - 0.03, y - 0.08), (x + 0.11, y + 0.1)], color="accent", width=0.8)
    forced = ", ".join(f"{l} = 1" for l in TRACE[2][1])
    c.label((right[0] - 0.3, -0.55), r"\text{unit propagation: } " + forced, pos="center")
    c.label((right[0] - 0.3, -0.95), r"\text{all clauses satisfied}", pos="center")
