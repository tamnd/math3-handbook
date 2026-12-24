"""F9, Chapter 2, fig:cstr-opening. The 16 subsets of V_3 in eight pairs, with a formula for seven of the pairs."""

from mhb.figlib import FULL, figure

A = range(4)                      # V_3 by codes: 0, 1 = {0}, 2 = {1}, 3 = {0, 1}, the set 2
NAMES = ["0", "1", r"\{1\}", "2"]


def e(a, b):
    return b >> a & 1 == 1


ROWS = [
    (r"x \ne x", lambda x: x != x),
    (r"\neg \exists y\ y \in x", lambda x: not any(e(y, x) for y in A)),
    (r"\exists y\ x \in y", lambda x: any(e(x, y) for y in A)),
    (r"\forall y\ (y \in x \vee y = x \vee x \in y)", lambda x: all(e(y, x) or y == x or e(x, y) for y in A)),
    (r"\exists y\, \exists z\ (z \in y \wedge y \in x \wedge z \notin x)",
     lambda x: any(e(z, y) and e(y, x) and not e(z, x) for y in A for z in A)),
    (r"\exists y\, \exists z\ (y \in z \wedge y \in x \wedge z \in x)",
     lambda x: any(e(y, z) and e(y, x) and e(z, x) for y in A for z in A)),
    (r"\exists y\ (y \in x \wedge \neg \exists z\ z \in y)",
     lambda x: any(e(y, x) and not any(e(z, y) for z in A) for y in A)),
    (None, lambda x: x in (1, 2)),
]
SETS = [frozenset(x for x in A if f(x)) for _, f in ROWS]
assert SETS == [set(), {0}, {0, 1}, {1}, {2}, {3}, {1, 3}, {1, 2}]
assert len(set(SETS) | {frozenset(A) - s for s in SETS}) == 16

ALT = ("Eight rows. Each row has four dots on the left for 0, 1, {1} and 2, a formula in the middle, and four dots on "
       "the right. The filled dots on the left are, from the top: none; 0; 0 and 1; 1; {1}; 2; 1 and 2; 1 and {1}. "
       "The dots on the right are filled the other way round. The last row has a question mark in place of a formula.")


@figure("f9-cstr-opening", size=(FULL * 0.95, 2.45), alt=ALT)
def opening(c):
    d, dy, right = 0.52, 0.5, 8.3
    for x0 in (0, right):
        for k, s in enumerate(NAMES):
            c.label((x0 + k * d, 0.5), s, pos="center", size="scriptsize", color="muted")
    c.text((4.93, 0.5), "formula", pos="center", size="scriptsize", color="muted")
    for i, ((tex, _), s) in enumerate(zip(ROWS, SETS)):
        y = -i * dy
        for k in A:
            c.point((k * d, y), r=2.4, hollow=k not in s, color="accent" if k in s else "muted")
            c.point((right + k * d, y), r=2.4, hollow=k in s, color="muted" if k in s else "ink")
        c.label((4.93, y), tex or "?", pos="center", size="footnotesize", color="ink" if tex else "accent")
        if i:
            c.segment((-0.2, y + dy / 2), (right + 3 * d + 0.2, y + dy / 2), color="light", width=0.4)
    c.text((1.5 * d, 0.95), "true for", pos="center", size="scriptsize", color="accent")
    c.text((right + 1.5 * d, 0.95), "false for", pos="center", size="scriptsize")
