"""F10, Chapter 6, fig:intl-implies. Implication and negation on a tree of stages.

The poset has the root r, the stages u and v above r, and the stage w above u. P holds at u and w, and Q holds at
u, w and v. The program evaluates P => Q and not P at each node by the clause for implication (look at all later
stages), checks that P, Q and both results are closed upward, and checks the two claims of the caption: P => Q holds
at r, and not P fails at r.
"""

from mhb.figlib import FULL, figure, tint

ABOVE = {"r": ["u", "v"], "u": ["w"], "v": [], "w": []}


def later(n):
    out = {n}
    for m in ABOVE[n]:
        out |= later(m)
    return out


P = {"u", "w"}
Q = {"u", "w", "v"}
NODES = list(ABOVE)
IMP = {n for n in NODES if all(m not in P or m in Q for m in later(n))}
NOT_P = {n for n in NODES if all(m not in P for m in later(n))}
for S in (P, Q, IMP, NOT_P):
    assert all(later(n) <= S for n in S)
assert "r" in IMP and "r" not in NOT_P and "r" not in P
assert IMP == set(NODES) and NOT_P == {"v"}

POS = {"r": (1.0, 0.0), "u": (0.0, 1.0), "v": (2.0, 1.0), "w": (0.0, 2.0)}

ALT = ("A tree of four nodes with the root r at the bottom, u and v above it, and w above u. Node r is labeled "
       "none, u and w are labeled P, Q, and v is labeled Q. Under the root: P implies Q holds at r, not P fails "
       "at r.")


def holds(n):
    s = [x for x, S in (("P", P), ("Q", Q)) if n in S]
    return ", ".join(f"${x}$" for x in s) if s else "none"


@figure("f10-intl-implies", size=(FULL * 0.8, 2.3), alt=ALT)
def implies(c):
    c.view(-1.4, 3.4, -1.0, 2.4)
    for n, ms in ABOVE.items():
        for m in ms:
            c.segment(POS[n], POS[m], color="muted", width=0.7)
    for n, p in POS.items():
        c.point(p, color="accent" if n in P else "ink")
        c.label(p, n, pos="left", size="footnotesize")
        c.text((p[0] + 0.15, p[1]), holds(n), pos="right", size="footnotesize")
    c.text((1.0, -0.55), "$P \\Rightarrow Q$ holds at $r$, and $\\neg P$ fails at $r$", size="footnotesize")
