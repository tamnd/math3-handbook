"""F2, Chapter 2, fig:bool-dnf-from-table. The table of the majority function of p, q, r. Each row with value 1 gives a
conjunction of literals for the DNF, and each row with value 0 gives a clause for the CNF.

The program builds the table, the four conjunctions and the four clauses, and checks by evaluation that the DNF and the
CNF both have the table of the majority function.
"""

import itertools

from mhb.figlib import WIDE, figure

VARS = ["p", "q", "r"]
ROWS = list(itertools.product((0, 1), repeat=3))


def maj(row):
    return int(sum(row) >= 2)


def term(row):
    """The conjunction that is true exactly at row: x where the row has 1 and not x where it has 0."""
    return [(x, b) for x, b in zip(VARS, row)]


def clause(row):
    """The clause that is false exactly at row: not x where the row has 1 and x where it has 0."""
    return [(x, 1 - b) for x, b in zip(VARS, row)]


def lit_true(lit, v):
    x, b = lit
    return v[x] == b


DNF = [term(r) for r in ROWS if maj(r)]
CNF = [clause(r) for r in ROWS if not maj(r)]
assert len(DNF) == 4 and len(CNF) == 4
for row in ROWS:
    v = dict(zip(VARS, row))
    assert maj(row) == int(any(all(lit_true(l, v) for l in t) for t in DNF))
    assert maj(row) == int(all(any(lit_true(l, v) for l in c) for c in CNF))


def tex(lits, op):
    return f" {op} ".join(x if b else r"\neg " + x for x, b in lits)


ALT = ("A truth table with columns p, q, r and the majority value, and eight rows from 000 to 111. The four rows with "
       "value 1, which are 011, 101, 110 and 111, are marked and carry the conjunctions not p and q and r, p and not q "
       "and r, p and q and not r, and p and q and r. The four rows with value 0 carry the clauses p or q or r, p or q "
       "or not r, p or not q or r, and not p or q or r.")


@figure("f2-bool-dnf-from-table", size=(WIDE, 2.5), alt=ALT)
def table(c):
    xs = [0.0, 0.5, 1.0, 1.8]
    xt = 3.6
    top = 0.0
    dy = 0.42
    for x, h in zip(xs, ["p", "q", "r", r"\operatorname{maj}"]):
        c.label((x, top), h, pos="center")
    c.label((xt, top), r"\text{DNF term}", pos="center", color="accent")
    c.label((xt + 2.6, top), r"\text{CNF clause}", pos="center")
    c.segment((-0.3, top - dy / 2), (7.4, top - dy / 2), color="ink", width=0.5)
    c.segment((1.4, top + dy / 2), (1.4, top - 8.5 * dy), color="muted", width=0.4)
    c.segment((2.25, top + dy / 2), (2.25, top - 8.5 * dy), color="muted", width=0.4)
    for i, row in enumerate(ROWS):
        y = top - (i + 1) * dy
        val = maj(row)
        col = "accent" if val else "ink"
        if val:
            c.rounded_rect(-0.3, y - dy / 2 + 0.03, 2.2, y + dy / 2 - 0.03, 0.08, color="accent", width=0.4,
                           fill="white")
        for x, b in zip(xs, row):
            c.label((x, y), str(b), pos="center", color=col)
        c.label((xs[3], y), str(val), pos="center", color=col)
        if val:
            c.label((xt, y), tex(term(row), r"\wedge"), pos="center", color="accent")
        else:
            c.label((xt + 2.6, y), tex(clause(row), r"\vee"), pos="center")
