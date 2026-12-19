"""F7, Chapter 3, fig:cuho-search. Two search trees of alg:cuho-inhabit: the syllogism and Peirce's law.

The goals and the notes are the lines that the command cuho -inhabit of examples/F7/cuho prints (ExampleInhabit has
the first tree). In both trees each goal has one child, so each tree is a path. Each edge is marked with what the
search does at the goal above it: a λ for an implication, or the head variable of a spine. Left, every goal is met
and the last goal is closed by x3. Right, the leaf goal fails and the failure goes back to the root.
"""

import re

from f7cuho import parse, show, tex

from mhb.figlib import FULL, figure

SYLLOGISM = """\
⊢ (p → q) → (q → r) → p → r   λx1
  p → q ⊢ (q → r) → p → r   λx2
    p → q, q → r ⊢ p → r   λx3
      p, p → q, q → r ⊢ r   try x2: x2 (x1 x3)
        p, p → q, q → r ⊢ q   try x1: x1 x3
          p, p → q, q → r ⊢ p   try x3: x3"""
PEIRCE = """\
⊢ ((p → q) → p) → p   λx1: fail
  (p → q) → p ⊢ p   try x1: fail
    (p → q) → p ⊢ p → q   λx2: fail
      (p → q) → p, p ⊢ q   no hypothesis ends in q: fail"""


def _rows(src):
    out = []
    for i, line in enumerate(src.split("\n")):
        m = re.match(r"( *)(.*?⊢ \S.*?)   (λx\d|try x\d|no hypothesis ends in q)(.*)$", line)
        assert m and len(m.group(1)) == 2 * i, line
        goal, note = m.group(2), m.group(3)
        hyps, concl = goal.split("⊢")
        for h in filter(None, (s.strip() for s in hyps.split(","))):
            assert show(parse(h)) == h
        assert show(parse(concl.strip())) == concl.strip()
        edge = note.split()[-1] if note.startswith(("λ", "try")) else None
        if edge:
            edge = re.sub(r"x(\d)", r"x_\1", edge.replace("λ", r"\lambda "))
        out.append((tex(goal), edge))
    return out


LEFT, RIGHT = _rows(SYLLOGISM), _rows(PEIRCE)
assert [e for _, e in LEFT] == [r"\lambda x_1", r"\lambda x_2", r"\lambda x_3", "x_2", "x_1", "x_3"]
assert [e for _, e in RIGHT] == [r"\lambda x_1", "x_1", r"\lambda x_2", None]
TERM = r"\lambda x_1.\lambda x_2.\lambda x_3.x_2(x_1 x_3)"

H = 2.25
DY = 0.32
ALT = ("Two search trees, each a column of goals from the top down. Left, for the syllogism: the empty context "
       "proves (p to q) to (q to r) to p to r; an edge lambda x1 to p to q proves (q to r) to p to r; lambda x2 to "
       "p to q, q to r proves p to r; lambda x3 to p, p to q, q to r proves r; an edge x2 to the same context "
       "proves q; an edge x1 to the same context proves p, which x3 closes. Below, the term lambda x1 lambda x2 "
       "lambda x3 dot x2 (x1 x3). Right, for Peirce's law: the empty context proves ((p to q) to p) to p; lambda "
       "x1 to (p to q) to p proves p; x1 to the same context proves p to q; lambda x2 to (p to q) to p, p proves "
       "q, which fails, since no hypothesis ends in q. The goals of the right tree are marked as failed.")


@figure("f7-cuho-search", size=(FULL, H), alt=ALT)
def search(c):
    c.view(0, FULL, 0, H)
    top = H - 0.12
    for xc, rows, col in ((1.3, LEFT, "ink"), (4.0, RIGHT, "series2")):
        for i, (goal, edge) in enumerate(rows):
            y = top - i * DY
            c.label((xc, y), goal, pos="center", size="footnotesize", color=col)
            if edge is None:
                continue
            ya, yb = y - 0.1, y - DY + 0.1
            c.segment((xc, ya), (xc, yb), color="muted", width=0.5)
            c.label((xc + 0.05, (ya + yb) / 2), edge, pos="right", size="scriptsize", color="series1", gap=0)
        yl = top - len(rows) * DY
        if col == "ink":
            c.label((xc, yl), TERM, pos="center", size="footnotesize", color="series1")
        else:
            c.text((xc, yl), "no hypothesis ends in q: fail", pos="center", size="footnotesize", color="series2")
