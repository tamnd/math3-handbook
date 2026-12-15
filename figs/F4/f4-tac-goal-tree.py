"""F4, Chapter 3, fig:tac-goal-tree. The tree of goals in the proof of F4.sum_id.

The goal texts are copied from the trace_state output of the server3 run of Section 3.6, with Finset.range
written as range. The program checks the arithmetic behind each step for many values: the statement itself,
the base case, and that the goal left by rw is an identity that ring can close.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ",
       "⊢": r"\vdash", "·": r"\cdot", "≤": r"\le", "≠": r"\ne", "∑": r"\Sigma", "←": r"\leftarrow", "▸": r"\triangleright",
       "₁": r"_1", "₂": r"_2", "₃": r"_3"}


def tt(s):
    """Lean source as typewriter text: TeX specials escaped, Unicode symbols set in math."""
    out = []
    for ch in s:
        if ch in SYM:
            out.append("$" + SYM[ch] + "$")
        elif ch in "_#%&{}$":
            out.append("\\" + ch)
        elif ch == "|":
            out.append(r"\textbar{}")
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == "~":
            out.append(r"\~{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"


def box(c, x, y, w, s, h=0.26, accent=False, size="footnotesize"):
    """A rounded box of width w and height h centred at (x, y) with Lean text s."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else tint("muted", 0.92))
    c.text((x, y), tt(s), size=size)

for n in range(60):
    assert 2 * sum(range(n + 1)) == n * (n + 1)
for k in range(60):
    assert k * (k + 1) + 2 * (k + 1) == (k + 1) * (k + 1 + 1)
assert 2 * sum(range(0 + 1)) == 0 * (0 + 1)

ROOT = ["⊢ 2 * ∑ i ∈ range (n + 1), i = n * (n + 1)"]
ZERO = ["case zero", "⊢ 2 * ∑ i ∈ range (0 + 1), i = 0 * (0 + 1)"]
SUCC = ["case succ", "k : ℕ", "ih : 2 * ∑ i ∈ range (k + 1), i = k * (k + 1)",
        "⊢ 2 * ∑ i ∈ range (k + 1 + 1), i = (k + 1) * (k + 1 + 1)"]
AFTER = ["⊢ k * (k + 1) + 2 * (k + 1) = (k + 1) * (k + 1 + 1)"]

ALT = ("A tree of goals. At the top, the goal ⊢ 2 * ∑ i ∈ range (n + 1), i = n * (n + 1). The tactic induction n "
       "splits it into two children. On the left, case zero with goal for 0, closed by simp. On the right, case "
       "succ with k : ℕ and the hypothesis ih for k, and the goal for k + 1. Under it, rw with sum_range_succ, "
       "mul_add and ih gives the goal k * (k + 1) + 2 * (k + 1) = (k + 1) * (k + 1 + 1), closed by ring. Each "
       "leaf is a box that says no goals.")


def node(c, x, ytop, w, lines, accent=False):
    h = 0.06 + 0.17 * len(lines)
    c.rounded_rect(x - w / 2, ytop - h, x + w / 2, ytop, 0.04, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else tint("muted", 0.92))
    for i, s in enumerate(lines):
        c.text((x - w / 2 + 0.08, ytop - 0.115 - 0.17 * i), tt(s), pos="right", size="tiny")
    return ytop - h


@figure("f4-tac-goal-tree", size=(FULL, 2.75), alt=ALT)
def goal_tree(c):
    yb = node(c, 3.15, 2.72, 2.6, ROOT)
    zx, sx = 1.25, 4.6
    c.arrow((2.6, yb), (zx, 2.17), width=0.6)
    c.arrow((3.7, yb), (sx, 2.17), width=0.6)
    c.text((3.15, 2.3), tt("induction n with"), size="scriptsize", color="muted")
    zb = node(c, zx, 2.15, 2.45, ZERO)
    sb = node(c, sx, 2.15, 3.15, SUCC)
    c.arrow((zx, zb), (zx, 1.0), width=0.6)
    c.text((zx + 0.08, (zb + 1.0) / 2), tt("simp"), pos="right", size="scriptsize", color="muted")
    box(c, zx, 0.85, 0.9, "no goals", h=0.28, accent=True, size="scriptsize")
    c.arrow((sx, sb), (sx, 0.97), width=0.6)
    c.text((2.35, (sb + 0.97) / 2), tt("rw [sum_range_succ, mul_add, ih]"), pos="right", size="scriptsize",
           color="muted")
    ab = node(c, sx, 0.95, 3.15, AFTER)
    c.arrow((sx, ab), (sx, 0.32), width=0.6)
    c.text((sx + 0.08, (ab + 0.32) / 2), tt("ring"), pos="right", size="scriptsize", color="muted")
    box(c, sx, 0.16, 0.9, "no goals", h=0.28, accent=True, size="scriptsize")
